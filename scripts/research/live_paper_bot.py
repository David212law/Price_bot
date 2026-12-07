#!/usr/bin/env python3
"""Live public-market paper monitor for Aster, Hyperliquid, KuCoin and Wallex.
Uses only the OOS-validated selection file; empty selection means stay in cash.
Funding settlements are fetched from public exchange history before closing derivative sleeves.
No private credentials, no order endpoints, no live trading.
"""
import json, os, time, math, urllib.request, urllib.parse, sys, types, importlib, inspect
from pathlib import Path
from datetime import datetime, timezone
import ccxt
import pandas as pd
import vectorbt as vbt

STATE_PATH = Path(os.getenv("PAPER_STATE_PATH", "runtime-state/live-paper.json"))
REPORT_DIR = Path("live-paper-report")
REPORT_DIR.mkdir(exist_ok=True)
TIMEFRAME = "4h"
BAR_MS = 4 * 3600000
LIMIT = 500
FEE = {"aster": 0.0006, "hyperliquid": 0.0006, "kucoin": 0.0006, "wallex": 0.0026}
SPREAD_BPS = float(os.getenv("PAPER_SPREAD_BPS", "2"))
SLIPPAGE_BPS = float(os.getenv("PAPER_SLIPPAGE_BPS", "3"))
FUNDING_BPS_8H = float(os.getenv("PAPER_FUNDING_BPS_8H", "1"))
RISK_FRACTION = 0.10
STOP_PCT = 0.02
TAKE_PCT = 0.04
MAX_STALE_SECONDS = 8 * 3600

def utc_now():
    return datetime.now(timezone.utc).isoformat()

def read_state():
    if STATE_PATH.exists():
        try:
            state = json.loads(STATE_PATH.read_text())
            if isinstance(state, dict) and isinstance(state.get("positions", {}), dict):
                return state
        except Exception as exc:
            print("[STATE] invalid persisted state; refusing to overwrite:", repr(exc))
            raise
    return {"version": 1, "created_at": utc_now(), "updated_at": utc_now(),
            "initial_capital": {"aster": 1000.0, "hyperliquid": 1000.0,
                                "kucoin": 1000.0, "wallex": 100000000.0},
            "cash": {"aster": 1000.0, "hyperliquid": 1000.0,
                     "kucoin": 1000.0, "wallex": 100000000.0},
            "positions": {}, "last_candle": {}, "trades": [], "errors": []}

def save_state(state):
    STATE_PATH.parent.mkdir(parents=True, exist_ok=True)
    tmp = STATE_PATH.with_suffix(".tmp")
    tmp.write_text(json.dumps(state, ensure_ascii=False, indent=2))
    tmp.replace(STATE_PATH)

def normalize_ohlcv(rows):
    out=[]
    for r in rows:
        try:
            ts,o,h,l,c,v = int(r[0]), *[float(x) for x in r[1:6]]
            if min(o,h,l,c) <= 0 or v < 0 or h < max(o,l,c) or l > min(o,h,c):
                continue
            out.append([ts,o,h,l,c,v])
        except Exception:
            continue
    dedup={r[0]:r for r in out}
    return [dedup[k] for k in sorted(dedup)]

def ccxt_candles(exchange_id):
    cls=getattr(ccxt, exchange_id)
    market_type = "spot" if exchange_id == "kucoin" else "swap"
    ex=cls({"enableRateLimit": True, "timeout": 30000,
            "options": {"defaultType": market_type}})
    markets=ex.load_markets()
    candidates=[]
    for symbol,m in markets.items():
        if m.get("base") in ("BTC","XBT") and m.get("quote") in ("USDT","USDC") and m.get("active") is not False:
            if m.get("swap") or m.get("contract"):
                candidates.append(symbol)
    if not candidates:
        candidates=[s for s,m in markets.items() if m.get("base") in ("BTC","XBT") and m.get("quote") in ("USDT","USDC") and m.get("active") is not False]
    if not candidates:
        raise RuntimeError("BTC stablecoin market not found")
    symbol=sorted(candidates, key=lambda s: (":USDT" not in s and ":USDC" not in s, s))[0]
    rows=normalize_ohlcv(ex.fetch_ohlcv(symbol, TIMEFRAME, limit=LIMIT))
    return symbol, rows

