#!/usr/bin/env python3
"""Refresh Wallex 4h OHLCV for every symbol in the recovered daily universe.

Only public UDF history is used. Raw daily files are read-only; 4h data is
written to a separate normalized subdirectory for research.
"""
import json
import os
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
import urllib.parse
import urllib.request
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

BASE = "https://api.wallex.ir/v1/udf/history"
OUT = Path("recovered_data_normalized/wallex/universe")
START_DEFAULT = int(datetime(2024, 9, 18, tzinfo=timezone.utc).timestamp())
BAR_SECONDS = 4 * 3600
USER_AGENT = "PriceBot-Research/1.0"


def load_symbols():
    symbols = set()
    for path in (Path("data/wallex_tmn_all.json"), Path("data/wallex_usdt_all.json")):
        if not path.exists():
            continue
        payload = json.loads(path.read_text(encoding="utf-8"))
        if isinstance(payload, dict):
            symbols.update(str(x).upper() for x, v in payload.items() if isinstance(v, dict))
    return sorted(symbols)


def fetch_symbol(symbol, start, end):
    query = urllib.parse.urlencode({
        "symbol": symbol, "resolution": "240", "from": int(start), "to": int(end),
    })
    request = urllib.request.Request(
        BASE + "?" + query, headers={"User-Agent": USER_AGENT}
    )
    last_error = None
    for attempt in range(3):
        try:
            with urllib.request.urlopen(request, timeout=35) as response:
                payload = json.loads(response.read().decode("utf-8"))
            if payload.get("s") == "no_data":
                return [], "no_data"
            if payload.get("s") != "ok":
                raise RuntimeError("UDF status " + str(payload.get("s")))
            keys = ("t", "o", "h", "l", "c", "v")
            if any(k not in payload for k in keys):
                raise RuntimeError("missing UDF OHLCV field")
            n = min(len(payload[k]) for k in keys)
            dedup = {}
            invalid = 0
            for i in range(n):
                try:
                    ts = int(payload["t"][i])
                    o, h, l, c, v = [float(payload[k][i]) for k in ("o", "h", "l", "c", "v")]
                    if (ts <= 0 or ts + BAR_SECONDS > end or min(o, h, l, c) <= 0
                            or v < 0 or h < max(o, l, c) or l > min(o, h, c)):
                        invalid += 1
                        continue
                    dedup[ts * 1000] = {
                        "t": ts * 1000, "o": o, "h": h, "l": l, "c": c, "v": v,
                    }
                except Exception:
                    invalid += 1
            rows = [dedup[k] for k in sorted(dedup)]
            return rows, {"invalid_rows": invalid, "raw_rows": n}
        except Exception as exc:
            last_error = exc
            if attempt < 2:
                time.sleep(1.5 * (attempt + 1))
    raise RuntimeError(str(last_error))


def main():
    symbols = load_symbols()
    max_symbols = int(os.getenv("WALLEX_MAX_SYMBOLS", "0"))
    if max_symbols > 0:
        symbols = symbols[:max_symbols]
    start = int(os.getenv("WALLEX_UNIVERSE_START_TS", str(START_DEFAULT)))
    end = int(os.getenv("WALLEX_UNIVERSE_END_TS", str(int(time.time()))))
    OUT.mkdir(parents=True, exist_ok=True)
    report = {
        "source": "Wallex public UDF history",
        "resolution": "240",
        "requested_symbols": len(symbols),
        "requested_start": start,
        "requested_end": end,
        "refreshed": 0,
        "no_data": 0,
        "failed": 0,
        "rows_written": 0,
        "raw_data_modified": False,
        "symbols": {},
    }
    workers = max(1, min(8, int(os.getenv("WALLEX_FETCH_WORKERS", "3"))))

    def refresh_one(symbol):
        try:
            rows, quality = fetch_symbol(symbol, start, end)
            return symbol, rows, quality, None
        except Exception as exc:
            return symbol, [], None, exc

    with ThreadPoolExecutor(max_workers=workers) as pool:
        futures = [pool.submit(refresh_one, symbol) for symbol in symbols]
        for i, future in enumerate(as_completed(futures), 1):
            symbol, rows, quality, error = future.result()
            path = OUT / (symbol + "_4h.json")
            if error is not None:
                report["failed"] += 1
                report["symbols"][symbol] = {"status": "ERROR", "error": repr(error)[:240]}
            elif quality == "no_data" or not rows:
                report["no_data"] += 1
                report["symbols"][symbol] = {"status": "NO_DATA", "rows": 0}
            else:
                existing = {}
                if path.exists():
                    try:
                        old = json.loads(path.read_text(encoding="utf-8"))
                        existing = {int(x["t"]): x for x in old if isinstance(x, dict) and x.get("t")}
                    except Exception:
                        existing = {}
                for row in rows:
                    existing[int(row["t"])] = row
                merged = [existing[t] for t in sorted(existing)]
                path.write_text(json.dumps(merged, separators=(",", ":")), encoding="utf-8")
                report["refreshed"] += 1
                report["rows_written"] += len(merged)
                report["symbols"][symbol] = {
                    "status": "OK", "rows": len(merged), "api_rows": len(rows),
                    "invalid_rows": quality["invalid_rows"],
                    "start": merged[0]["t"], "end": merged[-1]["t"],
                    "zero_volume_rows": sum(1 for x in merged if float(x.get("v", 0)) == 0),
                }
            if i == 1 or i % 20 == 0 or i == len(symbols):
                print("WALLEX_UNIVERSE_PROGRESS", i, "/", len(symbols),
                      "ok", report["refreshed"], "no_data", report["no_data"],
                      "failed", report["failed"], flush=True)
    Path("wallex-universe-refresh-report.json").write_text(
        json.dumps(report, indent=2), encoding="utf-8"
    )
    print(json.dumps({k: v for k, v in report.items() if k != "symbols"}, indent=2))
    if report["refreshed"] == 0:
        raise SystemExit("Wallex universe refresh returned no OHLCV series")


if __name__ == "__main__":
    main()
