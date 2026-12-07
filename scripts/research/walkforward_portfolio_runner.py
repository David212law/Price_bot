#!/usr/bin/env python3
"""Walk-forward regime portfolio research using VectorBT, Optuna and ruptures.

Recovered strategy functions remain the signal source. This file only adapts
their events to portfolio-level allocation, execution costs and OOS validation.
It never sends exchange orders.
"""
import csv, importlib, inspect, json, math, os, sys, types
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import pandas as pd
import vectorbt as vbt
import optuna
import ruptures as rpt

LIB=Path("recovered_strategies/library")
RAW=Path("recovered_data")
NORMAL=Path("recovered_data_normalized")
OUT=Path("portfolio-research-report")
OUT.mkdir(exist_ok=True)
VENUES=("aster","hyperliquid","kucoin","wallex")
TRAIN_FOLDS=((0.50,0.65),(0.65,0.80),(0.80,0.90))
FINAL_SPLIT=0.90
MIN_TRAIN_TRADES=8
MIN_ROLLING_OOS_TRADES=20
MIN_FINAL_TRADES=5
TOP_PER_REGIME=2
REGIME_BUDGET=0.25
FEE={"aster":0.0006,"hyperliquid":0.0006,"kucoin":0.0006,"wallex":0.0026}
SPREAD_BPS=2.0
SLIP_BPS=3.0
LEVERAGE=1.0

def load_registry():
    pkg=types.ModuleType("strategies"); pkg.__path__=[]
    lib=types.ModuleType("strategies.library"); lib.__path__=[str(LIB)]
    sys.modules["strategies"]=pkg; sys.modules["strategies.library"]=lib
    return importlib.import_module("strategies.library.registry")

def load_candles(venue):
    roots=[NORMAL/venue,RAW/venue]
    paths=[]
    for root in roots:
        paths=sorted(p for p in root.glob("*.json")
            if "funding" not in p.name.lower()
            and ("BTC" in p.name.upper() or "XBT" in p.name.upper())
            and "4H" in p.name.upper())
        if paths: break
    if not paths: raise RuntimeError("BTC 4h history missing")
    raw=json.loads(paths[0].read_text())
    rows=raw if isinstance(raw,list) else raw.get("candles",[])
    clean=[]
    for x in rows:
        try:
            r={k:float(x[k]) for k in ("o","h","l","c","v")}; r["t"]=int(x["t"])
            if min(r["o"],r["h"],r["l"],r["c"])<=0 or r["v"]<0: continue
            if r["h"]<max(r["o"],r["l"],r["c"]) or r["l"]>min(r["o"],r["h"],r["c"]): continue
            clean.append(r)
        except Exception: continue
    dedup={x["t"]:x for x in clean}; data=[dedup[k] for k in sorted(dedup)]
    if len(data)<800: raise RuntimeError("need at least 800 valid 4h candles; got "+str(len(data)))
    return paths[0],data

def load_funding(venue):
    paths=sorted((NORMAL/venue).glob("*funding.json"))
    if not paths: paths=sorted((RAW/venue).glob("*funding.json"))
    if not paths: return []
    raw=json.loads(paths[0].read_text())
    rows=raw if isinstance(raw,list) else raw.get("funding",[])
    out=[]; seen={}
    for x in rows:
        try:
            t=int(x.get("t",x.get("timepoint")))
            rate=float(x.get("rate",x.get("fundingRate")))
            if t>0 and math.isfinite(rate) and abs(rate)<=0.02: seen[t]=rate
        except Exception: pass
    return [{"t":t,"rate":seen[t]} for t in sorted(seen)]