def kucoin_candles():
    # Official public KuCoin Futures kline endpoint; 4h granularity is 240 minutes.
    now_ms=int(time.time()*1000)
    query=urllib.parse.urlencode({"symbol":"XBTUSDTM","granularity":240,"to":now_ms})
    req=urllib.request.Request("https://api-futures.kucoin.com/api/v1/kline/query?"+query,
        headers={"User-Agent":"PriceBot-Research/1.0"})
    with urllib.request.urlopen(req,timeout=25) as r:
        payload=json.loads(r.read().decode())
    if payload.get("code")!="200000":
        raise RuntimeError("KuCoin Futures kline API: "+str(payload.get("msg",payload.get("code"))))
    rows=[]
    # Futures row: [time_ms, open, high, low, close, volume, turnover].
    for row in payload.get("data",[]):
        try:
            rows.append([int(row[0]),float(row[1]),float(row[2]),float(row[3]),
                         float(row[4]),float(row[5])])
        except (IndexError,TypeError,ValueError):
            continue
    return "XBTUSDTM",normalize_ohlcv(rows)

def wallex_candles():
    base="https://api.wallex.ir"
    req=urllib.request.Request(base+"/v1/markets", headers={"User-Agent":"PriceBot-Research/1.0"})
    with urllib.request.urlopen(req,timeout=40) as r:
        markets=json.loads(r.read().decode())
    symbols=markets.get("result",{}).get("symbols",{})
    symbol=next((s for s in ("BTCUSDT","BTCTMN") if s in symbols),None)
    if not symbol:
        raise RuntimeError("Wallex BTCUSDT/BTCTMN market unavailable")
    now=int(time.time())
    query=urllib.parse.urlencode({"symbol":symbol,"resolution":"240","from":now-LIMIT*4*3600,"to":now})
    req=urllib.request.Request(base+"/v1/udf/history?"+query,headers={"User-Agent":"PriceBot-Research/1.0"})
    with urllib.request.urlopen(req,timeout=40) as r:
        d=json.loads(r.read().decode())
    if d.get("s")!="ok":
        raise RuntimeError("Wallex history status: "+str(d.get("s")))
    rows=[]
    for i,ts in enumerate(d.get("t",[])):
        try:
            rows.append([int(ts)*1000,float(d["o"][i]),float(d["h"][i]),float(d["l"][i]),float(d["c"][i]),float(d.get("v",[0]*len(d["t"]))[i])])
        except Exception:
            continue
    return symbol, normalize_ohlcv(rows)

def fetch_all():
    data={}
    for ex,ccxt_id in (("aster","aster"),("hyperliquid","hyperliquid")):
        try:
            symbol,rows=ccxt_candles(ccxt_id)
            data[ex]={"symbol":symbol,"rows":rows,"quote":"USDT"}
        except Exception as exc:
            data[ex]={"error":str(exc)[:240]}
    try:
        symbol,rows=kucoin_candles()
        data["kucoin"]={"symbol":symbol,"rows":rows,"quote":"USDT"}
    except Exception as exc:
        data["kucoin"]={"error":str(exc)[:240]}
    try:
        symbol,rows=wallex_candles()
        data["wallex"]={"symbol":symbol,"rows":rows,"quote":"TMN" if symbol.endswith("TMN") else "USDT"}
    except Exception as exc:
        time.sleep(5)
        try:
            symbol,rows=wallex_candles()
            data["wallex"]={"symbol":symbol,"rows":rows,"quote":"TMN" if symbol.endswith("TMN") else "USDT"}
        except Exception as retry_exc:
            data["wallex"]={"error":"first="+str(exc)[:100]+"; retry="+str(retry_exc)[:120]}
    return data

