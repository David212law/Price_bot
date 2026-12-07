#!/usr/bin/env python3
"""Refresh recent BTC funding observations for Aster and KuCoin via public CCXT APIs.

Writes normalized copies only; recovered_data raw files are never modified.
"""
import ccxt, json, math, time
from pathlib import Path

CONFIG={
 "aster":{"exchange":"aster","raw":"recovered_data/aster/BTCUSDT_funding.json",
          "out":"recovered_data_normalized/aster/BTC_funding.json",
          "symbols":["BTC/USDT:USDT","BTC/USDT"],"interval_ms":8*3600000},
 "kucoin":{"exchange":"kucoinfutures","raw":"recovered_data/kucoin/XBTUSDTM_funding.json",
           "out":"recovered_data_normalized/kucoin/BTC_funding.json",
           "symbols":["XBTUSDTM","BTC/USDT:USDT","XBT/USDT:USDT"],"interval_ms":8*3600000}
}
REPORT=Path("recent-funding-refresh-report.json")

def normalize_raw(path):
    if not Path(path).exists(): return []
    raw=json.loads(Path(path).read_text()); out=[]
    for x in raw:
        try:
            t=int(x.get("t",x.get("timepoint")))
            rate=float(x.get("rate",x.get("fundingRate")))
            if t>0 and math.isfinite(rate) and abs(rate)<=0.02:
                out.append({"t":t,"rate":rate})
        except Exception: pass
    return out

def main():
    report={}
    now=int(time.time()*1000)
    for venue,cfg in CONFIG.items():
        base=normalize_raw(cfg["raw"])
        dedup={x["t"]:x for x in base}
        last=max(dedup) if dedup else now-30*86400000
        start=last+cfg["interval_ms"]
        added=[]; error=None; symbol=None
        if start<now:
            try:
                ex=getattr(ccxt,cfg["exchange"])({"enableRateLimit":True,"timeout":25000,
                    "options":{"defaultType":"swap"}})
                markets=ex.load_markets()
                symbol=next((s for s in cfg["symbols"] if s in markets),None)
                if symbol is None:
                    candidates=[s for s,m in markets.items() if m.get("base") in ("BTC","XBT")
                        and m.get("quote")=="USDT" and (m.get("swap") or m.get("contract"))]
                    if not candidates: raise RuntimeError("BTC USDT perpetual market not found")
                    symbol=sorted(candidates)[0]
                if not ex.has.get("fetchFundingRateHistory"):
                    raise RuntimeError("CCXT exchange does not support fetchFundingRateHistory")
                rates=ex.fetch_funding_rate_history(symbol,since=start,limit=1000)
                for x in rates:
                    try:
                        t=int(x.get("timestamp") or x.get("info",{}).get("fundingTime"))
                        rate=float(x.get("fundingRate",x.get("info",{}).get("fundingRate")))
                        if start<=t<=now and math.isfinite(rate) and abs(rate)<=0.02:
                            added.append({"t":t,"rate":rate})
                    except Exception: continue
            except Exception as exc:
                error=repr(exc)[:300]
        for x in added: dedup[x["t"]]=x
        merged=sorted(dedup.values(),key=lambda x:x["t"])
        out=Path(cfg["out"]); out.parent.mkdir(parents=True,exist_ok=True)
        out.write_text(json.dumps(merged,indent=2),encoding="utf-8")
        last_after=merged[-1]["t"] if merged else None
        report[venue]={"exchange_id":cfg["exchange"],"symbol":symbol,
            "raw_rows":len(base),"new_rows":len(added),"normalized_rows":len(merged),
            "raw_end":last,"normalized_end":last_after,
            "age_hours_after":round((now-last_after)/3600000,2) if last_after else None,
            "error":error,"raw_preserved":True}
        print(venue,report[venue])
        time.sleep(0.25)
    REPORT.write_text(json.dumps(report,indent=2),encoding="utf-8")
    print("REPORT",REPORT)

if __name__=="__main__": main()
