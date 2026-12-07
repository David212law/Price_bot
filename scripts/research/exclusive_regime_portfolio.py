#!/usr/bin/env python3
"""Exclusive regime router: one active regime, one strategy, one position per venue.

VectorBT performs portfolio accounting; recovered strategy functions generate
signals; ruptures is deliberately excluded from live regime labels because a
full-series structural-break fit can leak future information.
"""
import csv, importlib, inspect, json, math, os, sys, types
from bisect import bisect_right
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import pandas as pd
import vectorbt as vbt

LIB=Path("recovered_strategies/library")
NORMAL=Path("recovered_data_normalized")
RAW=Path("recovered_data")
OUT=Path("exclusive-regime-report")
OUT.mkdir(exist_ok=True)
sys.path.insert(0,str(Path(__file__).resolve().parent))
VENUES=("aster","hyperliquid","kucoin","wallex")
FOLDS=((0.50,0.65),(0.65,0.80),(0.80,0.90))
FINAL_SPLIT=0.90
MIN_TRAIN_TRADES=8
MIN_ROLLING_TRADES=8
MIN_FINAL_TRADES=3
MAX_DD_TRAIN=0.35
MAX_DD_FINAL=0.20
RISK_NOTIONAL=0.10
HARD_STOP=0.02
HARD_TAKE=0.04
FEE={"aster":0.0006,"hyperliquid":0.0006,"kucoin":0.0006,"wallex":0.0026}
SPREAD_BPS=2.0
SLIPPAGE_BPS=3.0
COST_STRESS=3.0

def load_registry():
    pkg=types.ModuleType("strategies"); pkg.__path__=[]
    lib=types.ModuleType("strategies.library"); lib.__path__=[str(LIB)]
    sys.modules["strategies"]=pkg; sys.modules["strategies.library"]=lib
    return importlib.import_module("strategies.library.registry")

def load_candles(venue):
    paths=[]
    for root in (NORMAL/venue,RAW/venue):
        paths=sorted(p for p in root.glob("*.json") if "funding" not in p.name.lower()
            and ("BTC" in p.name.upper() or "XBT" in p.name.upper()) and "4H" in p.name.upper())
        if paths: break
    if not paths: raise RuntimeError("BTC 4h history missing")
    raw=json.loads(paths[0].read_text()); rows=raw if isinstance(raw,list) else raw.get("candles",[])
    clean=[]
    for x in rows:
        try:
            z={k:float(x[k]) for k in ("o","h","l","c","v")}; z["t"]=int(x["t"])
            if min(z["o"],z["h"],z["l"],z["c"])<=0 or z["v"]<0: continue
            if z["h"]<max(z["o"],z["l"],z["c"]) or z["l"]>min(z["o"],z["h"],z["c"]): continue
            clean.append(z)
        except Exception: continue
    dedup={x["t"]:x for x in clean}; data=[dedup[k] for k in sorted(dedup)]
    if len(data)<800: raise RuntimeError("need >=800 valid 4h bars")
    return paths[0],data

def load_funding(venue):
    paths=sorted((NORMAL/venue).glob("*funding.json")) or sorted((RAW/venue).glob("*funding.json"))
    if not paths: return []
    raw=json.loads(paths[0].read_text()); rows=raw if isinstance(raw,list) else raw.get("funding",[])
    out={}
    for x in rows:
        try:
            t=int(x.get("t",x.get("timepoint"))); rate=float(x.get("rate",x.get("fundingRate")))
            if t>0 and math.isfinite(rate) and abs(rate)<=0.02: out[t]=rate
        except Exception: pass
    return [{"t":t,"rate":out[t]} for t in sorted(out)]

def classify_regimes(data):
    from regime_classifier import classify_regimes as shared_classifier
    return shared_classifier(data)

