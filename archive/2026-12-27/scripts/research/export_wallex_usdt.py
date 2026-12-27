import csv, json, sys, types, importlib, math
from pathlib import Path
from collections import Counter
from datetime import datetime, timezone

ROOT = Path(".")
LIB = ROOT / "recovered_strategies" / "library"
DATA = ROOT / "recovered_data" / "wallex" / "USDT" / "4h"

strategies = types.ModuleType("strategies")
strategies.__path__ = []
library = types.ModuleType("strategies.library")
library.__path__ = [str(LIB)]
sys.modules["strategies"] = strategies
sys.modules["strategies.library"] = library
registry = importlib.import_module("strategies.library.registry")

def safe(x):
    if x is None or isinstance(x, (str, int, bool)):
        return x
    if isinstance(x, float):
        return x if math.isfinite(x) else str(x)
    if isinstance(x, dict):
        return {str(k): safe(v) for k,v in x.items()}
    if isinstance(x, (list, tuple)):
        return [safe(v) for v in x]
    try:
        if hasattr(x, "item"):
            return safe(x.item())
    except Exception:
        pass
    return repr(x)

def load(path):
    rows = json.loads(path.read_text(encoding="utf-8"))
    by_time = {}
    rejected = 0
    for r in rows:
        try:
            c = {k: float(r[k]) for k in ("o","h","l","c","v")}
            c["t"] = int(r["t"])
            vals = [c[k] for k in ("o","h","l","c","v")]
            if not all(math.isfinite(x) for x in vals):
                raise ValueError()
            if min(c["o"],c["h"],c["l"],c["c"]) <= 0 or c["v"] < 0:
                raise ValueError()
            if c["h"] < max(c["o"],c["l"],c["c"]):
                raise ValueError()
            if c["l"] > min(c["o"],c["h"],c["c"]):
                raise ValueError()
            by_time[c["t"]] = c
        except Exception:
            rejected += 1
    candles = [by_time[t] for t in sorted(by_time)][-1000:]
    if len(candles) < 100:
        return None, {"rejected": rejected, "valid": len(candles)}
    return candles, {
        "rejected": rejected,
        "valid": len(candles),
        "first_t": candles[0]["t"],
        "last_t": candles[-1]["t"]
    }

def pick(rec, keys):
    for k in keys:
        if rec.get(k) is not None:
            return rec[k]
    return None

files = sorted(DATA.glob("*_4h.json"))
if not files:
    raise SystemExit("No USDT 4h files found")

stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
base = ROOT / "research" / "exports"
base.mkdir(parents=True, exist_ok=True)
out = base / f"wallex_usdt_strategy_trades_{stamp}"
n = 1
while out.exists():
    out = base / f"wallex_usdt_strategy_trades_{stamp}_{n}"
    n += 1
out.mkdir()

fields = [
    "exchange","market","symbol","candles_used","strategy","params",
    "record_index","schema","record_status","record_time","return_value",
    "side","entry_time","exit_time","entry_price","exit_price",
    "gross_return","fee","raw_json"
]
totals = Counter()
statuses = Counter()
schemas = Counter()
errors = []
strategy_rows = []
symbol_info = {}

print("WALLEX USDT STRATEGY TEST")
print("Strategies:", len(registry.CANDLE_STRATEGIES))
print("Symbols found:", len(files))
print("Funding strategies excluded:", len(registry.FUNDING_STRATS))
print("Output:", out)