def load_strategy_registry():
    lib_path=Path("recovered_strategies/library")
    pkg=types.ModuleType("strategies"); pkg.__path__=[]
    lib=types.ModuleType("strategies.library"); lib.__path__=[str(lib_path)]
    sys.modules["strategies"]=pkg; sys.modules["strategies.library"]=lib
    return importlib.import_module("strategies.library.registry")

def current_regime(rows):
    # Keep live regime state machine identical to the causal research classifier.
    if len(rows)<80: return "TRANSITION"
    close=[float(r[4]) for r in rows]
    ret=[0.0]*len(close)
    for i in range(1,len(close)):
        ret[i]=math.log(close[i]/close[i-1]) if close[i-1]>0 else 0.0
    vol=pd.Series(ret).rolling(20,min_periods=15).std().fillna(0).tolist()
    labels={}; stable=None; candidate=None; confirmations=0
    for i in range(60,len(rows)):
        if int(rows[i][0])-int(rows[i-1][0])>6*3600000:
            labels[int(rows[i][0])]="TRANSITION"; stable=None; candidate=None; confirmations=0
            continue
        trend=close[i-1]/close[i-8]-1 if close[i-8] else 0.0
        ma20=sum(close[i-20:i])/20; ma60=sum(close[i-60:i])/60; v=float(vol[i-1])
        if v>=0.035: raw="CRISIS_VOL"
        elif trend>=0.035 and ma20>ma60: raw="TREND_UP"
        elif trend<=-0.035 and ma20<ma60: raw="TREND_DOWN"
        elif v<0.008: raw="RANGE_LOW"
        else: raw="RANGE_HIGH"
        if stable is None:
            if raw==candidate: confirmations+=1
            else: candidate=raw; confirmations=1
            if confirmations>=2: stable=raw; candidate=None; confirmations=0
            labels[int(rows[i][0])]=stable or "TRANSITION"
        elif raw==stable:
            candidate=None; confirmations=0; labels[int(rows[i][0])]=stable
        else:
            if raw==candidate: confirmations+=1
            else: candidate=raw; confirmations=1
            if confirmations>=2:
                stable=raw; candidate=None; confirmations=0; labels[int(rows[i][0])]=stable
            else: labels[int(rows[i][0])]="TRANSITION"
    return labels.get(int(rows[-1][0]),"TRANSITION")

def load_live_config():
    p=Path("research-live-config.json")
    if not p.exists(): return {"exchanges":{}}
    try:
        cfg=json.loads(p.read_text())
        return cfg if isinstance(cfg.get("exchanges"),dict) else {"exchanges":{}}
    except Exception as exc:
        print("[CONFIG] invalid live config; refusing strategy execution:",repr(exc))
        return {"exchanges":{}}

def evaluate_selected(registry, rows, candidates):
    candles=[{"t":r[0],"o":r[1],"h":r[2],"l":r[3],"c":r[4],"v":r[5]} for r in rows]
    out={}
    for candidate in candidates:
        try:
            func,grid,kind=registry.get_strategy(candidate["strategy"])
            params=dict(candidate.get("params",{}))
            result=func(candles,**params)
            out[candidate["variant"]]={"open":getattr(result,"open_position",None),
                "closed":list(result),"weight":float(candidate.get("weight",0.0)),
                "strategy":candidate["strategy"],"regime":candidate.get("regime")}
        except Exception as exc:
            out[candidate.get("variant",candidate.get("strategy","unknown"))]={"error":repr(exc)[:180]}
    return out