def extract_events(func,data,params):
    p=dict(params)
    if "fee_multiplier" in inspect.signature(func).parameters: p["fee_multiplier"]=0.0
    result=func(data,**p)
    events=[]
    for x in result or []:
        try:
            a=int(x["entry_t"]); b=int(x.get("exit_t",x["t"]))
            side=x["side"]; ep=float(x["entry_price"]); xp=float(x["exit_price"])
            if side in ("LONG","SHORT") and ep>0 and xp>0 and a<=b:
                events.append({"entry_t":a,"exit_t":b,"side":side,"entry_price":ep,"exit_price":xp,"open":False})
        except Exception: continue
    pos=getattr(result,"open_position",None)
    if pos:
        try:
            a=int(pos["entry_t"]); ep=float(pos["entry"]); side=pos["side"]
            if side in ("LONG","SHORT") and ep>0 and a<=data[-1]["t"]:
                events.append({"entry_t":a,"exit_t":int(data[-1]["t"]),"side":side,
                    "entry_price":ep,"exit_price":float(data[-1]["c"]),"open":True})
        except Exception: pass
    return sorted(events,key=lambda x:(x["entry_t"],x["exit_t"]))

def idx_map(data):
    return {int(x["t"]):i for i,x in enumerate(data)}

def regime_events(events,data,labels,regime,start_i=0,end_i=None,ts=None):
    """Keep entries in one regime; close at the last bar before any regime change."""
    end_i=len(data) if end_i is None else min(end_i,len(data))
    ts=idx_map(data) if ts is None else ts
    out=[]
    for e in events:
        a=ts.get(e["entry_t"]); b=ts.get(e["exit_t"])
        if a is None or b is None or a<start_i or a>=end_i or labels.get(e["entry_t"])!=regime: continue
        b=min(b,end_i-1)
        regime_closed=False
        for j in range(a+1,b+1):
            if labels.get(int(data[j]["t"]))!=regime:
                b=j-1
                regime_closed=True
                break
        if b<=a: continue
        still_open=bool(e.get("open",False)) and not regime_closed and b==end_i-1
        out.append({**e,"exit_t":int(data[b]["t"]),"exit_price":float(data[b]["c"]),
            "entry_i":a,"exit_i":b,"regime":regime,"open":still_open})
    return out

def apply_protection(events,data):
    """Apply a portfolio-level protective stop/take; adverse stop wins if both touch."""
    out=[]
    for e in events:
        a=e["entry_i"]; b=e["exit_i"]; ep=e["entry_price"]; side=e["side"]
        stop=ep*(1-HARD_STOP if side=="LONG" else 1+HARD_STOP)
        take=ep*(1+HARD_TAKE if side=="LONG" else 1-HARD_TAKE)
        final=dict(e)
        for j in range(a+1,b+1):
            bar=data[j]
            hit_stop=(bar["l"]<=stop) if side=="LONG" else (bar["h"]>=stop)
            hit_take=(bar["h"]>=take) if side=="LONG" else (bar["l"]<=take)
            if hit_stop:
                final.update(exit_i=j,exit_t=int(bar["t"]),exit_price=stop,exit_reason="PORTFOLIO_STOP",open=False)
                break
            if hit_take:
                final.update(exit_i=j,exit_t=int(bar["t"]),exit_price=take,exit_reason="PORTFOLIO_TAKE",open=False)
                break
        out.append(final)
    return out

_FUNDING_PREFIX_CACHE = {}

def _funding_prefix_index(rates):
    key = id(rates)
    cached = _FUNDING_PREFIX_CACHE.get(key)
    if cached is not None and cached[0] is rates:
        return cached[1], cached[2]
    ordered = sorted(rates, key=lambda x: int(x["t"]))
    times = [int(x["t"]) for x in ordered]
    prefix = [0.0]
    for row in ordered:
        prefix.append(prefix[-1] + float(row["rate"]))
    _FUNDING_PREFIX_CACHE[key] = (rates, times, prefix)
    return times, prefix