def classify_regimes(data, structural=False):
    c=np.asarray([x["c"] for x in data],dtype=float)
    ret=np.zeros(len(c)); ret[1:]=np.diff(np.log(c))
    vol=pd.Series(ret).rolling(20,min_periods=15).std().fillna(0).to_numpy()
    trans=set()
    for gi in range(1,len(data)):
        if int(data[gi]["t"])-int(data[gi-1]["t"])>6*3600000:
            for gj in range(max(60,gi-1),min(len(data),gi+3)): trans.add(gj)
    if structural and len(c)>300:
        signal=np.column_stack([ret[1:],vol[1:]])[::4]
        try:
            bkps=rpt.Pelt(model="l2",min_size=20,jump=5).fit(signal).predict(pen=8)
            for b in bkps[:-1]:
                center=min(len(c)-1,int(b)*4+1)
                for j in range(max(60,center-2),min(len(c),center+3)): trans.add(j)
        except Exception as exc:
            print("RUPTURES_FALLBACK",repr(exc)[:160])
    labels={}; stable=None; candidate=None; confirmations=0
    for i in range(60,len(data)):
        if i in trans:
            labels[data[i]["t"]]="TRANSITION"; stable=None; candidate=None; confirmations=0
            continue
        tr=c[i-1]/c[i-8]-1 if c[i-8] else 0
        ma20=float(np.mean(c[i-20:i])); ma60=float(np.mean(c[i-60:i]))
        v=float(vol[i-1])
        if v>=0.035: raw="CRISIS_VOL"
        elif tr>=0.035 and ma20>ma60: raw="TREND_UP"
        elif tr<=-0.035 and ma20<ma60: raw="TREND_DOWN"
        elif v<0.008: raw="RANGE_LOW"
        else: raw="RANGE_HIGH"
        if stable is None:
            if raw==candidate: confirmations+=1
            else: candidate=raw; confirmations=1
            if confirmations>=2: stable=raw
            labels[data[i]["t"]]=stable or "TRANSITION"
        elif raw==stable:
            candidate=None; confirmations=0; labels[data[i]["t"]]=stable
        else:
            if raw==candidate: confirmations+=1
            else: candidate=raw; confirmations=1
            if confirmations>=2:
                stable=raw; candidate=None; confirmations=0; labels[data[i]["t"]]=stable
            else: labels[data[i]["t"]]="TRANSITION"
    return labels

def extract_events(func,data,params,venue,include_open=False):
    p=dict(params)
    try:
        if "fee_multiplier" in inspect.signature(func).parameters: p["fee_multiplier"]=0.0
        result=func(data,**p)
    except Exception as exc:
        return [],"error:"+type(exc).__name__+":"+str(exc)[:120]
    events=[]
    for x in result or []:
        try:
            entry_t=int(x["entry_t"]); exit_t=int(x.get("exit_t",x["t"]))
            side=x["side"]; entry=float(x["entry_price"]); exitp=float(x["exit_price"])
            if side not in ("LONG","SHORT") or entry<=0 or exitp<=0 or entry_t>exit_t: continue
            events.append({"entry_t":entry_t,"exit_t":exit_t,"side":side,
                "entry_price":entry,"exit_price":exitp,"open":False})
        except Exception: continue
    if include_open:
        pos=getattr(result,"open_position",None)
        if pos:
            try:
                entry_t=int(pos["entry_t"]); side=pos["side"]; entry=float(pos["entry"])
                last=data[-1]
                if side in ("LONG","SHORT") and entry>0 and entry_t<=last["t"]:
                    events.append({"entry_t":entry_t,"exit_t":int(last["t"]),"side":side,
                        "entry_price":entry,"exit_price":float(last["c"]),"open":True,
                        "stop":pos.get("sl"),"take":pos.get("tp")})
            except Exception: pass
    return events,None

def funding_cost(event,rates,venue):
    if venue=="wallex": return 0.0
    sign=1.0 if event["side"]=="LONG" else -1.0
    return sign*sum(x["rate"] for x in rates if event["entry_t"]<=x["t"]<=event["exit_t"])*LEVERAGE

def trade_return(event,venue,rates,mult=1.0):
    gross=(event["exit_price"]-event["entry_price"])/event["entry_price"]
    if event["side"]=="SHORT": gross=-gross
    costs=2*FEE[venue]*mult+(SPREAD_BPS+SLIP_BPS)/10000*mult
    return gross-costs-funding_cost(event,rates,venue)*mult

def trade_metrics(events,venue,rates,mult=1.0):
    vals=[trade_return(x,venue,rates,mult) for x in events if not x.get("open")]
    if not vals: return {"trades":0,"return":0.0,"max_drawdown":0.0,"profit_factor":0.0,"win_rate":0.0,"score":-999.0}
    eq=peak=1.0; dd=0.0
    for x in vals:
        eq*=max(0.000001,1+x); peak=max(peak,eq); dd=max(dd,(peak-eq)/peak)
    wins=sum(x for x in vals if x>0); losses=abs(sum(x for x in vals if x<0))
    mu=float(np.mean(vals)); sd=float(np.std(vals))
    return {"trades":len(vals),"return":eq-1,"max_drawdown":dd,
        "profit_factor":wins/losses if losses>1e-12 else (999.0 if wins>0 else 0.0),
        "win_rate":sum(x>0 for x in vals)/len(vals),"score":mu/sd if sd>1e-12 else 0.0}

