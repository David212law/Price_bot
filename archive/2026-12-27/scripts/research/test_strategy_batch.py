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
    paths = list((DATA / exchange).glob("*.json"))
    paths = [
        p for p in paths
        if "funding" not in p.name.lower()
        and ("BTC" in p.name.upper() or "XBT" in p.name.upper())
        and "4H" in p.name.upper()
    ]
    if not paths:
        raise RuntimeError(f"No BTC 4h sample for {exchange}")

    path = sorted(paths)[0]
    raw = json.loads(path.read_text())
    rows = raw if isinstance(raw, list) else raw.get("candles", [])

    candles = []
    for r in rows:
        try:
            c = {k: float(r[k]) for k in ("o", "h", "l", "c", "v")}
            c["t"] = int(r["t"])
            if c["h"] < max(c["o"], c["l"], c["c"]):
                continue
            if c["l"] > min(c["o"], c["h"], c["c"]):
                continue
            if c["v"] < 0:
                continue
            candles.append(c)
        except (KeyError, TypeError, ValueError):
            continue

    candles = candles[-1000:]
    if len(candles) < 100:
        raise RuntimeError(f"Insufficient valid candles: {exchange}")
    return path.name, candles

def main():
    all_results = []
    error_details = []
    totals = Counter()

    print("CANDLE STRATEGIES:", len(registry.CANDLE_STRATEGIES))
    print("FUNDING STRATEGIES:", len(registry.FUNDING_STRATS))

    for exchange in ("aster", "hyperliquid", "kucoin"):
        filename, candles = load_sample(exchange)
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
        "exchanges": ["aster", "hyperliquid", "kucoin"],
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
