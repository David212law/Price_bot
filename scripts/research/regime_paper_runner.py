#!/usr/bin/env python3
"""Regime-aware research and historical paper simulation; never places live orders."""
import csv, importlib, inspect, json, math, os, sys, types, urllib.request
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

LIB=Path("recovered_strategies/library"); DATA=Path("recovered_data")
OUT=Path("regime-paper-report"); OUT.mkdir(exist_ok=True)
EXCHANGES=("aster","hyperliquid","kucoin")
FEE=float(os.getenv("PAPER_TAKER_FEE","0.0006"))
SPREAD=float(os.getenv("PAPER_SPREAD_BPS","2"))
SLIP=float(os.getenv("PAPER_SLIPPAGE_BPS","3"))
FUND=float(os.getenv("PAPER_FUNDING_BPS_8H","1"))
MIN_TRADES=int(os.getenv("MIN_TRAIN_TRADES","8"))
MIN_HOLDOUT_TRADES=int(os.getenv("MIN_HOLDOUT_TRADES","8"))
TOP_N=int(os.getenv("TOP_STRATEGIES_PER_REGIME","3"))
MULTIPLIERS=(1.0,1.5,2.0,3.0)

def registry_load():
    pkg=types.ModuleType("strategies"); pkg.__path__=[]
    lib=types.ModuleType("strategies.library"); lib.__path__=[str(LIB)]
    sys.modules["strategies"]=pkg; sys.modules["strategies.library"]=lib
    return importlib.import_module("strategies.library.registry")

def candles_load(exchange):
    paths=sorted(p for p in (DATA/exchange).glob("*.json")
        if "funding" not in p.name.lower() and ("BTC" in p.name.upper() or "XBT" in p.name.upper()) and "4H" in p.name.upper())
    if not paths: raise RuntimeError("BTC 4h data missing: "+exchange)
    p=paths[0]; raw=json.loads(p.read_text()); rows=raw if isinstance(raw,list) else raw.get("candles",[])
    clean=[]
    for r in rows:
        try:
            x={k:float(r[k]) for k in ("o","h","l","c","v")}; x["t"]=int(r["t"])
            if min(x["o"],x["h"],x["l"],x["c"])<=0 or x["v"]<0 or x["h"]<max(x["o"],x["l"],x["c"]) or x["l"]>min(x["o"],x["h"],x["c"]): continue
            clean.append(x)
        except (KeyError,TypeError,ValueError,OverflowError): continue
    dedup={x["t"]:x for x in clean}; data=[dedup[k] for k in sorted(dedup)]
    if len(data)<300: raise RuntimeError("Too few valid candles: "+str(len(data)))
    return p,data

def regimes(data):
    # Two-bar confirmation prevents one-candle regime flips. During a pending
    # change the system is explicitly in TRANSITION (cash/no new allocation).
    out={}; c=[x["c"] for x in data]
    stable=None; candidate=None; confirmations=0
    for i in range(60,len(data)):
        rets=[c[j]/c[j-1]-1 for j in range(i-20,i) if c[j-1]>0]
        if len(rets)<19: continue
        mu=sum(rets)/len(rets); vol=math.sqrt(sum((z-mu)**2 for z in rets)/len(rets))
        trend=c[i-1]/c[i-8]-1 if c[i-8] else 0
        ma20=sum(c[i-20:i])/20; ma60=sum(c[i-60:i])/60
        if vol>=.035: raw="CRISIS_VOL"
        elif trend>=.035 and ma20>ma60: raw="TREND_UP"
        elif trend<=-.035 and ma20<ma60: raw="TREND_DOWN"
        elif vol<.008: raw="RANGE_LOW"
        else: raw="RANGE_HIGH"
        if stable is None:
            if raw==candidate: confirmations+=1
            else: candidate=raw; confirmations=1
            if confirmations>=2: stable=raw
            out[data[i]["t"]]=stable or "TRANSITION"
        elif raw==stable:
            candidate=None; confirmations=0
            out[data[i]["t"]]=stable
        else:
            if raw==candidate: confirmations+=1
            else: candidate=raw; confirmations=1
            if confirmations>=2:
                stable=raw; candidate=None; confirmations=0
                out[data[i]["t"]]=stable
            else:
                out[data[i]["t"]]="TRANSITION"
    return out

def get_trades(func,data,params):
    p=dict(params)
    try:
        sig=inspect.signature(func); gross="fee_multiplier" in sig.parameters
        if gross: p["fee_multiplier"]=0.0
        result=func(data,**p)
    except Exception: return [],False
    out=[]
    if isinstance(result,(list,tuple)):
        for t in result:
            if isinstance(t,dict):
                try:
                    ts=int(t["t"]); ret=float(t["ret"])
                    entry_ts=int(t.get("entry_t") or ts)
                    side=t.get("side")
                    if math.isfinite(ret) and ret>-.95:
                        out.append({"t":ts,"exit_t":ts,"entry_t":entry_ts,"ret":ret,
                            "side":side,"entry_price":t.get("entry_price"),
                            "exit_price":t.get("exit_price")})
                except (KeyError,TypeError,ValueError,OverflowError): pass
    return out,gross

