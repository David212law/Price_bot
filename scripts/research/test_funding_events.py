#!/usr/bin/env python3
"""Validate entry/exit/open-state events for all funding strategies."""
import importlib,json,sys,types
from pathlib import Path
from collections import Counter

LIB=Path("recovered_strategies/library")
OUT=Path("funding-event-report"); OUT.mkdir(exist_ok=True)
pkg=types.ModuleType("strategies"); pkg.__path__=[]
lib=types.ModuleType("strategies.library"); lib.__path__=[str(LIB)]
sys.modules["strategies"]=pkg; sys.modules["strategies.library"]=lib
reg=importlib.import_module("strategies.library.registry")

def load(venue):
    p=Path("recovered_data_normalized")/venue/"BTC_funding.json"
    if not p.exists(): raise RuntimeError("normalized funding missing: "+venue)
    return json.loads(p.read_text())

def main():
    totals=Counter(); failures=[]; samples={}
    for venue in ("aster","hyperliquid","kucoin"):
        records=load(venue)
        for name,(func,grid) in reg.FUNDING_STRATEGIES.items():
            combos=reg.expand_param_grid(grid)
            for i,params in enumerate(combos,1):
                try:
                    result=func(records,**params)
                    if not isinstance(result,dict): raise TypeError("daily result is not dict-compatible")
                    if not hasattr(result,"events") or not hasattr(result,"open_position"):
                        raise ValueError("FundingResults metadata missing")
                    for ev in result.events:
                        if not all(ev.get(k) is not None for k in ("entry_t","exit_t","side","funding_return")):
                            raise ValueError("funding event missing lifecycle fields")
                        if int(ev["entry_t"])>int(ev["exit_t"]): raise ValueError("entry after exit")
                        if ev["side"] not in ("LONG","SHORT"): raise ValueError("invalid funding side")
                        totals["closed_events"]+=1
                    if result.open_position:
                        p=result.open_position
                        if not all(p.get(k) is not None for k in ("entry_t","side","funding_return")):
                            raise ValueError("open funding position metadata missing")
                        totals["open_position_snapshots"]+=1
                    totals["runs"]+=1
                    if len(samples)<10 and (result.events or result.open_position):
                        samples[f"{name}#{i}"]={"venue":venue,"events":len(result.events),
                            "open":bool(result.open_position),"daily_points":len(result)}
                except Exception as exc:
                    totals["errors"]+=1
                    failures.append({"venue":venue,"strategy":name,"variant":i,"params":params,"error":repr(exc)})
    report={"strategies":len(reg.FUNDING_STRATEGIES),"totals":dict(totals),"samples":samples,
        "failures":failures,"live_eligible":False,
        "reason":"Funding event metadata is available, but a delta-neutral spot/perpetual hedge, basis PnL and four-leg execution costs still require separate validation."}
    (OUT/"summary.json").write_text(json.dumps(report,indent=2))
    print(json.dumps({"strategies":report["strategies"],"totals":report["totals"],"samples":samples},indent=2))
    if totals["errors"]: raise SystemExit("funding event adapter validation failed")
if __name__=="__main__": main()