def funding_between(event,rates,venue):
    if venue=="wallex" or not rates: return 0.0
    direction=1.0 if event["side"]=="LONG" else -1.0
    times,prefix=_funding_prefix_index(rates)
    lo=bisect_right(times,int(event["entry_t"]))
    hi=bisect_right(times,int(event["exit_t"]))
    return direction*(prefix[hi]-prefix[lo])

def trade_return(e,venue,rates,mult=1.0):
    gross=(e["exit_price"]-e["entry_price"])/e["entry_price"]
    if e["side"]=="SHORT": gross=-gross
    if "cost_override" in e:
        base_cost=float(e["cost_override"])
    elif e.get("open",False):
        # An open mark-to-market segment has paid its entry cost, not an exit.
        base_cost=FEE[venue]+(SPREAD_BPS+SLIPPAGE_BPS)/20000
    else:
        base_cost=2*FEE[venue]+(SPREAD_BPS+SLIPPAGE_BPS)/10000
    costs=base_cost*mult
    return gross-costs-funding_between(e,rates,venue)*mult

def metrics(events,venue,rates,mult=1.0):
    vals=[trade_return(x,venue,rates,mult) for x in events]
    if not vals: return {"trades":0,"return":0.0,"max_drawdown":0.0,"profit_factor":0.0,"win_rate":0.0,"expectancy":0.0}
    eq=peak=1.0; dd=0.0
    for r in vals:
        eq*=max(1e-8,1+r); peak=max(peak,eq); dd=max(dd,(peak-eq)/peak)
    wins=sum(x for x in vals if x>0); losses=abs(sum(x for x in vals if x<0))
    return {"trades":len(vals),"return":eq-1,"max_drawdown":dd,
        "profit_factor":wins/losses if losses>1e-12 else (999.0 if wins>0 else 0.0),
        "win_rate":sum(x>0 for x in vals)/len(vals),"expectancy":float(np.mean(vals))}

def select_one_per_regime(data,labels,registry,venue,rates):
    ranked=defaultdict(list); diagnostics=[]; ts=idx_map(data)
    strategy_total=len(registry.CANDLE_STRATEGIES)
    for strategy_i,(name,(func,grid)) in enumerate(registry.CANDLE_STRATEGIES.items(),1):
        if strategy_i==1 or strategy_i%25==0 or strategy_i==strategy_total:
            print("SELECT_PROGRESS",venue,strategy_i,"/",strategy_total,flush=True)
        try: combos=registry.expand_param_grid(grid)
        except Exception as exc:
            diagnostics.append({"strategy":name,"status":"GRID_ERROR","reason":repr(exc)}); continue
        for n,params in enumerate(combos,1):
            variant=name+"#"+str(n); param_key=json.dumps(params,sort_keys=True,separators=(",",":"))
            try: raw_events=extract_events(func,data,params)
            except Exception as exc:
                diagnostics.append({"strategy":name,"variant":variant,"params":params,"status":"EXECUTION_ERROR","reason":repr(exc)[:180]}); continue
            for regime in ("TREND_UP","TREND_DOWN","RANGE_LOW","RANGE_HIGH"):
                ev=regime_events(raw_events,data,labels,regime,ts=ts)
                ev=apply_protection(ev,data)
                m1=metrics(ev,venue,rates,1.0); m3=metrics(ev,venue,rates,COST_STRESS)
                reasons=[]
                if m1["trades"]<MIN_TRAIN_TRADES: reasons.append("INSUFFICIENT_TRAIN_TRADES")
                if m1["return"]<=0: reasons.append("NONPOSITIVE_NET_1X")
                if m3["return"]<=0: reasons.append("NONPOSITIVE_NET_3X")
                if m1["profit_factor"]<=1.05: reasons.append("PROFIT_FACTOR")
                if m1["max_drawdown"]>=MAX_DD_TRAIN: reasons.append("TRAIN_DRAWDOWN")
                row={"strategy":name,"variant":variant,"params":params,"param_key":param_key,
                    "regime":regime,"train":m1,"train_3x":m3,
                    "status":"REJECTED" if reasons else "TRAIN_PASS","reasons":reasons}
                diagnostics.append(row)
                if not reasons:
                    score=m3["expectancy"]/(1+m1["max_drawdown"])
                    ranked[regime].append((score,row,func))
    selected={}
    for regime,items in ranked.items():
        items.sort(key=lambda x:(x[0],x[1]["train_3x"]["profit_factor"],x[1]["train"]["trades"]),reverse=True)
        score,row,func=items[0]
        selected[regime]={"strategy":row["strategy"],"variant":row["variant"],
            "params":row["params"],"param_key":row["param_key"],"score":score,"_func":func,
            "train":row["train"],"train_3x":row["train_3x"]}
        for _,other,_ in items[1:]:
            for d in diagnostics:
                if d.get("variant")==other["variant"] and d.get("regime")==regime:
                    d["status"]="TRAIN_PASS_NOT_SELECTED"; d["reasons"]=["LOWER_RANK_THAN_SINGLE_REGIME_WINNER"]
                    break
    return selected,diagnostics

