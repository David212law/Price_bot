#!/usr/bin/env python3
"""Verify the backward-compatible event adapter across the full candle library."""
import importlib, json, sys, types
from collections import Counter
from pathlib import Path

LIB=Path("recovered_strategies/library")
ROOT=Path("recovered_data_normalized")
RAW=Path("recovered_data")
OUT=Path("strategy-event-report")
OUT.mkdir(exist_ok=True)

pkg=types.ModuleType("strategies"); pkg.__path__=[]
lib=types.ModuleType("strategies.library"); lib.__path__=[str(LIB)]
sys.modules["strategies"]=pkg; sys.modules["strategies.library"]=lib
reg=importlib.import_module("strategies.library.registry")

def load(exchange):
    paths=sorted(p for p in (ROOT/exchange).glob("*.json")
        if "funding" not in p.name.lower() and ("BTC" in p.name.upper() or "XBT" in p.name.upper()) and "4H" in p.name.upper())
    if not paths:
        paths=sorted(p for p in (RAW/exchange).glob("*.json")
            if "funding" not in p.name.lower() and ("BTC" in p.name.upper() or "XBT" in p.name.upper()) and "4H" in p.name.upper())
    if not paths: raise RuntimeError("BTC 4h data unavailable: "+exchange)
    raw=json.loads(paths[0].read_text()); rows=raw if isinstance(raw,list) else raw.get("candles",[])
    clean=[]
    for x in rows:
        try:
            row={k:float(x[k]) for k in ("o","h","l","c","v")}; row["t"]=int(x["t"])
            if min(row["o"],row["h"],row["l"],row["c"])<=0 or row["v"]<0: continue
            if row["h"]<max(row["o"],row["l"],row["c"]) or row["l"]>min(row["o"],row["h"],row["c"]): continue
            clean.append(row)
        except Exception: continue
    dedup={x["t"]:x for x in clean}
    rows=[dedup[k] for k in sorted(dedup)]
    return rows[-1000:]

def main():
    totals=Counter(); failures=[]; samples={}
    for ex in ("aster","hyperliquid","kucoin","wallex"):
        candles=load(ex); totals["venues"]+=1
        for name,(func,grid) in reg.CANDLE_STRATEGIES.items():
            for ix,params in enumerate(reg.expand_param_grid(grid),1):
                key=f"{name}#{ix}"
                try:
                    result=func(candles,**params); totals["runs"]+=1
                    if result is None: raise ValueError("strategy returned None")
                    for event in result:
                        required=("entry_t","exit_t","side","entry_price","exit_price","t","ret")
                        missing=[k for k in required if event.get(k) is None]
                        if missing: raise ValueError("closed event missing "+",".join(missing))
                        if int(event["entry_t"])>int(event["exit_t"]): raise ValueError("entry after exit")
                        if event["side"] not in ("LONG","SHORT"): raise ValueError("invalid side")
                        if float(event["entry_price"])<=0 or float(event["exit_price"])<=0: raise ValueError("invalid price")
                        totals["closed_events"]+=1
                    open_pos=getattr(result,"open_position",None)
                    if open_pos:
                        required=("entry_t","side","entry")
                        missing=[k for k in required if open_pos.get(k) is None]
                        if missing: raise ValueError("open position missing "+",".join(missing))
                        if open_pos["side"] not in ("LONG","SHORT"): raise ValueError("invalid open side")
                        totals["open_position_snapshots"]+=1
                    if len(samples)<8 and (len(result) or open_pos):
                        samples[key]={"venue":ex,"closed":len(result),"open":bool(open_pos),"params":params}
                except Exception as exc:
                    totals["errors"]+=1
                    if len(failures)<500:
                        failures.append({"exchange":ex,"strategy":name,"variant":ix,"params":params,"error":repr(exc)})
    report={"strategies":len(reg.CANDLE_STRATEGIES),"venues":totals["venues"],
        "totals":dict(totals),"samples":samples,"failures":failures,
        "meaning":"Validates entry/exit/side/open-position metadata only; does not claim profitability."}
    (OUT/"summary.json").write_text(json.dumps(report,indent=2,default=str))
    print(json.dumps({"strategies":report["strategies"],"totals":report["totals"],"samples":samples},indent=2))
    if totals["errors"]: raise SystemExit("strategy event adapter validation failed")
if __name__=="__main__": main()