with (out/"trades_raw.jsonl").open("x", encoding="utf-8") as rawf, \
     (out/"trades_normalized.csv").open("x", newline="", encoding="utf-8") as csvf:
    writer = csv.DictWriter(csvf, fieldnames=fields)
    writer.writeheader()

    for si, path in enumerate(files, 1):
        symbol = path.name[:-8] if path.name.endswith("_4h.json") else path.stem
        candles, info = load(path)
        if candles is None:
            print(f"[SKIP] {symbol}: only {info['valid']} valid candles")
            continue

        print(f"\n[{si}/{len(files)}] {symbol}: {len(candles)} candles")
        stot = Counter()

        for name, (func, grid) in registry.CANDLE_STRATEGIES.items():
            stats = Counter()
            try:
                combos = registry.expand_param_grid(grid)
            except Exception as e:
                errors.append({"symbol":symbol,"strategy":name,
                               "stage":"parameter_grid","error":repr(e)})
                stats["errors"] += 1
                totals["errors"] += 1
                strategy_rows.append({
                    "exchange":"wallex","market":"USDT","symbol":symbol,
                    "candles":len(candles),"strategy":name,**dict(stats)})
                continue

            for params in combos:
                try:
                    result = func(candles, **params)
                    stats["runs"] += 1
                    stot["runs"] += 1
                    totals["runs"] += 1

                    if result is None:
                        stats["none"] += 1
                        stot["none"] += 1
                        totals["none"] += 1
                        continue
                    if isinstance(result, (list, tuple)):
                        records = list(result)
                    elif isinstance(result, dict):
                        records = [result] if result else []
                    else:
                        stats["unexpected"] += 1
                        stot["unexpected"] += 1
                        totals["unexpected"] += 1
                        continue
                    if not records:
                        stats["empty"] += 1
                        stot["empty"] += 1
                        totals["empty"] += 1
                        continue

                    pjson = json.dumps(safe(params), ensure_ascii=False)
                    for ri, item in enumerate(records):
                        rec = safe(item if isinstance(item,dict) else {"_raw_value":item})
                        schema = ",".join(sorted(map(str,rec.keys())))
                        schemas[schema] += 1
                        stats["records"] += 1
                        stot["records"] += 1
                        totals["records"] += 1

                        has_ret = rec.get("ret") is not None
                        has_prices = (
                            pick(rec,["entry_price","entry"]) is not None and
                            pick(rec,["exit_price","exit"]) is not None
                        )
                        has_side = pick(rec,["side","direction"]) is not None
                        status = ("detailed_trade" if has_ret and has_prices and has_side
                                  else "return_only" if has_ret else "unclassified")
                        statuses[status] += 1
                        stats[status] += 1

                        row = {
                            "exchange":"wallex","market":"USDT",
                            "symbol":symbol,"candles_used":len(candles),
                            "strategy":name,"params":pjson,"record_index":ri,
                            "schema":schema,"record_status":status,
                            "record_time":pick(rec,["t","time","timestamp"]),
                            "return_value":pick(rec,["ret","return","pnl"]),
                            "side":pick(rec,["side","direction"]),
                            "entry_time":pick(rec,["entry_time","entry_timestamp"]),
                            "exit_time":pick(rec,["exit_time","exit_timestamp"]),
                            "entry_price":pick(rec,["entry_price","entry"]),
                            "exit_price":pick(rec,["exit_price","exit"]),
                            "gross_return":rec.get("gross_return"),
                            "fee":rec.get("fee"),
                            "raw_json":json.dumps(rec,ensure_ascii=False)
                        }
                        writer.writerow(row)
                        rawf.write(json.dumps({
                            "exchange":"wallex","market":"USDT",
                            "symbol":symbol,"strategy":name,
                            "params":safe(params),"record_index":ri,
                            "record":rec
                        },ensure_ascii=False)+"\n")

                except Exception as e:
                    stats["errors"] += 1
                    stot["errors"] += 1
                    totals["errors"] += 1
                    errors.append({
                        "symbol":symbol,"strategy":name,
                        "params":safe(params),"error":repr(e)
                    })

            strategy_rows.append({
                "exchange":"wallex","market":"USDT","symbol":symbol,
                "candles":len(candles),"strategy":name,**dict(stats)
            })

        symbol_info[symbol] = {**info,"candles_used":len(candles),
                               "results":dict(stot)}
        print("  runs:",stot["runs"],"| records:",stot["records"],
              "| empty:",stot["empty"],"| errors:",stot["errors"])

summary = {
    "created_utc":stamp,"exchange":"wallex","market":"USDT",
    "timeframe":"4h","strategy_count":len(registry.CANDLE_STRATEGIES),
    "funding_strategies_excluded":len(registry.FUNDING_STRATS),
    "symbols_found":len(files),"symbols_tested":len(symbol_info),
    "symbols":symbol_info,"totals":dict(totals),
    "record_statuses":dict(statuses),"schemas":dict(schemas),
    "errors_count":len(errors),
    "caveat":"Variable history lengths; results are not directly comparable to 1000-candle tests."
}
(out/"run_summary.json").write_text(
    json.dumps(summary,ensure_ascii=False,indent=2),encoding="utf-8")
(out/"schema_summary.json").write_text(
    json.dumps({"statuses":dict(statuses),"schemas":dict(schemas)},
               ensure_ascii=False,indent=2),encoding="utf-8")
(out/"errors.json").write_text(
    json.dumps(errors,ensure_ascii=False,indent=2),encoding="utf-8")

sf = ["exchange","market","symbol","candles","strategy","runs","records",
      "empty","none","unexpected","errors","detailed_trade","return_only",
      "unclassified"]
with (out/"strategy_summary.csv").open("x",newline="",encoding="utf-8") as f:
    w = csv.DictWriter(f,fieldnames=sf)
    w.writeheader()
    for r in strategy_rows:
        w.writerow({k:r.get(k,0 if k not in
                    ("exchange","market","symbol","strategy") else "")
                    for k in sf})

print("\n========== WALLEX USDT TEST COMPLETE ==========")
print("Symbols found:",len(files))
print("Symbols tested:",len(symbol_info))
print("Strategies:",len(registry.CANDLE_STRATEGIES))
print("Total runs:",totals["runs"])
print("Raw records:",totals["records"])
print("Empty:",totals["empty"])
print("None:",totals["none"])
print("Unexpected:",totals["unexpected"])
print("Errors:",totals["errors"])
print("Record statuses:",dict(statuses))
print("Output directory:",out)