def fetch_funding_settlements(exchange,symbol,since_ms):
    if exchange=="wallex": return [],None
    now_ms=int(time.time()*1000)
    try:
        if exchange=="kucoin":
            query=urllib.parse.urlencode({"symbol":"XBTUSDTM","from":int(since_ms),"to":now_ms})
            req=urllib.request.Request("https://api-futures.kucoin.com/api/v1/contract/funding-rates?"+query,
                headers={"User-Agent":"PriceBot-Research/1.0"})
            with urllib.request.urlopen(req,timeout=20) as r: payload=json.loads(r.read().decode())
            if payload.get("code")!="200000": raise RuntimeError("KuCoin funding API: "+str(payload.get("msg",payload.get("code"))))
            rows=[]
            for x in payload.get("data",[]):
                try: rows.append({"t":int(x["timepoint"]),"rate":float(x["fundingRate"])})
                except Exception: continue
            return rows,None
        ex=getattr(ccxt,exchange)({"enableRateLimit":True,"timeout":20000,
            "options":{"defaultType":"swap"}})
        if not ex.has.get("fetchFundingRateHistory"):
            raise RuntimeError("CCXT funding history unsupported")
        rows=ex.fetch_funding_rate_history(symbol,since=int(since_ms),limit=1000)
        out=[]
        for x in rows:
            try:
                t=int(x.get("timestamp") or x.get("info",{}).get("fundingTime"))
                rate=float(x.get("fundingRate",x.get("info",{}).get("fundingRate")))
                if t>=since_ms and math.isfinite(rate): out.append({"t":t,"rate":rate})
            except Exception: continue
        return out,None
    except Exception as exc:
        return [],repr(exc)[:220]

def update_position_funding(pos):
    exchange=pos["exchange"]
    if exchange=="wallex": return None
    since=int(pos.get("last_funding_ts",pos["entry_t"]))
    rows,error=fetch_funding_settlements(exchange,pos.get("symbol",""),since)
    if not error and not rows and int(time.time()*1000)-since>9*3600000:
        error="no funding settlements returned for a period longer than 9h"
    if error:
        pos["funding_unverified"]=True
        pos["funding_error"]=error
        return error
    last=since
    for row in sorted(rows,key=lambda x:x["t"]):
        if row["t"]<=since: continue
        direction=1.0 if pos["side"]=="LONG" else -1.0
        pos["funding_paid"]=float(pos.get("funding_paid",0.0))+pos["qty"]*pos["entry"]*row["rate"]*direction
        last=max(last,row["t"])
    pos["last_funding_ts"]=last
    pos["funding_unverified"]=False
    pos.pop("funding_error",None)
    return None

def net_pnl(pos, exit_price, exchange):
    side=pos["side"]; entry=pos["entry"]; qty=pos["qty"]
    gross=qty*(exit_price-entry)*(1 if side=="LONG" else -1)
    notional=qty*(entry+exit_price)
    fees=notional*FEE[exchange]
    spread_slip=notional*(SPREAD_BPS+SLIPPAGE_BPS)/20000
    funding=float(pos.get("funding_paid",0.0))
    if exchange!="wallex" and pos.get("funding_unverified"):
        last_ts=float(pos.get("last_funding_ts",pos.get("entry_t",int(time.time()*1000))))/1000
        held=max(0,time.time()-last_ts)
        fallback=qty*entry*(FUNDING_BPS_8H/10000)*(held/(8*3600))
        funding+=fallback*(1 if side=="LONG" else -1)
    return gross-fees-spread_slip-funding

def protective_exit(pos, candle):
    """Return the portfolio hard-stop/take fill for this closed candle, stop first."""
    if pos["side"]=="LONG":
        if float(candle[3])<=float(pos["stop"]): return float(pos["stop"]),"PORTFOLIO_STOP"
        if float(candle[2])>=float(pos["take"]): return float(pos["take"]),"PORTFOLIO_TAKE"
    else:
        if float(candle[2])>=float(pos["stop"]): return float(pos["stop"]),"PORTFOLIO_STOP"
        if float(candle[3])<=float(pos["take"]): return float(pos["take"]),"PORTFOLIO_TAKE"
    return None

