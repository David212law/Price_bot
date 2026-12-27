import csv
import json
import sys
import types
import importlib
from pathlib import Path
from collections import Counter
from datetime import datetime, timezone

ROOT = Path(".")
LIB = ROOT / "recovered_strategies" / "library"
DATA = ROOT / "recovered_data"

# Load the existing registry without changing strategy files.
strategies = types.ModuleType("strategies")
strategies.__path__ = []
library = types.ModuleType("strategies.library")
library.__path__ = [str(LIB)]
sys.modules["strategies"] = strategies
sys.modules["strategies.library"] = library

registry = importlib.import_module("strategies.library.registry")

stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
base = ROOT / "research" / "exports"
base.mkdir(parents=True, exist_ok=True)

OUT = base / f"strategy_trades_{stamp}"
n = 1
while OUT.exists():
    OUT = base / f"strategy_trades_{stamp}_{n}"
    n += 1
OUT.mkdir()

def load_sample(exchange):
    paths = [
        p for p in (DATA / exchange).glob("*.json")
        if "funding" not in p.name.lower()
        and ("BTC" in p.name.upper() or "XBT" in p.name.upper())
        and "4H" in p.name.upper()
    ]
    if not paths:
        raise RuntimeError(f"No BTC 4H data for {exchange}")

    path = sorted(paths)[0]
    raw = json.loads(path.read_text(encoding="utf-8"))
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
        raise RuntimeError(f"Insufficient candles: {exchange}")

    return path.name, candles

def json_safe(value):
    try:
        json.dumps(value)
        return value
    except (TypeError, ValueError):
        return repr(value)

def get_value(record, keys):
    for key in keys:
        if key in record and record[key] is not None:
            return record[key]
    return None

raw_path = OUT / "trades_raw.jsonl"
csv_path = OUT / "trades_normalized.csv"

csv_fields = [
    "exchange", "strategy", "params", "record_index",
    "schema", "record_status", "record_time",
    "return_value", "side", "entry_time", "exit_time",
    "entry_price", "exit_price", "gross_return",
    "fee", "raw_json"
]

totals = Counter()
strategy_rows = []
schema_counts = Counter()
status_counts = Counter()
errors = []

print("CANDLE STRATEGIES:", len(registry.CANDLE_STRATEGIES))
print("FUNDING STRATEGIES:", len(registry.FUNDING_STRATS))
print("NOTE: Funding strategies are not included in this candle export.")

