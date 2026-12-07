#!/usr/bin/env python3
"""Fill missing hourly Hyperliquid BTC funding observations without changing raw data."""
import json, time, urllib.request
from pathlib import Path

RAW=Path("recovered_data/hyperliquid/BTC_funding.json")
OUT=Path("recovered_data_normalized/hyperliquid/BTC_funding.json")
REPORT=Path("funding-data-refresh-report.json")
INTERVAL_MS=60*60*1000
URL="https://api.hyperliquid.xyz/info"

def request_gap(start_ms,end_ms):
    body=json.dumps({"type":"fundingHistory","coin":"BTC",
                     "startTime":int(start_ms),"endTime":int(end_ms)}).encode()
    req=urllib.request.Request(URL,data=body,
        headers={"Content-Type":"application/json","User-Agent":"PriceBot-Research/1.0"})
    with urllib.request.urlopen(req,timeout=25) as r:
        payload=json.loads(r.read().decode())
    out=[]
    if not isinstance(payload,list):
        raise RuntimeError("unexpected Hyperliquid fundingHistory response")
    for x in payload:
        try:
            t=int(x.get("time",x.get("t")))
            rate=float(x.get("fundingRate",x.get("rate")))
            if start_ms<=t<=end_ms:
                out.append({"t":t,"rate":rate})
        except (TypeError,ValueError,OverflowError):
            continue
    return out

def main():
    if not RAW.exists():
        raise SystemExit("Hyperliquid BTC funding raw file missing")
    raw=json.loads(RAW.read_text())
    rows=[]
    for x in raw:
        try: rows.append({"t":int(x.get("t",x.get("timepoint"))),
                          "rate":float(x.get("rate",x.get("fundingRate")))})
        except Exception: continue
    dedup={x["t"]:x for x in rows}
    base=sorted(dedup.values(),key=lambda x:x["t"])
    gaps=[]
    for a,b in zip(base,base[1:]):
        if b["t"]-a["t"]>int(1.5*INTERVAL_MS):
            gaps.append((a["t"]+INTERVAL_MS,b["t"]-1))
    added=[]; failures=[]
    for start,end in gaps:
        if end<start: continue
        try:
            got=request_gap(start,end)
            added.extend(got)
            print("GAP",start,end,"recovered",len(got))
        except Exception as exc:
            failures.append({"start":start,"end":end,"error":str(exc)[:240]})
            print("GAP_FAILED",start,end,repr(exc))
        time.sleep(0.15)
    tail_start=base[-1]["t"]+INTERVAL_MS if base else int(time.time()*1000)-30*86400000
    tail_end=int(time.time()*1000)
    tail_added=[]; cursor=tail_start
    # Hyperliquid caps a single fundingHistory response; page forward until
    # the current time or a short page is returned.
    for page in range(20):
        if cursor>=tail_end: break
        try:
            page_rows=request_gap(cursor,tail_end)
            if not page_rows: break
            tail_added.extend(page_rows)
            latest=max(x["t"] for x in page_rows)
            print("TAIL_PAGE",page+1,"rows",len(page_rows),"latest",latest)
            if len(page_rows)<500 or latest<cursor: break
            cursor=latest+INTERVAL_MS
        except Exception as exc:
            failures.append({"start":cursor,"end":tail_end,"error":"tail: "+str(exc)[:220]})
            print("TAIL_FAILED",repr(exc)); break
    added.extend(tail_added)
    merged={x["t"]:x for x in base}
    for x in added: merged[x["t"]]=x
    final=sorted(merged.values(),key=lambda x:x["t"])
    OUT.parent.mkdir(parents=True,exist_ok=True)
    OUT.write_text(json.dumps(final,indent=2),encoding="utf-8")
    remaining=[]
    for a,b in zip(final,final[1:]):
        hours=(b["t"]-a["t"])/3600000
        if hours>1.5: remaining.append(hours)
    report={"raw_file":str(RAW),"normalized_file":str(OUT),
        "raw_rows":len(base),"recovered_rows":len(added),"tail_recovered_rows":len(tail_added),"normalized_rows":len(final),
        "age_hours_after":round((int(time.time()*1000)-final[-1]["t"])/3600000,2) if final else None,
        "gaps_before":len(gaps),"gaps_after":len(remaining),
        "max_gap_after_hours":max(remaining) if remaining else 0,
        "failures":failures,"raw_preserved":True}
    REPORT.write_text(json.dumps(report,indent=2),encoding="utf-8")
    print(json.dumps(report,indent=2))
if __name__=="__main__": main()