def report_line(state, statuses, events):
    lines=["🧪 ربات آزمایشی زنده | گزارش بازار","زمان: "+utc_now(),"اتصال بازار:"]
    for ex,d in statuses.items():
        if d.get("error"): lines.append("❌ "+ex+": "+d["error"][:90])
        else:
            lines.append("✅ "+ex+" | "+d["symbol"]+" | "+str(d["bars"])+" کندل | "+d["last_time"])
            if d.get("regime"): lines.append("رژیم: "+d["regime"]+" | استراتژی واجد شرایط: "+str(d.get("eligible_strategies",0)))
            if d.get("funding_warnings"): lines.append("هشدار فاندینگ: "+str(d["funding_warnings"][0])[:100])
    lines += ["", "پوزیشن‌های مجازی باز: "+str(len(state["positions"])),
              "معاملات بسته‌شده: "+str(len(state["trades"]))]
    if events:
        lines += ["", "رویدادهای این نوبت:"] + ["• "+x for x in events[:12]]
    else:
        lines += ["", "در این نوبت معامله جدیدی ثبت نشد."]
    if not any(d.get("eligible_strategies",0)>0 for d in statuses.values()):
        lines += ["", "هیچ استراتژی از آزمون OOS عبور نکرده است؛ سرمایه در حالت نقد می‌ماند."]
    lines += ["", "هشدار: داده زنده؛ معاملات فقط شبیه‌سازی هستند. هیچ سفارش واقعی ارسال نمی‌شود."]
    return "\n".join(lines)[:3900]

def send_bale(message):
    token=os.getenv("BALE_BOT_TOKEN","").strip(); chat=os.getenv("BALE_CHAT_ID","").strip()
    if not token or not chat:
        print("[BALE] missing BALE_BOT_TOKEN / BALE_CHAT_ID"); return False
    base="https://tapi.bale.ai/bot"+token+"/"
    try:
        with urllib.request.urlopen(base+"getMe",timeout=15) as r:
            me=json.loads(r.read().decode())
        if not me.get("ok"):
            print("[BALE] getMe rejected:",me); return False
        body=json.dumps({"chat_id":chat,"text":message}).encode()
        req=urllib.request.Request(base+"sendMessage",data=body,headers={"Content-Type":"application/json"})
        with urllib.request.urlopen(req,timeout=15) as r:
            result=json.loads(r.read().decode())
        print("[BALE] delivered" if result.get("ok") else "[BALE] sendMessage rejected: "+str(result))
        return bool(result.get("ok"))
    except Exception as exc:
        print("[BALE] delivery error:",repr(exc)); return False

