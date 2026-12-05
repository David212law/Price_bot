import csv
import json
import sys
import types
import importlib
import math
from pathlib import Path
from collections import Counter
from datetime import datetime, timezone

ROOT = Path(".")
LIB = ROOT / "recovered_strategies" / "library"
DATA = ROOT / "recovered_data" / "wallex" / "TMN" / "4h"

strategies = types.ModuleType("strategies")
strategies.__path__ = []
library = types.ModuleType("strategies.library")
library.__path__ = [str(LIB)]
sys.modules["strategies"] = strategies
sys.modules["strategies.library"] = library
registry = importlib.import_module("strategies.library.registry")

def safe(value):
    if value is None or isinstance(value, (str, int, bool)):
        return value
    if isinstance(value, float):
        return value if math.isfinite(value) else str(value)
    if isinstance(value, dict):
        return {str(k): safe(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [safe(v) for v in value]
    try:
        if hasattr(value, "item"):
            return safe(value.item())
    except Exception:
        pass
    return repr(value)

def load_candles(path):
    raw = json.loads(path.read_text(encoding="utf-8"))
    rows = raw if isinstance(raw, list) else raw.get("candles", [])
    by_time = {}
    rejected = 0

    for r in rows:
        try:
            c = {k: float(r[k]) for k in ("o", "h", "l", "c", "v")}
            c["t"] = int(r["t"])
            values = [c[k] for k in ("o", "h", "l", "c", "v")]
            if not all(math.isfinite(x) for x in values):
                raise ValueError("non-finite")
            if min(c["o"], c["h"], c["l"], c["c"]) <= 0:
                raise ValueError("non-positive price")
            if c["h"] < max(c["o"], c["l"], c["c"]):
                raise ValueError("invalid high")
            if c["l"] > min(c["o"], c["h"], c["c"]):
                raise ValueError("invalid low")
            if c["v"] < 0:
                raise ValueError("negative volume")
            by_time[c["t"]] = c
        except (KeyError, TypeError, ValueError, OverflowError):
            rejected += 1

    candles = [by_time[t] for t in sorted(by_time)]
    total_valid = len(candles)
    candles = candles[-1000:]

    if len(candles) < 100:
        raise RuntimeError(f"Only {len(candles)} valid candles in {path}")

    return candles, {
        "source_rows": len(rows),
        "rejected_rows": rejected,
        "unique_valid_rows": total_valid,
        "used_candles": len(candles),
        "first_timestamp": candles[0]["t"],
        "last_timestamp": candles[-1]["t"],
    }

def value(record, keys):
    for key in keys:
        if record.get(key) is not None:
            return record[key]
    return None

files = sorted(DATA.glob("*_4h.json"))
if not files:
    raise SystemExit(f"No 4h TMN files found in {DATA}")

stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
base = ROOT / "research" / "exports"
out = base / f"wallex_tmn_strategy_trades_{stamp}"
n = 1
while out.exists():
    out = base / f"wallex_tmn_strategy_trades_{stamp}_{n}"
    n += 1
out.mkdir(parents=True)

fields = [
    "exchange", "market", "symbol", "strategy", "params",
    "record_index", "schema", "record_status", "record_time",
    "return_value", "side", "entry_time", "exit_time",
    "entry_price", "exit_price", "gross_return", "fee", "raw_json"
]

totals = Counter()
schemas = Counter()
statuses = Counter()
strategy_rows = []
errors = []
symbol_reports = {}

print("WALLEX TMN 4H EXPORT")
print("CANDLE STRATEGIES:", len(registry.CANDLE_STRATEGIES))
print("FUNDING STRATEGIES:", len(registry.FUNDING_STRATS))
print("SYMBOL FILES:", len(files))
print("CANDLES PER SYMBOL: last 1000 valid candles")
print("OUTPUT:", out)

raw_path = out / "trades_raw.jsonl"
csv_path = out / "trades_normalized.csv"

with raw_path.open("x", encoding="utf-8") as raw_file, \
     csv_path.open("x", newline="", encoding="utf-8") as csv_file:

    writer = csv.DictWriter(csv_file, fieldnames=fields)
    writer.writeheader()

    for file_index, path in enumerate(files, 1):
        symbol = path.name.replace("_4h.json", "")
        candles, data_info = load_candles(path)
        symbol_stats = Counter()
        print(f"\n[{file_index}/{len(files)}] {symbol}: "
              f"{len(candles)} candles | source rows={data_info['source_rows']}")

        for name, (func, grid) in registry.CANDLE_STRATEGIES.items():
            stats = Counter()
            try:
                combos = registry.expand_param_grid(grid)
            except Exception as exc:
                errors.append({
                    "symbol": symbol, "strategy": name,
                    "stage": "expand_param_grid",
                    "error": repr(exc)
                })
                stats["errors"] += 1
                totals["errors"] += 1
                strategy_rows.append({
                    "exchange": "wallex", "market": "TMN",
                    "symbol": symbol, "strategy": name,
                    **dict(stats)
                })
                continue

            for params in combos:
                try:
                    result = func(candles, **params)
                    stats["runs"] += 1
                    symbol_stats["runs"] += 1
                    totals["runs"] += 1

                    if result is None:
                        stats["none"] += 1
                        symbol_stats["none"] += 1
                        totals["none"] += 1
                        continue

                    if isinstance(result, (list, tuple)):
                        records = list(result)
                    elif isinstance(result, dict):
                        records = [result] if result else []
                    else:
                        stats["unexpected"] += 1
                        symbol_stats["unexpected"] += 1
                        totals["unexpected"] += 1
                        continue

                    if not records:
                        stats["empty"] += 1
                        symbol_stats["empty"] += 1
                        totals["empty"] += 1
                        continue

                    params_json = json.dumps(safe(params), ensure_ascii=False)
                    for idx, item in enumerate(records):
                        record = item if isinstance(item, dict) else {
                            "_raw_value": safe(item)
                        }
                        record = safe(record)
                        schema = ",".join(sorted(map(str, record.keys())))
                        schemas[schema] += 1
                        stats["records"] += 1
                        symbol_stats["records"] += 1
                        totals["records"] += 1

                        has_return = record.get("ret") is not None
                        has_prices = (
                            value(record, ["entry_price", "entry"]) is not None
                            and value(record, ["exit_price", "exit"]) is not None
                        )
                        has_side = value(record, ["side", "direction"]) is not None

                        if has_return and has_prices and has_side:
                            status = "detailed_trade"
                        elif has_return:
                            status = "return_only"
                        else:
                            status = "unclassified"

                        statuses[status] += 1
                        stats[status] += 1

                        row = {
                            "exchange": "wallex",
                            "market": "TMN",
                            "symbol": symbol,
                            "strategy": name,
                            "params": params_json,
                            "record_index": idx,
                            "schema": schema,
                            "record_status": status,
                            "record_time": value(record, ["t", "time", "timestamp"]),
                            "return_value": value(record, ["ret", "return", "pnl"]),
                            "side": value(record, ["side", "direction"]),
                            "entry_time": value(record, ["entry_time", "entry_timestamp"]),
                            "exit_time": value(record, ["exit_time", "exit_timestamp"]),
                            "entry_price": value(record, ["entry_price", "entry"]),
                            "exit_price": value(record, ["exit_price", "exit"]),
                            "gross_return": record.get("gross_return"),
                            "fee": record.get("fee"),
                            "raw_json": json.dumps(record, ensure_ascii=False),
                        }
                        writer.writerow(row)

                        raw_file.write(json.dumps({
                            "exchange": "wallex",
                            "market": "TMN",
                            "symbol": symbol,
                            "strategy": name,
                            "params": safe(params),
                            "record_index": idx,
                            "record": record,
                        }, ensure_ascii=False) + "\n")

                except Exception as exc:
                    stats["errors"] += 1
                    symbol_stats["errors"] += 1
                    totals["errors"] += 1
                    errors.append({
                        "symbol": symbol,
                        "strategy": name,
                        "params": safe(params),
                        "error": repr(exc),
                    })

            strategy_rows.append({
                "exchange": "wallex",
                "market": "TMN",
                "symbol": symbol,
                "strategy": name,
                **dict(stats),
            })

        symbol_reports[symbol] = {
            "file": path.name,
            **data_info,
            "results": dict(symbol_stats),
        }
        print("  runs:", symbol_stats["runs"],
              "| records:", symbol_stats["records"],
              "| empty:", symbol_stats["empty"],
              "| errors:", symbol_stats["errors"])

summary = {
    "created_utc": stamp,
    "exchange": "wallex",
    "market": "TMN",
    "timeframe": "4h",
    "strategy_count": len(registry.CANDLE_STRATEGIES),
    "funding_strategy_count_excluded": len(registry.FUNDING_STRATS),
    "symbol_count": len(files),
    "method": "Each symbol independently; last 1000 valid OHLCV candles",
    "symbols": symbol_reports,
    "totals": dict(totals),
    "record_statuses": dict(statuses),
    "schema_counts": dict(schemas),
    "errors_count": len(errors),
}

(out / "run_summary.json").write_text(
    json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8"
)
(out / "schema_summary.json").write_text(
    json.dumps({
        "record_statuses": dict(statuses),
        "schemas": dict(schemas),
    }, ensure_ascii=False, indent=2), encoding="utf-8"
)
(out / "errors.json").write_text(
    json.dumps(errors, ensure_ascii=False, indent=2), encoding="utf-8"
)

summary_fields = [
    "exchange", "market", "symbol", "strategy",
    "runs", "records", "empty", "none", "unexpected",
    "errors", "detailed_trade", "return_only", "unclassified"
]
with (out / "strategy_summary.csv").open(
    "x", newline="", encoding="utf-8"
) as f:
    writer = csv.DictWriter(f, fieldnames=summary_fields)
    writer.writeheader()
    for row in strategy_rows:
        writer.writerow({k: row.get(k, 0 if k not in (
            "exchange", "market", "symbol", "strategy"
        ) else "") for k in summary_fields})

print("\n========== WALLEX TMN COMPLETE ==========")
print("Symbols:", len(files))
print("Strategies per symbol:", len(registry.CANDLE_STRATEGIES))
print("Total runs:", totals["runs"])
print("Raw records:", totals["records"])
print("Empty results:", totals["empty"])
print("None results:", totals["none"])
print("Unexpected results:", totals["unexpected"])
print("Errors:", totals["errors"])
print("Record statuses:", dict(statuses))
print("Output directory:", out)
print("Files: trades_raw.jsonl, trades_normalized.csv,")
print("       strategy_summary.csv, run_summary.json,")
print("       schema_summary.json, errors.json")