def single_position_filter(events):
    ordered=sorted(events,key=lambda x:(x["entry_i"],x["exit_i"]))
    accepted=[]; last_exit=-1
    for event in ordered:
        if event["entry_i"]<=last_exit: continue
        accepted.append(event); last_exit=event["exit_i"]
    return accepted

def selected_oos_events(selected,data,labels,start_i,end_i,venue,rates):
    out=[]
    prefix=data[:end_i]; ts=idx_map(prefix)
    for regime,item in selected.items():
        raw=extract_events(item["_func"],prefix,item["params"])
        ev=regime_events(raw,prefix,labels,regime,start_i,end_i,ts=ts)
        out.extend([{**x,"strategy":item["strategy"],"variant":item["variant"]} for x in apply_protection(ev,prefix)])
    # Enforce one portfolio position across all regimes. Exit old before any new entry.
    return single_position_filter(out)

def portfolio_metrics(events,data,venue,rates,mult=1.0):
    n=len(data)
    if n<2 or not events: return {"return":0.0,"max_drawdown":0.0,"sharpe":0.0,"trades":0},None
    close=pd.Series([x["c"] for x in data],index=pd.to_datetime([x["t"] for x in data],unit="ms",utc=True))
    price=np.asarray(close,dtype=float).copy()
    le=np.zeros(n,dtype=bool); lx=np.zeros(n,dtype=bool); se=np.zeros(n,dtype=bool); sx=np.zeros(n,dtype=bool)
    for e in events:
        a=e["entry_i"]; b=e["exit_i"]
        price[a]=e["entry_price"]; price[b]=e["exit_price"]
        if e["side"]=="LONG": le[a]=True; lx[b]=True
        else: se[a]=True; sx[b]=True
    fee=FEE[venue]*mult; slip=(SPREAD_BPS+SLIPPAGE_BPS)/20000*mult
    pf=vbt.Portfolio.from_signals(close,le,lx,short_entries=se,short_exits=sx,
        price=pd.Series(price,index=close.index),fees=fee,slippage=slip,
        size=RISK_NOTIONAL,size_type="percent",init_cash=10000.0,
        accumulate=False,freq="4h")
    values=np.asarray(pf.value(),dtype=float).reshape(-1).copy()
    assets=np.asarray(pf.assets(),dtype=float).reshape(-1)
    if venue!="wallex" and rates and events:
        times=np.asarray([int(x["t"]) for x in data],dtype=np.int64)
        funding_flow=np.zeros(n,dtype=float)
        ordered=sorted(events,key=lambda x:x["entry_t"])
        event_i=0
        for fr in rates:
            ft=int(fr["t"])
            while event_i<len(ordered) and ft>int(ordered[event_i]["exit_t"]):
                event_i+=1
            if event_i>=len(ordered): break
            e=ordered[event_i]
            if not (int(e["entry_t"])<ft<=int(e["exit_t"])): continue
            apply_i=int(np.searchsorted(times,ft,side="left"))
            if apply_i>=n: apply_i=n-1
            qty_i=max(0,apply_i-1)
            direction=1.0 if e["side"]=="LONG" else -1.0
            cashflow=abs(assets[qty_i])*float(data[qty_i]["c"])*float(fr["rate"])*direction*mult
            funding_flow[apply_i]+=cashflow
        values-=np.cumsum(funding_flow)
    if values[0]<=0: return {"return":0.0,"max_drawdown":1.0,"sharpe":0.0,"trades":len(events)},values
    r=values[1:]/np.maximum(values[:-1],1e-12)-1
    peak=np.maximum.accumulate(values); dd=float(np.max((peak-values)/np.maximum(peak,1e-12)))
    sd=float(np.std(r)); sharpe=float(np.mean(r)/sd*np.sqrt(365*6)) if sd>1e-12 else 0.0
    return {"return":float(values[-1]/values[0]-1),"max_drawdown":dd,"sharpe":sharpe,"trades":len(events)},values