def run():
    state=read_state()
    fetched=fetch_all()
    statuses={}; events=[]; state_changed=False
    registry=load_strategy_registry()
    config=load_live_config()
    for exchange,d in fetched.items():
        if d.get("error"):
            statuses[exchange]=d
            state["errors"].append({"time":utc_now(),"exchange":exchange,"error":d["error"]})
            state_changed=True
            continue
        rows=d["rows"]
        if len(rows)<80:
            statuses[exchange]={"error":"insufficient valid candles: "+str(len(rows))}
            continue
        now_ms=int(time.time()*1000)
        rows=[r for r in rows if r[0]+BAR_MS<=now_ms]
        if len(rows)<80:
            statuses[exchange]={"error":"not enough closed 4h candles"}
            continue
        last=rows[-1]; age=(now_ms-last[0])/1000
        if age>MAX_STALE_SECONDS:
            statuses[exchange]={"error":"stale candle data age_seconds="+str(int(age))}
            continue
        symbol=d["symbol"]; keybase=exchange+":"+symbol
        statuses[exchange]={"symbol":symbol,"bars":len(rows),
            "last_time":datetime.fromtimestamp(last[0]/1000,timezone.utc).isoformat()}
        last_key=keybase
        if state["last_candle"].get(last_key)==last[0]:
            continue
        regime=current_regime(rows)
        venue_cfg=config.get("exchanges",{}).get(exchange,{})
        candidates=[]
        for item in venue_cfg.get("regimes",{}).get(regime,[]):
            candidates.append({**item,"regime":regime})
        if len(candidates)>1:
            statuses[exchange]["selection_error"]="exclusive policy violation: more than one strategy configured for active regime"
            candidates=[]
        evaluated=evaluate_selected(registry,rows,candidates) if candidates else {}
        statuses[exchange]["regime"]=regime
        statuses[exchange]["eligible_strategies"]=len(candidates)
        state["last_candle"][last_key]=last[0]
        state_changed=True
        active_keys=set()
        price=last[4]
        for existing in state["positions"].values():
            if existing.get("exchange")==exchange:
                funding_error=update_position_funding(existing)
                if funding_error: statuses[exchange].setdefault("funding_warnings",[]).append(funding_error)
        selected_keys={keybase+":"+x["variant"] for x in candidates}
        # Close a prior regime/strategy sleeve before evaluating any new entry.
        for old_key,old_pos in list(state["positions"].items()):
            if old_pos.get("exchange")==exchange and old_key not in selected_keys:
                hard_exit=protective_exit(old_pos,last)
                exit_price,reason=hard_exit if hard_exit else (price,"EXCLUSIVE_REGIME_SWITCH")
                pnl=net_pnl(old_pos,exit_price,exchange)
                state["cash"][exchange]+=old_pos["margin"]+pnl
                state["trades"].append({"exchange":exchange,"symbol":symbol,"strategy":old_pos["strategy"],
                    "variant":old_pos.get("variant"),"side":old_pos["side"],"entry":old_pos["entry"],
                    "exit":exit_price,"pnl":round(pnl,6),"reason":reason,"closed_at":utc_now()})
                events.append(f"CLOSE {exchange}/{old_pos['strategy']} PnL {pnl:+.4f} ({reason})")
                del state["positions"][old_key]
        for variant,result in evaluated.items():
            pkey=keybase+":"+variant
            if result.get("error"):
                statuses[exchange].setdefault("strategy_errors",[]).append(result["error"])
                continue
            active_keys.add(pkey)
            open_signal=result.get("open")
            pos=state["positions"].get(pkey)
            if pos:
                closed=next((x for x in result.get("closed",[])
                    if int(x.get("entry_t") or -1)==int(pos.get("entry_t",-2))),None)
                same_open=bool(open_signal and int(open_signal.get("entry_t",-1))==int(pos.get("entry_t",-2))
                    and open_signal.get("side")==pos.get("side") and pos.get("regime")==regime)
                hard_exit=protective_exit(pos,last)
                if hard_exit or closed:
                    exit_price,reason=hard_exit if hard_exit else (float(closed["exit_price"]),"STRATEGY_EXIT")
                    pnl=net_pnl(pos,exit_price,exchange)
                    state["cash"][exchange]+=pos["margin"]+pnl
                    state["trades"].append({"exchange":exchange,"symbol":symbol,"strategy":pos["strategy"],
                        "variant":variant,"side":pos["side"],"entry":pos["entry"],"exit":exit_price,
                        "pnl":round(pnl,6),"reason":reason,"closed_at":utc_now()})
                    events.append(f"CLOSE {exchange}/{pos['strategy']} PnL {pnl:+.4f} ({reason})")
                    del state["positions"][pkey]; pos=None
                elif not same_open:
                    pnl=net_pnl(pos,price,exchange)
                    state["cash"][exchange]+=pos["margin"]+pnl
                    state["trades"].append({"exchange":exchange,"symbol":symbol,"strategy":pos["strategy"],
                        "variant":variant,"side":pos["side"],"entry":pos["entry"],"exit":price,
                        "pnl":round(pnl,6),"reason":"REGIME_OR_SIGNAL_EXIT","closed_at":utc_now()})
                    events.append(f"CLOSE {exchange}/{pos['strategy']} PnL {pnl:+.4f} (SIGNAL/REGIME)")
                    del state["positions"][pkey]; pos=None
            if not pos and open_signal and not any(x.get("exchange")==exchange for x in state["positions"].values()):
                entry_t=int(open_signal.get("entry_t",0))
                # Never adopt a position opened before this live monitor observed its signal.
                if entry_t!=last[0]:
                    continue
                side=open_signal.get("side")
                if exchange=="wallex" and side!="LONG": continue
                weight=float(result.get("weight",0.0))
                if side not in ("LONG","SHORT") or weight<=0: continue
                entry=float(open_signal.get("entry",price))
                equity=state["cash"][exchange]+sum(x["margin"] for x in state["positions"].values() if x["exchange"]==exchange)
                margin=min(state["cash"][exchange],equity*weight)
                if margin<=0 or entry<=0: continue
                qty=margin/entry
                # Match the portfolio-level protective limits used by the backtest.
                stop=float(entry*(1-STOP_PCT if side=="LONG" else 1+STOP_PCT))
                take=float(entry*(1+TAKE_PCT if side=="LONG" else 1-TAKE_PCT))
                state["cash"][exchange]-=margin
                state["positions"][pkey]={"exchange":exchange,"symbol":symbol,"strategy":result["strategy"],
                    "variant":variant,"regime":regime,"entry_t":entry_t,"side":side,"entry":entry,
                    "qty":qty,"margin":margin,"stop":stop,"take":take,
                    "opened_at":utc_now(),"opened_epoch":time.time(),"weight":weight,
                    "funding_paid":0.0,"last_funding_ts":entry_t,"funding_unverified":False}
                events.append(f"OPEN {exchange}/{result['strategy']} {side} @ {entry:.6g} weight={weight:.1%}")
        # Close stale sleeves when their strategy is no longer selected in this regime.
        for pkey,pos in list(state["positions"].items()):
            if pos["exchange"]!=exchange or pkey in active_keys: continue
            hard_exit=protective_exit(pos,last)
            exit_price,reason=hard_exit if hard_exit else (price,"REGIME_TRANSITION_OR_DESELECTION")
            pnl=net_pnl(pos,exit_price,exchange)
            state["cash"][exchange]+=pos["margin"]+pnl
            state["trades"].append({"exchange":exchange,"symbol":symbol,"strategy":pos["strategy"],
                "variant":pos.get("variant"),"side":pos["side"],"entry":pos["entry"],"exit":exit_price,
                "pnl":round(pnl,6),"reason":reason,"closed_at":utc_now()})
            events.append(f"CLOSE {exchange}/{pos['strategy']} PnL {pnl:+.4f} ({reason})")
            del state["positions"][pkey]
    state["trades"]=state["trades"][-2000:]
    state["errors"]=state["errors"][-500:]
    if state_changed:
        state["updated_at"]=utc_now()
        save_state(state)
    payload={"generated_at":utc_now(),"statuses":statuses,"events":events,
        "open_positions":list(state["positions"].values()),"closed_trades":state["trades"][-200:],
        "cash":state["cash"],"mode":"OOS_VALIDATED_STRATEGY_PAPER_ONLY",
        "config_generated_at":config.get("generated_at"),
        "eligible_strategy_count":sum(len(v) for x in config.get("exchanges",{}).values() for v in x.get("regimes",{}).values())}
    (REPORT_DIR/"report.json").write_text(json.dumps(payload,ensure_ascii=False,indent=2))
    (REPORT_DIR/"report.txt").write_text(report_line(state,statuses,events))
    print(report_line(state,statuses,events))
    send_bale(report_line(state,statuses,events))
    if not any(not x.get("error") for x in statuses.values()):
        raise SystemExit("All exchange data connections failed")

if __name__=="__main__":
    run()
