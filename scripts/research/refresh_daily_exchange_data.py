#!/usr/bin/env python3
"""Refresh stale normalized daily perpetual candles from public CCXT endpoints.

Raw recovered files are never modified. Only normalized Aster/Hyperliquid 1d
series are extended, and the current incomplete UTC daily candle is excluded.
"""
import json
import os
from datetime import datetime, timezone
from pathlib import Path

import ccxt

ROOT = Path(".")
DATA_ROOT = ROOT / "recovered_data_normalized"
OUT = ROOT / "exchange-daily-refresh-report.json"
VENUES = ("aster", "hyperliquid")
QUOTE_PREFERENCE = {"aster": ("USDT", "USDC"), "hyperliquid": ("USDC", "USDT")}


def normalize_rows(rows, cutoff_ms):
    output = {}
    for row in rows:
        try:
            if len(row) < 6:
                continue
            t = int(row[0])
            o, h, low, close, volume = map(float, row[1:6])
            if t <= 0 or t >= cutoff_ms or min(o, h, low, close) <= 0 or volume < 0:
                continue
            if h < max(o, low, close) or low > min(o, h, close):
                continue
            output[t] = {
                "t": t, "o": o, "h": h, "l": low, "c": close, "v": volume,
            }
        except (TypeError, ValueError, IndexError):
            continue
    return output


def base_from_file(path, venue):
    name = path.stem[:-3] if path.stem.endswith("_1d") else path.stem
    if venue == "aster" and name.endswith("USDT"):
        name = name[:-4]
    return "BTC" if name.upper() == "XBT" else name.upper()


def resolve_market(exchange, venue, base):
    matches = [
        market for market in exchange.markets.values()
        if str(market.get("base", "")).upper() == base
        and market.get("swap") and market.get("active", True)
    ]
    for quote in QUOTE_PREFERENCE[venue]:
        preferred = [m for m in matches if str(m.get("quote", "")).upper() == quote]
        if preferred:
            return preferred[0]["symbol"]
    if matches:
        return matches[0]["symbol"]
    raise RuntimeError(f"No active perpetual market found for {venue}:{base}")


def main():
    report = {
        "mode": "PUBLIC_CCXT_DAILY_REFRESH",
        "raw_data_modified": False,
        "venues": list(VENUES),
        "symbols_seen": 0, "updated": 0, "no_new_data": 0,
        "failed": 0, "records_added": 0, "symbols": {},
    }
    # Exclude the current, still-forming UTC daily candle.
    now = datetime.now(timezone.utc)
    cutoff = int(now.replace(hour=0, minute=0, second=0, microsecond=0).timestamp() * 1000)
    for venue in VENUES:
        files = sorted((DATA_ROOT / venue).glob("*_1d.json"))
        if not files:
            continue
        exchange_cls = getattr(ccxt, venue, None)
        if exchange_cls is None:
            raise RuntimeError(f"CCXT exchange adapter unavailable: {venue}")
        exchange = exchange_cls({"enableRateLimit": True, "timeout": 30000})
        exchange.load_markets()
        try:
            for path in files:
                report["symbols_seen"] += 1
                base = base_from_file(path, venue)
                try:
                    old_rows = json.loads(path.read_text(encoding="utf-8"))
                    old = {int(x["t"]): x for x in old_rows
                           if isinstance(x, dict) and x.get("t")}
                    if not old:
                        raise RuntimeError("normalized daily file is empty")
                    market_symbol = resolve_market(exchange, venue, base)
                    last_ts = max(old)
                    raw = exchange.fetch_ohlcv(
                        market_symbol, timeframe="1d", since=last_ts, limit=1000
                    )
                    fresh = normalize_rows(raw or [], cutoff)
                    before = len(old)
                    old.update(fresh)
                    merged = [old[t] for t in sorted(old)]
                    added = max(0, len(merged) - before)
                    if added:
                        path.write_text(
                            json.dumps(merged, separators=(",", ":")), encoding="utf-8"
                        )
                        report["records_added"] += added
                    new_end = int(merged[-1]["t"])
                    stale_limit = cutoff - 2 * 86400000
                    if new_end < stale_limit:
                        report["failed"] += 1
                        status = "STALE_AFTER_REFRESH"
                    elif added:
                        report["updated"] += 1
                        status = "UPDATED"
                    else:
                        report["no_new_data"] += 1
                        status = "NO_NEW_CLOSED_CANDLES"
                    report["symbols"][f"{venue}:{base}"] = {
                        "status": status, "market": market_symbol,
                        "old_end": last_ts, "new_end": new_end,
                        "records_added": added, "total_rows": len(merged),
                    }
                except Exception as exc:
                    report["failed"] += 1
                    report["symbols"][f"{venue}:{base}"] = {
                        "status": "ERROR", "error": repr(exc)[:240],
                    }
                print("DAILY_REFRESH", venue, base, report["symbols"][f"{venue}:{base}"]["status"], flush=True)
        finally:
            close = getattr(exchange, "close", None)
            if close:
                close()
    OUT.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print("DAILY_REFRESH_COMPLETE", json.dumps({
        k: report[k] for k in ("symbols_seen", "updated", "no_new_data", "failed", "records_added")
    }), flush=True)
    if report["failed"]:
        raise SystemExit(f"{report['failed']} daily series refreshes failed; see {OUT}")


if __name__ == "__main__":
    main()