def daily_vector(events,venue,rates):
    d=defaultdict(list)
    for x in events:
        if not x.get("open"):
            day=datetime.fromtimestamp(x["exit_t"]/1000,tz=timezone.utc).strftime("%Y-%m-%d")
            d[day].append(trade_return(x,venue,rates))
    return {k:float(np.prod([1+v for v in vs])-1) for k,vs in d.items()}

def optimize_weights(candidates,venue,rates):
    if not candidates: return {}
    vectors=[daily_vector(x["train_events"],venue,rates) for x in candidates]
    days=sorted(set().union(*(set(x) for x in vectors)))
    if len(days)<20: return {x["key"]:REGIME_BUDGET/len(candidates) for x in candidates}
    matrix=np.asarray([[v.get(d,0.0) for d in days] for v in vectors],dtype=float)
    optuna.logging.set_verbosity(optuna.logging.WARNING)
    def objective(trial):
        raw=np.asarray([trial.suggest_float("w"+str(i),0.0,1.0) for i in range(len(candidates))])
        if raw.sum()<=1e-12: return -1e6
        weights=raw/raw.sum()*REGIME_BUDGET
        daily=np.sum(matrix*weights[:,None],axis=0)
        equity=np.cumprod(1+daily); peak=np.maximum.accumulate(equity)
        dd=float(np.max((peak-equity)/np.maximum(peak,1e-12)))
        sd=float(np.std(daily))
        sharpe=float(np.mean(daily)/sd*np.sqrt(365)) if sd>1e-12 else 0.0
        return sharpe-2.0*dd+float(equity[-1]-1)*0.25
    study=optuna.create_study(direction="maximize",sampler=optuna.samplers.TPESampler(seed=17))
    study.optimize(objective,n_trials=30,show_progress_bar=False)
    raw=np.asarray([study.best_params["w"+str(i)] for i in range(len(candidates))])
    weights=raw/raw.sum()*REGIME_BUDGET if raw.sum()>0 else np.repeat(REGIME_BUDGET/len(candidates),len(candidates))
    return {x["key"]:float(weights[i]) for i,x in enumerate(candidates)}

def select_train(data,regimes,registry,venue,rates):
    ranked=defaultdict(list); cache={}
    for name,(func,grid) in registry.CANDLE_STRATEGIES.items():
        try: combos=registry.expand_param_grid(grid)
        except Exception: continue
        for ix,params in enumerate(combos,1):
            key=name+"#"+str(ix)
            events,error=extract_events(func,data,params,venue,False)
            if error: continue
            cache[key]=(name,params,func,events)
            groups=defaultdict(list)
            for e in events:
                if venue=="wallex" and e["side"]!="LONG": continue
                rg=regimes.get(e["entry_t"])
                if rg and rg not in ("TRANSITION","CRISIS_VOL"):
                    groups[rg].append(e)
            for rg,evs in groups.items():
                m=trade_metrics(evs,venue,rates)
                if m["trades"]>=MIN_TRAIN_TRADES and m["return"]>0 and m["profit_factor"]>1.0 and m["max_drawdown"]<0.40:
                    ranked[rg].append({"key":key,"strategy":name,"family":name.split("_")[0],
                        "params":params,"train_events":evs,**m})
    selected={}
    for rg,items in ranked.items():
        items.sort(key=lambda x:(x["score"],x["return"],x["profit_factor"]),reverse=True)
        picks=[]; families=set(); signatures=set()
        for x in items:
            sig=tuple((e["entry_t"],e["exit_t"],e["side"]) for e in x["train_events"])
            if x["family"] in families or sig in signatures: continue
            picks.append(x); families.add(x["family"]); signatures.add(sig)
            if len(picks)>=TOP_PER_REGIME: break
        if picks:
            weights=optimize_weights(picks,venue,rates)
            for x in picks: x["weight"]=weights.get(x["key"],0.0)
            selected[rg]=picks
    return selected,cache