def netret(trade,mult,gross):
    fee=2*FEE*mult if gross else 0.0
    return trade["ret"]-fee-(SPREAD+SLIP+FUND)/10000*mult

def metrics(vals):
    if len(vals)<2: return None
    eq=peak=1.0; dd=0.0
    for r in vals:
        eq*=max(.000001,1+r); peak=max(peak,eq); dd=max(dd,(peak-eq)/peak)
    avg=sum(vals)/len(vals); var=sum((x-avg)**2 for x in vals)/len(vals)
    wins=[x for x in vals if x>0]; losses=[x for x in vals if x<0]
    # Trade-return observations are irregular; never annualize them as bar returns.
    ratio=avg/math.sqrt(var) if var>1e-16 else 0.0
    gross_profit=sum(wins); gross_loss=abs(sum(losses))
    return {"trades":len(vals),"return":eq-1,"max_drawdown":dd,
        "return_vol_ratio":ratio,"win_rate":len(wins)/len(vals),
        "profit_factor":gross_profit/gross_loss if gross_loss>1e-12 else (999.0 if gross_profit>0 else 0.0),
        "expectancy":avg}

def run_exchange(exchange,reg):
    path,data=candles_load(exchange); split=int(len(data)*.70)
    train,test=data[:split],data[split:]; rtrain,rtest=regimes(train),regimes(test)
    rankings=defaultdict(list); cache={}; seen_signatures=defaultdict(set)
    for name,(func,grid) in reg.CANDLE_STRATEGIES.items():
        try: combos=reg.expand_param_grid(grid)
        except Exception: continue
        for ix,params in enumerate(combos):
            key=name+"#"+str(ix+1)
            tr,gross=get_trades(func,train,params)
            te,_=get_trades(func,test,params)
            cache[key]=(name,params,gross,te)
            signature=tuple((x["t"],round(x["ret"],8)) for x in tr)
            grouped=defaultdict(list)
            for t in tr:
                rg=rtrain.get(t["entry_t"])
                if rg and rg!="TRANSITION": grouped[rg].append(netret(t,1,gross))
            for rg,vals in grouped.items():
                m=metrics(vals)
                if m and m["trades"]>=MIN_TRADES and m["return"]>0 and signature not in seen_signatures[rg]:
                    seen_signatures[rg].add(signature)
                    rankings[rg].append({"exchange":exchange,"strategy":name,"variant":key,
                        "family":name.split("_")[0].upper(),"params":params,"fee_mode":"gross" if gross else "legacy_net",**m})
    selected={}; holdout=[]; stress=[]
    for rg,items in rankings.items():
        items.sort(key=lambda x:(x["return_vol_ratio"],x["return"]),reverse=True)
        chosen=[]; families=set()
        for x in items:
            if x["family"] in families: continue
            chosen.append(x); families.add(x["family"])
            if len(chosen)>=TOP_N: break
        if not chosen: continue
        selected[rg]=chosen
        for x in chosen:
            name,params,gross,te=cache[x["variant"]]
            vals=[netret(t,1,gross) for t in te if rtest.get(t["entry_t"])==rg and rg!="TRANSITION"]
            m=metrics(vals)
            if m and m["trades"]>=MIN_HOLDOUT_TRADES:
                stress_by_cost={}
                for mult in MULTIPLIERS:
                    sm=metrics([netret(t,mult,gross) for t in te if rtest.get(t["entry_t"])==rg and rg!="TRANSITION"])
                    if sm:
                        stress_by_cost[mult]=sm
                        stress.append({"exchange":exchange,"regime":rg,"strategy":name,"cost_multiplier":mult,**sm})
                stress3=stress_by_cost.get(3.0)
                robust_3x=bool(stress3 and stress3["return"]>0)
                row={"exchange":exchange,"regime":rg,"strategy":name,"variant":x["variant"],
                    "params":params,"fee_mode":"gross" if gross else "legacy_net",
                    "stress_3x_return":stress3["return"] if stress3 else None,
                    "eligible":bool(m["return"]>0 and robust_3x),**m}
                holdout.append(row)
    return {"exchange":exchange,"dataset":str(path),"bars":len(data),"train_bars":len(train),"holdout_bars":len(test),
        "regime_counts":{r:list(rtrain.values()).count(r) for r in sorted(set(rtrain.values()))},
        "selected":selected,"holdout":holdout,"stress":stress}