def main():
    registry=load_registry(); report={}; live={"version":2,"mode":"PAPER_ONLY_EXCLUSIVE","generated_at":datetime.now(timezone.utc).isoformat(),"exchanges":{}}
    diag_rows=[]; trade_rows=[]
    for venue in VENUES:
        try: path,data=load_candles(venue); rates=load_funding(venue)
        except Exception as exc:
            report[venue]={"error":repr(exc)}; live["exchanges"][venue]={"regimes":{},"portfolio_gate":False}; continue
        labels=classify_regimes(data); fold_oos=defaultdict(list); fold_summary=[]; all_rolling_events=[]
        print("VENUE",venue,"bars",len(data),"funding",len(rates),flush=True)
        for fold,(lo,hi) in enumerate(FOLDS,1):
            a=int(len(data)*lo); b=int(len(data)*hi); train=data[:a]
            selected,diags=select_one_per_regime(train,labels,registry,venue,rates)
            for d in diags:
                d.update({"venue":venue,"fold":fold}); diag_rows.append(d)
            ev=selected_oos_events(selected,data,labels,a,b,venue,rates)
            all_rolling_events.extend(ev)
            for e in ev: fold_oos[(e["regime"],e["variant"])].append(e)
            # OOS summary uses a single exclusive portfolio, not parallel sleeves.
            local_ev=[{**e,"entry_i":e["entry_i"]-a,"exit_i":e["exit_i"]-a} for e in ev]
            p1,_=portfolio_metrics(local_ev,data[a:b],venue,rates,1.0)
            p3,_=portfolio_metrics(local_ev,data[a:b],venue,rates,COST_STRESS)
            m1=metrics(ev,venue,rates,1.0); m3=metrics(ev,venue,rates,COST_STRESS)
            fold_summary.append({"fold":fold,"train_bars":a,"test_bars":b-a,"selected":{r:{"strategy":x["strategy"],"variant":x["variant"]} for r,x in selected.items()},
                "oos_trades":len(ev),"oos_1x":m1,"oos_3x":m3,"vectorbt_1x":p1,"vectorbt_3x":p3})
            print("FOLD",venue,fold,"selected",len(selected),"trades",len(ev),"net",round(p1["return"]*100,2),round(p3["return"]*100,2),flush=True)
        roll_start=int(len(data)*FOLDS[0][0]); roll_end=int(len(data)*FOLDS[-1][1])
        rolling_events=single_position_filter(all_rolling_events)
        local_roll=[{**e,"entry_i":e["entry_i"]-roll_start,"exit_i":e["exit_i"]-roll_start} for e in rolling_events]
        rolling_p1,_=portfolio_metrics(local_roll,data[roll_start:roll_end],venue,rates,1.0)
        rolling_p3,_=portfolio_metrics(local_roll,data[roll_start:roll_end],venue,rates,COST_STRESS)
        cut=int(len(data)*FINAL_SPLIT); train=data[:cut]
        selected,diags=select_one_per_regime(train,labels,registry,venue,rates)
        for d in diags: d.update({"venue":venue,"fold":"FINAL_TRAIN"}); diag_rows.append(d)
        final_events=selected_oos_events(selected,data,labels,cut,len(data),venue,rates)
        final_by_regime=defaultdict(list)
        for e in final_events: final_by_regime[e["regime"]].append(e)
        config={}
        for regime,item in selected.items():
            rolling=[]
            for fs in fold_summary:
                picked=fs["selected"].get(regime)
                if picked and picked["variant"]==item["variant"]:
                    # collect matching events from the exact selected variant in that fold
                    # event list already contains only the single selected strategy for this regime
                    pass
            # Reconstruct matching rolling evidence from fold reports stored in fold_oos by exact key.
            roll=fold_oos.get((regime,item["variant"]),[])
            rm=metrics(roll,venue,rates,1.0); r3=metrics(roll,venue,rates,COST_STRESS)
            fm=metrics(final_by_regime.get(regime,[]),venue,rates,1.0); f3=metrics(final_by_regime.get(regime,[]),venue,rates,COST_STRESS)
            reasons=[]
            if rm["trades"]<MIN_ROLLING_TRADES: reasons.append("INSUFFICIENT_ROLLING_OOS")
            if rm["return"]<=0: reasons.append("ROLLING_NET_1X")
            if r3["return"]<=0: reasons.append("ROLLING_NET_3X")
            if fm["trades"]<MIN_FINAL_TRADES: reasons.append("INSUFFICIENT_FINAL_HOLDOUT")
            if fm["return"]<=0: reasons.append("FINAL_NET_1X")
            if f3["return"]<=0: reasons.append("FINAL_NET_3X")
            if fm["max_drawdown"]>=MAX_DD_FINAL: reasons.append("FINAL_DRAWDOWN")
            passed=not reasons
            diag_rows.append({"venue":venue,"fold":"PROMOTION","regime":regime,"strategy":item["strategy"],"variant":item["variant"],
                "status":"PROMOTED" if passed else "REJECTED_OOS","reasons":reasons,
                "rolling_oos":rm,"rolling_3x":r3,"final_holdout":fm,"final_3x":f3})
            if passed:
                config[regime]=[{"strategy":item["strategy"],"variant":item["variant"],"params":item["params"],"weight":RISK_NOTIONAL}]
        # Only promoted regimes participate in the final single-position portfolio.
        promoted={r:x for r,x in selected.items() if r in config}
        portfolio_events=selected_oos_events(promoted,data,labels,cut,len(data),venue,rates)
        local_final=[{**e,"entry_i":e["entry_i"]-cut,"exit_i":e["exit_i"]-cut} for e in portfolio_events]
        p1,v1=portfolio_metrics(local_final,data[cut:],venue,rates,1.0)
        p3,v3=portfolio_metrics(local_final,data[cut:],venue,rates,COST_STRESS)
        gate=(len(portfolio_events)>=MIN_FINAL_TRADES and rolling_p1["return"]>0 and rolling_p3["return"]>0
            and rolling_p3["max_drawdown"]<MAX_DD_FINAL and p1["return"]>0 and p3["return"]>0
            and p3["max_drawdown"]<MAX_DD_FINAL)
        if not gate: config={}
        for e in portfolio_events:
            trade_rows.append({"venue":venue,"regime":e["regime"],"entry_t":e["entry_t"],"exit_t":e["exit_t"],
                "side":e["side"],"entry_price":e["entry_price"],"exit_price":e["exit_price"],
                "net_1x":trade_return(e,venue,rates,1.0),"net_3x":trade_return(e,venue,rates,COST_STRESS),
                "exit_reason":e.get("exit_reason","STRATEGY_OR_REGIME")})
        live["exchanges"][venue]={"regimes":config,"portfolio_gate":gate}
        report[venue]={"source":str(path),"bars":len(data),"funding_records":len(rates),
            "regime_counts":{r:sum(1 for x in labels.values() if x==r) for r in set(labels.values())},
            "rolling_folds":fold_summary,"final_selected_one_per_regime":{r:{"strategy":x["strategy"],"variant":x["variant"],"train":x["train"]} for r,x in selected.items()},
            "final_holdout_candidate_trades":len(final_events),"rolling_portfolio_1x":rolling_p1,"rolling_portfolio_3x":rolling_p3,
            "final_portfolio_1x":p1,"final_portfolio_3x":p3,"portfolio_gate":gate,"promoted_regimes":list(config.keys()),"single_position_invariant":True}
        print("FINAL",venue,"selected",len(selected),"eligible",len(config),"trades",len(portfolio_events),
            "ROLLING",rolling_p1,rolling_p3,"FINAL",p1,p3,"gate",gate,flush=True)
    (OUT/"report.json").write_text(json.dumps({"generated_at":live["generated_at"],"mode":live["mode"],
        "rules":{"one_regime_at_a_time":True,"one_strategy_per_regime":True,"one_position_per_venue":True,
        "regime_classifier":{"method":"recovered Wilder ADX","adx_period":14,"adx_threshold":20.0,
            "momentum_lookback_bars":20,"momentum_threshold":0.015,"moving_averages":[20,60],
            "crisis_volatility_threshold":0.035,"range_low_volatility_threshold":0.008,
            "confirmation_bars":2,"causal_closed_candle_only":True},
        "regime_change":"close on last bar before transition; no new entry during TRANSITION/CRISIS_VOL",
        "warmup":"strategy sees all prior candles up to test end; only entries inside test window are scored",
        "hard_stop_pct":HARD_STOP,"hard_take_pct":HARD_TAKE,"notional_fraction":RISK_NOTIONAL,
        "costs":{"fees_per_side_assumptions":FEE,"spread_bps_round_trip":SPREAD_BPS,"slippage_bps_round_trip":SLIPPAGE_BPS,"stress":COST_STRESS}},
        "venues":report,"live_config":live,
        "limitations":["Fee rates are conservative configuration assumptions, not account-specific verified fee quotes.",
        "Paper simulation only; no authenticated orders.",
        "Funding is applied from historical settlement records using VectorBT position units; settlement timestamp is aligned to nearest candle.",
        "BTC-only validation is not multi-asset proof."]},indent=2,default=str),encoding="utf-8")
    with (OUT/"strategy_diagnostics.csv").open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=["venue","fold","regime","strategy","variant","params","status","reasons","train","train_3x","rolling_oos","rolling_3x","final_holdout","final_3x"])
        w.writeheader()
        for x in diag_rows:
            w.writerow({k:json.dumps(x.get(k),default=str) if isinstance(x.get(k),(dict,list)) else x.get(k) for k in w.fieldnames})
    with (OUT/"portfolio_trades.csv").open("w",newline="",encoding="utf-8") as f:
        if trade_rows:
            w=csv.DictWriter(f,fieldnames=list(trade_rows[0])); w.writeheader(); w.writerows(trade_rows)
        else: f.write("venue,regime,entry_t,exit_t,side,entry_price,exit_price,net_1x,net_3x,exit_reason\n")
    Path("research-live-config.json").write_text(json.dumps(live,indent=2),encoding="utf-8")
    print("REPORT",OUT/"report.json","CONFIG regimes",sum(len(x["regimes"]) for x in live["exchanges"].values()))

if __name__=="__main__": main()
