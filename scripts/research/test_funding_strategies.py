#!/usr/bin/env python3
"""Audit recovered funding strategies with schema normalization and chronological OOS split.

This is a gross funding-return screen only. Legacy functions do not expose
position lifecycle, so execution fees/turnover cannot yet be charged exactly.
"""
import csv, importlib, inspect, json, math, sys, types
from collections import Counter
from datetime import datetime, timezone, timedelta
from pathlib import Path

LIB=Path("recovered_strategies/library")
DATA=Path("recovered_data")
OUT=Path("funding-strategy-report")
OUT.mkdir(exist_ok=True)
EXCHANGES=("aster","hyperliquid","kucoin")
MIN_ACTIVE_DAYS=int(__import__("os").getenv("MIN_FUNDING_ACTIVE_DAYS","30"))

def load_registry():
    pkg=types.ModuleType("strategies"); pkg.__path__=[]
    lib=types.ModuleType("strategies.library"); lib.__path__=[str(LIB)]
    sys.modules["strategies"]=pkg; sys.modules["strategies.library"]=lib
    return importlib.import_module("strategies.library.registry")

def load_funding(exchange):
    normalized=Path("recovered_data_normalized")/exchange
    paths=sorted(p for p in normalized.glob("*funding.json")
                 if ("BTC" in p.name.upper() or "XBT" in p.name.upper()))
    if not paths:
        paths=sorted(p for p in (DATA/exchange).glob("*funding.json")
                     if ("BTC" in p.name.upper() or "XBT" in p.name.upper()))
    if not paths:
        raise RuntimeError("BTC/XBT funding file missing")
    path=paths[0]
    raw=json.loads(path.read_text())
    rows=raw if isinstance(raw,list) else raw.get("funding",[])
    clean=[]; invalid=0
    for row in rows:
        try:
            ts=int(row.get("t",row.get("timepoint")))
            rate=float(row.get("rate",row.get("fundingRate")))
            if ts<=0 or not math.isfinite(rate) or abs(rate)>0.02:
                invalid+=1; continue
            clean.append({"t":ts,"rate":rate})
        except (TypeError,ValueError,OverflowError):
            invalid+=1
    dedup={x["t"]:x for x in clean}
    records=[dedup[k] for k in sorted(dedup)]
    if len(records)<100:
        raise RuntimeError(f"insufficient normalized funding rows: {len(records)}")
    gaps=[]
    for a,b in zip(records,records[1:]):
        hours=(b["t"]-a["t"])/3600000
        if hours>12: gaps.append(hours)
    quality={"source_file":str(path),"rows":len(records),"invalid":invalid,
             "duplicates":len(clean)-len(records),"start":records[0]["t"],
             "end":records[-1]["t"],"gaps_over_12h":len(gaps),
             "max_gap_hours":max(gaps) if gaps else 0}
    return records,quality

def metrics(daily,days):
    vals=[float(daily.get(day,0.0)) for day in days]
    if not vals: return None
    eq=peak=1.0; dd=0.0
    for r in vals:
        if not math.isfinite(r) or r<=-0.99: return None
        eq*=1+r; peak=max(peak,eq); dd=max(dd,(peak-eq)/peak)
    active=[x for x in vals if abs(x)>1e-15]
    mu=sum(vals)/len(vals)
    var=sum((x-mu)**2 for x in vals)/len(vals)
    sharpe=(mu/math.sqrt(var))*math.sqrt(365) if var>1e-16 else 0.0
    return {"days":len(vals),"active_days":len(active),"return":eq-1,
            "max_drawdown":dd,"daily_sharpe":sharpe,
            "positive_active_day_rate":sum(x>0 for x in active)/len(active) if active else 0.0,
            "mean_daily_return":mu}

def day_string(ts):
    return datetime.fromtimestamp(ts/1000,tz=timezone.utc).strftime("%Y-%m-%d")

