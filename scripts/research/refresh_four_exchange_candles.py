#!/usr/bin/env python3
"""Refresh normalized 4h BTC OHLCV history for Aster, Hyperliquid and KuCoin.

Public market data only. Raw recovered files are never modified. Wallex is
refreshed separately by refresh_wallex_history.py.
"""
import ccxt, json, math, time, os, urllib.parse, urllib.request
from pathlib import Path
from datetime import datetime, timezone

START=int(datetime(2024,9,18,tzinfo=timezone.utc).timestamp()*1000)
BAR=4*3600000
NOW=lambda:int(time.time()*1000)
CONFIG={
 "aster":{"id":"aster","symbols":["BTC/USDT:USDT","BTC/USDC:USDC","BTC/USDT","BTC/USDC"]},
 "hyperliquid":{"id":"hyperliquid","symbols":["BTC/USDC:USDC","BTC/USDC"]},
 "kucoin":{"id":"kucoinfutures","symbols":["XBTUSDTM","BTC/USDT:USDT","XBT/USDT:USDT"]}
}
REPORT=Path("market-history-refresh-report.json")

def read_rows(path):
    if not Path(path).exists(): return []
    try: raw=json.loads(Path(path).read_text())
    except Exception: return []
    rows=raw if isinstance(raw,list) else raw.get("candles",[])
    out=[]
    for x in rows:
        try:
            r={"t":int(x["t"]),"o":float(x["o"]),"h":float(x["h"]),
               "l":float(x["l"]),"c":float(x["c"]),"v":float(x["v"])}
            if r["t"]>0 and min(r["o"],r["h"],r["l"],r["c"])>0 and r["v"]>=0:
                if r["h"]>=max(r["o"],r["l"],r["c"]) and r["l"]<=min(r["o"],r["h"],r["c"]):
                    out.append(r)
        except Exception: continue
    return out

def main():
    report={}
    for venue,cfg in CONFIG.items():
        raw_path=Path("recovered_data")/venue
        existing=[]
        for p in raw_path.glob("*.json"):
            if "funding" not in p.name.lower() and ("BTC" in p.name.upper() or "XBT" in p.name.upper()) and "4H" in p.name.upper():
                existing.extend(read_rows(p))
        out_path=Path("recovered_data_normalized")/venue/"BTCUSDT_4h.json"
        existing.extend(read_rows(out_path))
        merged={x["t"]:x for x in existing}
        errors=[]; added=0; symbol=None; exchange_id=cfg["id"]
        full_refresh=os.getenv("MARKET_FULL_REFRESH","0")=="1" or not out_path.exists()
        cursor_seed=START if full_refresh or not merged else max(START,max(merged)-2*BAR)
        try:
            if venue=="kucoin":
                symbol="XBTUSDTM"; cursor=cursor_seed; last_seen=None
                for page in range(40):
                    chunk_end=min(cursor+500*BAR-1,NOW())
                    query=urllib.parse.urlencode({"symbol":symbol,"granularity":240,"from":cursor,"to":chunk_end})
                    req=urllib.request.Request("https://api-futures.kucoin.com/api/v1/kline/query?"+query,
                        headers={"User-Agent":"PriceBot-Research/1.0"})
                    with urllib.request.urlopen(req,timeout=30) as response:
                        payload=json.loads(response.read().decode())
                    if payload.get("code")!="200000":
                        raise RuntimeError("KuCoin Futures kline API: "+str(payload.get("msg",payload.get("code"))))
                    batch=payload.get("data",[])
                    if not batch: break
                    valid_ts=[]; fresh=0
                    for x in batch:
                        try:
                            t=int(x[0]); o,h,l,cl,v=[float(z) for z in x[1:6]]
                            if t+BAR>NOW() or min(o,h,l,cl)<=0 or v<0: continue
                            if h<max(o,l,cl) or l>min(o,h,cl): continue
                            if t not in merged: fresh+=1
                            merged[t]={"t":t,"o":o,"h":h,"l":l,"c":cl,"v":v}
                            valid_ts.append(t)
                        except Exception: continue
                    added+=fresh
                    latest=max(valid_ts) if valid_ts else None
                    if latest is None or latest<=cursor or latest==last_seen: break
                    last_seen=latest; cursor=latest+BAR
                    if cursor>=NOW(): break
                    time.sleep(0.25)
            else:
                ex=getattr(ccxt,exchange_id)({"enableRateLimit":True,"timeout":30000,
                    "options":{"defaultType":"swap"}})
                markets=ex.load_markets()
                symbol=next((s for s in cfg["symbols"] if s in markets),None)
                if symbol is None:
                    choices=[s for s,m in markets.items() if m.get("base") in ("BTC","XBT")
                        and m.get("quote") in ("USDT","USDC") and (m.get("swap") or m.get("contract"))]
                    if not choices: raise RuntimeError("BTC stablecoin perpetual market not found")
                    symbol=sorted(choices)[0]
                if not ex.has.get("fetchOHLCV"): raise RuntimeError("CCXT OHLCV unsupported")
                cursor=cursor_seed; last_seen=None
                for page in range(40):
                    try: batch=ex.fetch_ohlcv(symbol,"4h",since=cursor,limit=500)
                    except Exception as exc:
                        errors.append("page "+str(page+1)+": "+repr(exc)[:220]); break
                    if not batch: break
                    fresh=0; valid_ts=[]
                    for x in batch:
                        try:
                            t=int(x[0]); o,h,l,cl,v=[float(z) for z in x[1:6]]
                            if t+BAR>NOW() or min(o,h,l,cl)<=0 or v<0: continue
                            if h<max(o,l,cl) or l>min(o,h,cl): continue
                            if t not in merged: fresh+=1
                            merged[t]={"t":t,"o":o,"h":h,"l":l,"c":cl,"v":v}
                            valid_ts.append(t)
                        except Exception: continue
                    added+=fresh
                    latest=max(valid_ts) if valid_ts else None
                    if latest is None or latest<=cursor or latest==last_seen: break
                    last_seen=latest; cursor=latest+BAR
                    if cursor>=NOW(): break
                    time.sleep(ex.rateLimit/1000 if getattr(ex,"rateLimit",0) else 0.2)
        except Exception as exc:
            errors.append("connect: "+repr(exc)[:300])
        rows=[merged[k] for k in sorted(merged) if k+BAR<=NOW()]
        gaps=[(b["t"]-a["t"])/3600000 for a,b in zip(rows,rows[1:]) if b["t"]-a["t"]>6*3600000]
        out_path.parent.mkdir(parents=True,exist_ok=True)
        out_path.write_text(json.dumps(rows,indent=2),encoding="utf-8")
        age=round((NOW()-rows[-1]["t"])/3600000,2) if rows else None
        report[venue]={"exchange_id":exchange_id,"symbol":symbol,"raw_rows":len(existing),"refresh_mode":"full" if full_refresh else "incremental_tail",
            "api_new_rows":added,"normalized_rows":len(rows),
            "start":rows[0]["t"] if rows else None,"end":rows[-1]["t"] if rows else None,
            "age_hours":age,"gaps_over_6h":len(gaps),
            "max_gap_hours":max(gaps) if gaps else 0,"errors":errors,
            "raw_preserved":True}
        print(venue,report[venue])
    REPORT.write_text(json.dumps(report,indent=2),encoding="utf-8")
    print("REPORT",REPORT)

if __name__=="__main__": main()