with raw_path.open("x", encoding="utf-8") as raw_file, \
     csv_path.open("x", newline="", encoding="utf-8") as csv_file:

    writer = csv.DictWriter(csv_file, fieldnames=csv_fields)
    writer.writeheader()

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
                    totals["runs"] += 1

                    if result is None:
                        stats["none"] += 1
                        totals["none"] += 1
                        continue

                    if isinstance(result, (list, tuple)):
                        records = list(result)
                    elif isinstance(result, dict):
                        records = [result] if result else []
                    else:
                        stats["unexpected"] += 1
                        totals["unexpected"] += 1
                        continue

                    if not records:
                        stats["empty"] += 1
                        totals["empty"] += 1
                        continue

                    for idx, item in enumerate(records):
                        stats["records"] += 1
                        totals["records"] += 1

                        record = item if isinstance(item, dict) else {
                            "_raw_value": json_safe(item)
                        }

                        schema = ",".join(sorted(map(str, record.keys())))
                        schema_counts[schema] += 1

                        has_return = "ret" in record
                        has_prices = (
                            get_value(record, ["entry_price", "entry"]) is not None
                            and get_value(record, ["exit_price", "exit"]) is not None
                        )
                        has_side = get_value(record, ["side", "direction"]) is not None

                        if has_return and has_prices and has_side:
                            status = "detailed_trade"
                        elif has_return:
                            status = "return_only"
                        else:
                            status = "unclassified"

                        status_counts[status] += 1

                        raw_item = {
                            "exchange": exchange,
                            "data_file": filename,
                            "strategy": name,
                            "params": params,
                            "record_index": idx,
                            "raw_record": json_safe(item),
                            "schema": schema,
                            "record_status": status,
                        }
                        raw_file.write(json.dumps(
                            raw_item, ensure_ascii=False, default=str
                        ) + "\n")

                        writer.writerow({
                            "exchange": exchange,
                            "strategy": name,
                            "params": json.dumps(params, default=str),
                            "record_index": idx,
                            "schema": schema,
                            "record_status": status,
                            "record_time": get_value(
                                record, ["t", "timestamp", "time", "ts"]
                            ),
                            "return_value": record.get("ret"),
                            "side": get_value(record, ["side", "direction"]),
                            "entry_time": get_value(
                                record, ["entry_t", "entry_time"]
                            ),
                            "exit_time": get_value(
                                record, ["exit_t", "exit_time"]
                            ),
                            "entry_price": get_value(
                                record, ["entry_price", "entry"]
                            ),
                            "exit_price": get_value(
                                record, ["exit_price", "exit"]
                            ),
                            "gross_return": record.get("gross_ret"),
                            "fee": get_value(
                                record, ["total_fee_rate", "fee"]
                            ),
                            "raw_json": json.dumps(
                                json_safe(item), ensure_ascii=False, default=str
                            ),
                        })

                except Exception as exc:
                    stats["errors"] += 1
                    totals["errors"] += 1
                    errors.append({
                        "exchange": exchange,
                        "strategy": name,
                        "params": params,
                        "error_type": type(exc).__name__,
                        "error": str(exc),
                    })

            strategy_rows.append({
                "exchange": exchange,
                "strategy": name,
                "parameter_combinations": len(combos),
                **dict(stats),
            })

            if stats["errors"]:
                print(f"ERROR: {exchange} {name}: {stats['errors']}")

            if stats["records"]:
                print(f"{name}: records={stats['records']}")

summary = {
    "created_utc": datetime.now(timezone.utc).isoformat(),
    "candle_strategy_count": len(registry.CANDLE_STRATEGIES),
    "funding_strategy_count_not_exported": len(registry.FUNDING_STRATS),
    "exchanges": ["aster", "hyperliquid", "kucoin"],
    "candle_limit_per_exchange": 1000,
    "totals": dict(totals),
    "record_status_counts": dict(status_counts),
    "schema_counts": dict(schema_counts),
    "strategy_results": strategy_rows,
    "errors": errors,
    "limitations": [
        "Only fields actually returned by strategies are exported.",
        "record_time is not assumed to be entry or exit time.",
        "ret semantics are not assumed to be identical across all strategies.",
        "No missing price, side, timestamp, fee or funding data is invented.",
        "Funding strategies require a separate funding-data adapter."
    ],
}

(OUT / "run_summary.json").write_text(
    json.dumps(summary, indent=2, ensure_ascii=False, default=str),
    encoding="utf-8"
)

(OUT / "schema_summary.json").write_text(
    json.dumps({
        "schema_counts": dict(schema_counts),
        "record_status_counts": dict(status_counts),
    }, indent=2, ensure_ascii=False),
    encoding="utf-8"
)

with (OUT / "strategy_summary.csv").open(
    "x", newline="", encoding="utf-8"
) as f:
    fields = sorted({k for row in strategy_rows for k in row})
    w = csv.DictWriter(f, fieldnames=fields)
    w.writeheader()
    w.writerows(strategy_rows)

with (OUT / "errors.json").open("x", encoding="utf-8") as f:
    json.dump(errors, f, indent=2, ensure_ascii=False, default=str)

print("\n========== EXPORT COMPLETE ==========")
print("Strategies:", len(registry.CANDLE_STRATEGIES))
print("Total runs:", totals["runs"])
print("Raw records:", totals["records"])
print("Empty results:", totals["empty"])
print("None results:", totals["none"])
print("Unexpected results:", totals["unexpected"])
print("Errors:", totals["errors"])
print("Record statuses:", dict(status_counts))
print("Output directory:", OUT)
print("Files: trades_raw.jsonl, trades_normalized.csv,")
print("       run_summary.json, schema_summary.json,")
print("       strategy_summary.csv, errors.json")