def main():
    reg=load_registry()
    print("FUNDING STRATEGIES:",len(reg.FUNDING_STRATS))
    all_rows=[]; errors=[]; quality={}
    for exchange in EXCHANGES:
        try:
            records,q=load_funding(exchange); quality[exchange]=q
            days=sorted({day_string(x["t"]) for x in records})
            split=max(1,int(len(days)*0.70))
            train_days=days[:split]; test_days=days[split:]
            print(exchange,"records",len(records),"days",len(days),"invalid",q["invalid"],"duplicates",q["duplicates"])
            for name,(func,grid) in reg.FUNDING_STRATS.items():
                combos=reg.expand_param_grid(grid)
                for ix,params in enumerate(combos,1):
                    try:
                        kwargs=dict(params)
                        if "fee_multiplier" in inspect.signature(func).parameters:
                            kwargs["fee_multiplier"]=0.0
                        raw=func(records,**kwargs)
                        if not isinstance(raw,dict):
                            raise TypeError("funding strategy must return day->return mapping")
                        daily={}
                        for day,value in raw.items():
                            v=float(value)
                            if math.isfinite(v): daily[str(day)]=daily.get(str(day),0.0)+v
                        tr=metrics(daily,train_days); te=metrics(daily,test_days)
                        if tr is None or te is None: raise ValueError("invalid daily return series")
                        all_rows.append({"exchange":exchange,"strategy":name,"variant":ix,
                            "params":params,"train":tr,"holdout":te,
                            "fee_status":"GROSS_PRE_EXECUTION_COST",
                            "eligible_for_live":False,
                            "reason":"Execution fees/turnover cannot be modeled until funding strategy returns expose position events."})
                    except Exception as exc:
                        errors.append({"exchange":exchange,"strategy":name,"params":params,
                                       "error_type":type(exc).__name__,"error":str(exc)})
        except Exception as exc:
            errors.append({"exchange":exchange,"strategy":"__DATA__",
                           "error_type":type(exc).__name__,"error":str(exc)})
    payload={"mode":"FUNDING_GROSS_SCREEN_NOT_LIVE_ELIGIBLE",
             "funding_strategies":len(reg.FUNDING_STRATS),"exchanges":list(EXCHANGES),
             "quality":quality,"results":all_rows,"errors":errors,
             "limitations":["Funding returns are gross and exclude trading fees, spread, slippage and execution costs.",
               "Funding strategy functions do not expose entry/exit events or position duration; no live allocation is permitted.",
               "KuCoin timepoint/fundingRate schema is normalized in memory to t/rate; source files remain unchanged.",
               "Daily returns are evaluated on a chronological 70/30 split."]}
    (OUT/"report.json").write_text(json.dumps(payload,indent=2),encoding="utf-8")
    with (OUT/"summary.csv").open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=["exchange","strategy","variant","params","train_return","train_dd","holdout_return","holdout_dd","holdout_active_days","daily_sharpe","fee_status","eligible_for_live"])
        w.writeheader()
        for x in all_rows:
            w.writerow({"exchange":x["exchange"],"strategy":x["strategy"],"variant":x["variant"],
                "params":json.dumps(x["params"],sort_keys=True),
                "train_return":x["train"]["return"],"train_dd":x["train"]["max_drawdown"],
                "holdout_return":x["holdout"]["return"],"holdout_dd":x["holdout"]["max_drawdown"],
                "holdout_active_days":x["holdout"]["active_days"],"daily_sharpe":x["holdout"]["daily_sharpe"],
                "fee_status":x["fee_status"],"eligible_for_live":x["eligible_for_live"]})
    (OUT/"errors.json").write_text(json.dumps(errors,indent=2),encoding="utf-8")
    print("RESULTS:",len(all_rows),"ERRORS:",len(errors))
    print("IMPORTANT: all funding candidates are research-only and ineligible for live allocation until execution costs are modeled.")

if __name__=="__main__":
    main()
