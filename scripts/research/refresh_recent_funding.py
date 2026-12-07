#!/usr/bin/env python3
"""Refresh recent BTC funding observations for Aster and KuCoin via public CCXT APIs.

Writes normalized copies only; recovered_data raw files are never modified.
"""
import ccxt, json, math, time, urllib.parse, urllib.request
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
        ordered=sorted(dedup.values(),key=lambda x:x["t"])
        last=ordered[-1]["t"] if ordered else now-30*86400000
        error_list=[]; symbol=None; added=[]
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
            ranges=[]
            for a,b in zip(ordered,ordered[1:]):
                if b["t"]-a["t"]>int(1.5*cfg["interval_ms"]):
                    ranges.append((a["t"]+cfg["interval_ms"],b["t"]-1,"historical_gap"))
            if last+cfg["interval_ms"]<now:
                ranges.append((last+cfg["interval_ms"],now,"trailing"))
            for range_start,range_end,kind in ranges:
                if range_end<range_start: continue
                try:
                    added_here=[]
                    if venue=="kucoin":
                        # Official public Futures funding-history endpoint; CCXT's
                        # range call can omit older holes in the same time window.
                        # Query bounded windows to stay below the public endpoint's
                        # practical response cap and fill both gaps and the trailing tail.
                        cursor=range_start
                        while cursor<=range_end:
                            chunk_end=min(cursor+20*86400000-1,range_end)
                            query=urllib.parse.urlencode({"symbol":"XBTUSDTM","from":cursor,"to":chunk_end})
                            req=urllib.request.Request("https://api-futures.kucoin.com/api/v1/contract/funding-rates?"+query,
                                headers={"User-Agent":"PriceBot-Research/1.0"})
                            with urllib.request.urlopen(req,timeout=25) as response:
                                payload=json.loads(response.read().decode())
                            if payload.get("code")!="200000":
                                raise RuntimeError("KuCoin funding API: "+str(payload.get("msg",payload.get("code"))))
                            for x in payload.get("data",[]):
                                try:
                                    t=int(x.get("timepoint")); rate=float(x.get("fundingRate"))
                                    if cursor<=t<=chunk_end and math.isfinite(rate) and abs(rate)<=0.02:
                                        added_here.append({"t":t,"rate":rate})
                                except Exception: continue
                            cursor=chunk_end+1
                    else:
                        rates=ex.fetch_funding_rate_history(symbol,since=range_start,limit=1000)
                        for x in rates:
                            try:
                                t=int(x.get("timestamp") or x.get("info",{}).get("fundingTime"))
                                rate=float(x.get("fundingRate",x.get("info",{}).get("fundingRate")))
                                if range_start<=t<=range_end and math.isfinite(rate) and abs(rate)<=0.02:
                                    added_here.append({"t":t,"rate":rate})
                            except Exception: continue
                    added.extend(added_here)
                    print(venue,kind,"range",range_start,range_end,"rows",len(added_here))
                except Exception as exc:
                    error_list.append({"kind":kind,"start":range_start,"end":range_end,"error":repr(exc)[:240]})
        except Exception as exc:
            error_list.append({"kind":"connect","error":repr(exc)[:300]})
        for x in added: dedup[x["t"]]=x
        merged=sorted(dedup.values(),key=lambda x:x["t"])
        gaps=[(b["t"]-a["t"])/3600000 for a,b in zip(merged,merged[1:])
              if b["t"]-a["t"]>int(1.5*cfg["interval_ms"])]
        out=Path(cfg["out"]); out.parent.mkdir(parents=True,exist_ok=True)
        out.write_text(json.dumps(merged,indent=2),encoding="utf-8")
        last_after=merged[-1]["t"] if merged else None
        report[venue]={"exchange_id":cfg["exchange"],"symbol":symbol,
            "raw_rows":len(base),"new_rows":len(added),"normalized_rows":len(merged),
            "raw_end":last,"normalized_end":last_after,
            "age_hours_after":round((now-last_after)/3600000,2) if last_after else None,
            "gaps_over_1_5_intervals_after":len(gaps),
            "max_gap_hours_after":max(gaps) if gaps else 0,
            "errors":error_list,"raw_preserved":True}
        print(venue,report[venue])
        time.sleep(0.25)
    REPORT.write_text(json.dumps(report,indent=2),encoding="utf-8")
    print("REPORT",REPORT)

if __name__=="__main__": main()