def bale_send(msg):
    token=os.getenv("BALE_BOT_TOKEN","").strip(); chat=os.getenv("BALE_CHAT_ID","").strip()
    if not token or not chat:
        print("[BALE] skipped: add BALE_BOT_TOKEN and BALE_CHAT_ID repository secrets"); return False
    base="https://tapi.bale.ai/bot"+token+"/"
    try:
        # Validate the credential first, so an invalid token is distinguished
        # from a valid bot with an invalid/unreachable chat ID.
        with urllib.request.urlopen(base+"getMe",timeout=20) as r:
            identity=json.loads(r.read().decode())
        if not identity.get("ok"):
            print("[BALE] getMe rejected:",identity.get("description","unknown error")); return False
        req=urllib.request.Request(base+"sendMessage",
            data=json.dumps({"chat_id":chat,"text":msg[:3900]}).encode(),
            headers={"Content-Type":"application/json"})
        with urllib.request.urlopen(req,timeout=20) as r:
            ans=json.loads(r.read().decode())
        ok=bool(ans.get("ok",False))
        print("[BALE] sent to bot",identity.get("result",{}).get("username","(no username)") if ok else "[BALE] sendMessage rejected: "+str(ans.get("description","unknown error")))
        return ok
    except urllib.error.HTTPError as e:
        try: detail=e.read().decode("utf-8","replace")[:500]
        except Exception: detail="no response body"
        print("[BALE] HTTP",e.code,"verify token/path and chat permissions:",detail)
        return False
    except Exception as e:
        print("[BALE] delivery failed:",repr(e)); return False

def main():
    reg=registry_load(); results=[]
    print("Candle strategy registry:",len(reg.CANDLE_STRATEGIES))
    for ex in EXCHANGES:
        try:
            r=run_exchange(ex,reg); results.append(r)
            print(ex,"bars",r["bars"],"regimes",len(r["selected"]),"holdout candidates",len(r["holdout"]))
        except Exception as e: print(ex,"FAILED",repr(e))
    if not results: raise SystemExit("No exchange passed evaluation")
    alloc=[]
    positive=[x for r in results for x in r["holdout"] if x.get("eligible") is True]
    group_sizes=defaultdict(int)
    for x in positive: group_sizes[(x["exchange"],x["regime"])]+=1
    for x in positive:
        n=group_sizes[(x["exchange"],x["regime"])]
        alloc.append({k:v for k,v in x.items() if k not in ("params","return_vol_ratio")}|
            {"paper_weight":1.0/n,"paper_status":"HISTORICAL_OOS_PAPER_ONLY"})
    payload={"generated_at":datetime.now(timezone.utc).isoformat(),"mode":"HISTORICAL_OUT_OF_SAMPLE_PAPER_ONLY",
        "exchanges":results,"paper_allocations":alloc,
        "cost_model":{"taker_fee_per_side":FEE,"spread_bps_round_trip":SPREAD,"slippage_bps_round_trip":SLIP,
            "funding_bps_per_trade_proxy":FUND,"stress_multipliers":MULTIPLIERS,
            "note":"Gross-mode strategies have explicit fee applied. Legacy strategies retain their embedded fee; spread/slippage/funding overlays are added."},
        "limitations":["Historical OOS trade-return simulation only; not live exchange paper orders.",
            "No order book, queue, latency or market-impact model.",
            "Regime is assigned to trade exit candle because legacy strategy outputs expose only exit timestamp and return, not entry timestamp or full lifecycle. TRANSITION observations are excluded from both ranking and holdout allocation. Holdout candidates require at least MIN_HOLDOUT_TRADES closed trades. Metrics are trade-exit sequence metrics, not mark-to-market portfolio equity; no position overlap or capital contention model is available.",
            "Funding is a one-period-per-trade proxy because entry timestamps and holding duration are not exposed; long-trade funding may be understated."
            "Wallex 1h/4h history is now normalized and candle-smoke-tested, but it remains excluded from regime performance ranking because legacy strategy outputs do not expose position side/lifecycle and Wallex is spot long-only; Aster/Hyperliquid/KuCoin are the current regime-selection venues."]}
    (OUT/"report.json").write_text(json.dumps(payload,indent=2,default=str),encoding="utf-8")
    rows=[{k:v for k,v in x.items() if k!="params"} for x in alloc]
    if rows:
        with (OUT/"paper_allocations.csv").open("w",newline="",encoding="utf-8") as f:
            w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    lines=["📊 Price_bot | Regime research + paper simulation",payload["generated_at"],
        "Mode: historical out-of-sample paper only; no live orders"]
    for r in results:
        lines += ["",r["exchange"]+": "+str(r["bars"])+" bars"]
        for rg,picks in r["selected"].items():
            lines.append(rg+": "+", ".join(x["strategy"] for x in picks)[:200])
        for x in r["holdout"][:8]:
            lines.append("OOS "+x["regime"]+" "+x["strategy"]+" n="+str(x["trades"])+" ret="+format(x["return"],".2%")+" DD="+format(x["max_drawdown"],".2%"))
    lines += ["","Paper candidates: "+str(len(alloc)),
        "Costs: fee "+format(FEE*100,".3f")+"%/side; spread "+str(SPREAD)+"bps; slippage "+str(SLIP)+"bps; funding "+str(FUND)+"bps per trade (one 8h proxy)",
        "Stress: 1x / 1.5x / 2x / 3x","Historical simulation only. Full report in GitHub Actions artifact."]
    payload["bale_report_sent"]=bale_send("\n".join(lines))
    (OUT/"report.json").write_text(json.dumps(payload,indent=2,default=str),encoding="utf-8")
    print("REPORT:",OUT/"report.json","PAPER CANDIDATES:",len(alloc))
    if not alloc: print("NO ELIGIBLE OOS CANDIDATES: remain in cash; do not force allocation.")
if __name__=="__main__": main()