def test_events(data,regimes,selected,venue,rates):
    out=[]
    for rg,picks in selected.items():
        for pick in picks:
            events,error=extract_events(pick["_func"],data,pick["params"],venue,True)
            if error: continue
            for ev in events:
                if venue=="wallex" and ev["side"]!="LONG": continue
                if regimes.get(ev["entry_t"])!=rg: continue
                out.append({"regime":rg,"key":pick["key"],"strategy":pick["strategy"],
                    "params":pick["params"],"weight":pick["weight"],**ev,
                    "net_1x":trade_return(ev,venue,rates,1.0),
                    "net_3x":trade_return(ev,venue,rates,3.0)})
    return out

def portfolio_curve(data,events,venue,rates,mult=1.0):
    price_values=np.asarray([x["c"] for x in data],dtype=float).copy()
    index=pd.to_datetime([x["t"] for x in data],unit="ms",utc=True)
    t_index={x["t"]:i for i,x in enumerate(data)}
    n=len(data); curves=[]; weights_used=0.0; trade_count=0
    for key in sorted(set((x["regime"],x["key"]) for x in events)):
        subset=[x for x in events if (x["regime"],x["key"])==key]
        weight=max(x["weight"] for x in subset)
        if weight<=0: continue
        entries=np.zeros(n,dtype=bool); exits=np.zeros(n,dtype=bool)
        short_entries=np.zeros(n,dtype=bool); short_exits=np.zeros(n,dtype=bool)
        for ev in subset:
            a=t_index.get(ev["entry_t"]); b=t_index.get(ev["exit_t"])
            if a is None or b is None or b<=a: continue
            price_values[a]=float(ev["entry_price"]); price_values[b]=float(ev["exit_price"])
            if ev["side"]=="LONG": entries[a]=True; exits[b]=True
            else: short_entries[a]=True; short_exits[b]=True
            trade_count+=1
        if not (entries.any() or short_entries.any()): continue
        fee=FEE[venue]*mult; slip=(SPREAD_BPS+SLIP_BPS)/20000*mult
        initial=10000.0*weight
        close=pd.Series(price_values,index=index)
        pf=vbt.Portfolio.from_signals(close,entries,exits,short_entries=short_entries,
            short_exits=short_exits,fees=fee,slippage=slip,init_cash=initial,
            size=np.inf,freq="4h",accumulate=False)
        vals=np.asarray(pf.value(),dtype=float).reshape(-1).copy()
        if len(vals)!=n: raise RuntimeError("VectorBT equity series length mismatch")
        if venue!="wallex":
            for ev in subset:
                b=t_index.get(ev["exit_t"])
                if b is None: continue
                cashflow=initial*funding_cost(ev,rates,venue)*mult
                vals[b:]-=cashflow
        curves.append(vals)
        weights_used+=weight
    if not curves:
        return np.full(n,10000.0),0,0.0
    cash=max(0.0,1.0-min(1.0,weights_used))*10000.0
    total=np.sum(np.vstack(curves),axis=0)+cash
    return total,trade_count,weights_used

def equity_metrics(values):
    a=np.asarray(values,dtype=float)
    if len(a)<2 or a[0]<=0: return {"return":0.0,"max_drawdown":0.0,"sharpe":0.0}
    r=a[1:]/a[:-1]-1
    eq=a/a[0]; peak=np.maximum.accumulate(eq)
    dd=float(np.max((peak-eq)/np.maximum(peak,1e-12)))
    sd=float(np.std(r))
    return {"return":float(eq[-1]-1),"max_drawdown":dd,
        "sharpe":float(np.mean(r)/sd*np.sqrt(365*6)) if sd>1e-12 else 0.0}

