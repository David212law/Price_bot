import ast
import csv
import inspect
import json
import sys
import types
import traceback
from pathlib import Path
from collections import Counter

ROOT = Path(".")
LIB = ROOT / "recovered_strategies" / "library"
DATA = ROOT / "recovered_data"
NORMALIZED_DATA = ROOT / "recovered_data_normalized"
OUT = ROOT / "strategy-batch-report"
OUT.mkdir(exist_ok=True)

# Load recovered library under its original import namespace
strategies = types.ModuleType("strategies")
strategies.__path__ = []
library = types.ModuleType("strategies.library")
library.__path__ = [str(LIB)]
sys.modules["strategies"] = strategies
sys.modules["strategies.library"] = library

import importlib
registry = importlib.import_module("strategies.library.registry")

def load_sample(exchange):
    candidates = []
    for root in (NORMALIZED_DATA, DATA):
        candidates = [
            p for p in (root / exchange).glob("*.json")
            if "funding" not in p.name.lower()
            and ("BTC" in p.name.upper() or "XBT" in p.name.upper())
            and "4H" in p.name.upper()
        ]
        if candidates:
            break
    if not candidates:
        raise RuntimeError(f"No BTC 4h sample for {exchange}")
    path = sorted(candidates)[0]
    raw = json.loads(path.read_text())
    rows = raw if isinstance(raw, list) else raw.get("candles", [])
    candles = []; invalid = 0
    for r in rows:
        try:
            item = {k: float(r[k]) for k in ("o", "h", "l", "c", "v")}
            item["t"] = int(r["t"])
            if min(item["o"], item["h"], item["l"], item["c"]) <= 0:
                invalid += 1; continue
            if item["h"] < max(item["o"], item["l"], item["c"]):
                invalid += 1; continue
            if item["l"] > min(item["o"], item["h"], item["c"]) or item["v"] < 0:
                invalid += 1; continue
            candles.append(item)
        except (KeyError, TypeError, ValueError, OverflowError):
            invalid += 1
    before_dedup = len(candles)
    dedup = {x["t"]: x for x in candles}
    candles = [dedup[k] for k in sorted(dedup)]
    gaps = [(b["t"] - a["t"]) / 14400000 for a, b in zip(candles, candles[1:])
            if b["t"] - a["t"] > 21600000]
    quality = {"source_file": str(path), "raw_rows": len(rows),
        "valid_rows": before_dedup, "invalid_rows": invalid,
        "duplicates": before_dedup - len(candles), "available_rows": len(candles),
        "gaps_over_6h": len(gaps), "max_gap_4h_units": max(gaps) if gaps else 0,
        "start": candles[0]["t"] if candles else None,
        "end": candles[-1]["t"] if candles else None}
    candles = candles[-1000:]
    if len(candles) < 100:
        raise RuntimeError(f"Insufficient valid candles: {exchange}")
    return path.name, candles, quality

def main():
    all_results = []
    error_details = []
    totals = Counter()
    exchanges_tested = []
    skipped_exchanges = {}
    data_quality = {}

    print("CANDLE STRATEGIES:", len(registry.CANDLE_STRATEGIES))
    print("FUNDING STRATEGIES:", len(registry.FUNDING_STRATS))

    for exchange in ("aster", "hyperliquid", "kucoin", "wallex"):
        try:
            filename, candles, quality = load_sample(exchange)
        except Exception as exc:
            skipped_exchanges[exchange] = str(exc)
            print("EXCHANGE SKIPPED", exchange, repr(exc))
            continue
        exchanges_tested.append(exchange)
        data_quality[exchange] = quality
        print(f"\n{exchange.upper()} | {filename} | candles={len(candles)}")

        for name, (func, grid) in registry.CANDLE_STRATEGIES.items():
            combos = registry.expand_param_grid(grid)
            stats = Counter()

            for params in combos:
                try:
                    result = func(candles, **params)
                    stats["runs"] += 1

                    if result is None:
                        stats["none"] += 1
                    elif isinstance(result, (list, dict, tuple)):
                        count = len(result)
                        stats["outputs"] += count
                        if count == 0:
                            stats["empty"] += 1
                    else:
                        stats["unexpected"] += 1

                except Exception as exc:
                    stats["errors"] += 1
                    error_details.append({
                        "exchange": exchange,
                        "strategy": name,
                        "params": params,
                        "error_type": type(exc).__name__,
                        "error": str(exc),
                    })
                    if stats["errors"] <= 2:
                        print(
                            "ERROR",
                            exchange,
                            name,
                            repr(params),
                            type(exc).__name__,
                            str(exc)[:180]
                        )

            totals.update(stats)
            all_results.append({
                "exchange": exchange,
                "strategy": name,
                "combinations": len(combos),
                **dict(stats)
            })

            print(
                f"{name}: combinations={len(combos)} "
                f"runs={stats['runs']} outputs={stats['outputs']} "
                f"empty={stats['empty']} errors={stats['errors']}"
            )

    report = {
        "candle_strategies": len(registry.CANDLE_STRATEGIES),
        "funding_strategies": len(registry.FUNDING_STRATS),
        "exchanges": exchanges_tested,
        "skipped_exchanges": skipped_exchanges,
        "data_quality": data_quality,
        "funding_strategy_execution": "separate funding-strategy-report workflow",
        "sample_limit": 1000,
        "totals": dict(totals),
        "results": all_results,
        "error_details": error_details,
    }

    (OUT / "summary.json").write_text(
        json.dumps(report, indent=2), encoding="utf-8"
    )

    with (OUT / "summary.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=[
                "exchange", "strategy", "combinations",
                "runs", "outputs", "empty", "none",
                "unexpected", "errors"
            ]
        )
        writer.writeheader()
        writer.writerows(all_results)

    print("\n========== FINAL ==========")
    print("STRATEGY-EXCHANGE TESTS:", len(all_results))
    print("TOTAL RUNS:", totals["runs"])
    print("TOTAL OUTPUTS:", totals["outputs"])
    print("EMPTY RESULTS:", totals["empty"])
    print("ERRORS:", totals["errors"])
    print("REPORT:", OUT)

    error_file = OUT / "errors.txt"
    with error_file.open("w", encoding="utf-8") as f:
        for i, err in enumerate(error_details, 1):
            line = (
                f"{i}. {err['exchange']} | {err['strategy']} | "
                f"{err['error_type']}: {err['error']} | "
                f"params={err['params']}"
            )
            f.write(line + "\n")
            print(line)

    print("ERROR DETAILS:", error_file)

    if totals["errors"]:
        print("RESULT: ERRORS FOUND - REVIEW REPORT")
        sys.exit(1)

    print("RESULT: ALL EXECUTIONS COMPLETED WITHOUT ERRORS")

if __name__ == "__main__":
    main()