def main():
    registry=load_registry(); full_report={}; live_config={"version":1,"generated_at":datetime.now(timezone.utc).isoformat(),"mode":"PAPER_ONLY","exchanges":{}}
    for venue in VENUES:
        try: path,data=load_candles(venue); rates=load_funding(venue)
        except Exception as exc:
            full_report[venue]={"error":repr(exc)}; continue
        print("VENUE",venue,"bars",len(data),"funding",len(rates),"source",path)
        rolling_oos=defaultdict(list); fold_reports=[]
        for fold,(train_end,test_end) in enumerate(TRAIN_FOLDS,1):
            a=int(len(data)*train_end); b=int(len(data)*test_end)
            train=data[:a]; test=data[a:b]
            tr_reg=classify_regimes(train,structural=True)
            te_reg=classify_regimes(test,structural=False)
            print("FOLD_START",venue,fold,"train",len(train),"test",len(test),flush=True)
            selected,cache=select_train(train,tr_reg,registry,venue,rates)
            print("FOLD_SELECTED",venue,fold,{k:len(v) for k,v in selected.items()},flush=True)
            # Add the function handle only after the JSON-safe ranking has completed.
            for picks in selected.values():
                for x in picks: x["_func"]=cache[x["key"]][2]
            events=test_events(test,te_reg,selected,venue,rates)
            for ev in events:
                rolling_oos[(ev["regime"],ev["key"])].append(ev)
            curve,ntr,weights=portfolio_curve(test,events,venue,rates,1.0)
            curve3,_,_=portfolio_curve(test,events,venue,rates,3.0)
            fold_reports.append({"fold":fold,"train_bars":len(train),"test_bars":len(test),
                "selected":{rg:[{"key":x["key"],"weight":x["weight"]} for x in xs] for rg,xs in selected.items()},
                "oos_trades":len(events),"portfolio_1x":equity_metrics(curve),
                "portfolio_3x":equity_metrics(curve3)})
        # Final untouched 10% holdout; choose only from first 90%.
        cut=int(len(data)*FINAL_SPLIT); train=data[:cut]; test=data[cut:]
        tr_reg=classify_regimes(train,structural=True); te_reg=classify_regimes(test,structural=False)
        print("FINAL_TRAIN_START",venue,"train",len(train),"holdout",len(test),flush=True)
        selected,cache=select_train(train,tr_reg,registry,venue,rates)
        print("FINAL_TRAIN_SELECTED",venue,{k:len(v) for k,v in selected.items()},flush=True)
        for picks in selected.values():
            for x in picks: x["_func"]=cache[x["key"]][2]
        final_events=test_events(test,te_reg,selected,venue,rates)
        final_groups=defaultdict(list)
        for ev in final_events: final_groups[(ev["regime"],ev["key"])].append(ev)
        final_config={}
        for rg,picks in selected.items():
            eligible=[]
            for x in picks:
                key=(rg,x["key"]); rolling=rolling_oos.get(key,[])
                rm=trade_metrics(rolling,venue,rates,1.0)
                r3=trade_metrics(rolling,venue,rates,3.0)
                fm=trade_metrics(final_groups.get(key,[]),venue,rates,1.0)
                f3=trade_metrics(final_groups.get(key,[]),venue,rates,3.0)
                valid=(rm["trades"]>=MIN_ROLLING_OOS_TRADES and rm["return"]>0 and r3["return"]>0
                    and rm["profit_factor"]>1.05 and fm["trades"]>=MIN_FINAL_TRADES
                    and fm["return"]>0 and f3["return"]>0)
                if valid:
                    eligible.append({"strategy":x["strategy"],"variant":x["key"],"params":x["params"],
                        "weight":x["weight"],"rolling_oos":rm,"rolling_3x":r3,
                        "final_holdout":fm,"final_3x":f3})
            if eligible: final_config[rg]=eligible
        # The final holdout portfolio uses only candidates passing rolling and final checks.
        passed_keys={(rg,x["variant"]) for rg,xs in final_config.items() for x in xs}
        passed_events=[x for x in final_events if (x["regime"],x["key"]) in passed_keys]
        p1,nt,wu=portfolio_curve(test,passed_events,venue,rates,1.0)
        p3,_,_=portfolio_curve(test,passed_events,venue,rates,3.0)
        portfolio_1x=equity_metrics(p1); portfolio_3x=equity_metrics(p3)
        portfolio_gate=(nt>=MIN_FINAL_TRADES and portfolio_1x["return"]>0
            and portfolio_3x["return"]>0 and portfolio_3x["max_drawdown"]<0.25)
        if not portfolio_gate:
            final_config={}
            passed_events=[]
            p1,_,_=portfolio_curve(test,passed_events,venue,rates,1.0)
            p3,_,_=portfolio_curve(test,passed_events,venue,rates,3.0)
            portfolio_1x=equity_metrics(p1); portfolio_3x=equity_metrics(p3)
        live_config["exchanges"][venue]={"regimes":final_config,"portfolio_gate":portfolio_gate}
        full_report[venue]={"source":str(path),"bars":len(data),"funding_records":len(rates),
            "rolling_folds":fold_reports,"rolling_candidates":len(rolling_oos),
            "final_holdout_trades":len(final_events),"eligible_regimes":len(final_config),
            "eligible_strategy_count":sum(len(v) for v in final_config.values()),
            "final_portfolio_1x":portfolio_1x,"final_portfolio_3x":portfolio_3x,"portfolio_gate":portfolio_gate,
            "live_config":final_config}
        print("RESULT",venue,"eligible",sum(len(v) for v in final_config.values()),
            "final OOS trades",len(final_events),"portfolio",equity_metrics(p1),equity_metrics(p3))
    payload={"generated_at":datetime.now(timezone.utc).isoformat(),"tools":{
        "strategy_engine":"recovered 335-strategy library",
        "portfolio_backtester":"VectorBT",
        "parameter_and_allocation_optimizer":"Optuna",
        "structural_break_detector":"ruptures PELT",
        "funding_cost_source":"normalized exchange funding history"},
        "costs":{"fees_per_side":FEE,"spread_bps_round_trip":SPREAD_BPS,
            "slippage_bps_round_trip":SLIP_BPS,"funding":"actual historical rates summed over trade holding interval; 1x notional"},
        "validation":{"walk_forward_folds":TRAIN_FOLDS,"final_holdout_fraction":1-FINAL_SPLIT,
            "minimum_train_trades":MIN_TRAIN_TRADES,"minimum_rolling_oos_trades":MIN_ROLLING_OOS_TRADES,
            "minimum_final_holdout_trades":MIN_FINAL_TRADES,"regime_transition":"cash/no new entries"},
        "venues":full_report,"live_config":live_config,
        "limitations":["Paper simulation only; no authenticated order placement.",
            "Public-data fee tiers and spread/slippage are conservative assumptions, not account-specific quotes.",
            "The live monitor will accept only strategies passing rolling OOS and untouched final holdout gates.",
            "VectorBT sleeves are isolated capital buckets; funding cashflows are applied at trade exit, so intratrade funding accrual is not marked tick-by-tick."]}
    (OUT/"report.json").write_text(json.dumps(payload,indent=2,default=str),encoding="utf-8")
    (Path("research-live-config.json")).write_text(json.dumps(live_config,indent=2),encoding="utf-8")
    lines=["📊 Price_bot | Walk-forward portfolio validation",payload["generated_at"],"Mode: paper only"]
    for venue,r in full_report.items():
        if r.get("error"): lines.append(venue+": ERROR "+r["error"][:100]); continue
        lines.append(f'{venue}: eligible={r["eligible_strategy_count"]} final_holdout_trades={r["final_holdout_trades"]} return={r["final_portfolio_1x"]["return"]:.2%} DD={r["final_portfolio_1x"]["max_drawdown"]:.2%} stress3x={r["final_portfolio_3x"]["return"]:.2%}')
        for rg,xs in r["live_config"].items():
            lines.append(rg+": "+", ".join(x["strategy"] for x in xs))
    msg="\n".join(lines)[:3900]
    token=os.getenv("BALE_BOT_TOKEN","").strip(); chat=os.getenv("BALE_CHAT_ID","").strip()
    if token and chat:
        import urllib.request
        base="https://tapi.bale.ai/bot"+token+"/"
        try:
            with urllib.request.urlopen(base+"getMe",timeout=15) as rr: me=json.loads(rr.read().decode())
            if me.get("ok"):
                req=urllib.request.Request(base+"sendMessage",data=json.dumps({"chat_id":chat,"text":msg}).encode(),
                    headers={"Content-Type":"application/json"})
                with urllib.request.urlopen(req,timeout=15) as rr: sent=json.loads(rr.read().decode())
                payload["bale_report_sent"]=bool(sent.get("ok"))
            else: payload["bale_report_sent"]=False
        except Exception as exc:
            print("BALE_ERROR",repr(exc)); payload["bale_report_sent"]=False
    else: payload["bale_report_sent"]=False
    (OUT/"report.json").write_text(json.dumps(payload,indent=2,default=str),encoding="utf-8")
    (OUT/"report.txt").write_text(msg,encoding="utf-8")
    print(msg)
if __name__=="__main__": main()
