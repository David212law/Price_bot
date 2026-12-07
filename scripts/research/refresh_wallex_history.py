#!/usr/bin/env python3
"""Refresh Wallex BTCUSDT hourly candles into a separate normalized research dataset.

Raw data/wallex_*.json files are never modified. The 4h series is resampled
only from complete sets of four consecutive hourly candles.
"""
import json, time, urllib.parse, urllib.request
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

OUT=Path("recovered_data_normalized/wallex")
BASE="https://api.wallex.ir/v1/udf/history"
SYMBOL="BTCUSDT"
RESOLUTION="60"
CHUNK_SECONDS=20*24*3600
START_DEFAULT=int(datetime(2024,9,18,tzinfo=timezone.utc).timestamp())

def fetch_chunk(start,end):
    query=urllib.parse.urlencode({"symbol":SYMBOL,"resolution":RESOLUTION,"from":start,"to":end})
    req=urllib.request.Request(BASE+"?"+query,headers={"User-Agent":"PriceBot-Research/1.0"})
    last=None
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req,timeout=35) as r:
                d=json.loads(r.read().decode())
            if d.get("s")=="no_data": return []
            if d.get("s")!="ok": raise RuntimeError("UDF status "+str(d.get("s")))
            keys=("t","o","h","l","c","v")
            if any(k not in d for k in keys): raise RuntimeError("UDF OHLCV fields missing")
            n=min(len(d[k]) for k in keys)
            rows=[]
            for i in range(n):
                try:
                    ts=int(d["t"][i])*1000
                    o,h,l,c,v=[float(d[k][i]) for k in ("o","h","l","c","v")]
                    if min(o,h,l,c)<=0 or v<0 or h<max(o,l,c) or l>min(o,h,c): continue
                    rows.append({"t":ts,"o":o,"h":h,"l":l,"c":c,"v":v})
                except (TypeError,ValueError,OverflowError):
                    continue
            return rows
        except Exception as exc:
            last=exc
            if attempt<2: time.sleep(2*(attempt+1))
    raise RuntimeError(str(last))

def resample_4h(rows):
    buckets=defaultdict(list)
    for x in rows:
        bucket=(x["t"]//14400000)*14400000
        buckets[bucket].append(x)
    out=[]; incomplete=0
    for bucket,items in sorted(buckets.items()):
        items=sorted(items,key=lambda x:x["t"])
        expected=[bucket+i*3600000 for i in range(4)]
        if [x["t"] for x in items]!=expected:
            incomplete+=1; continue
        out.append({"t":bucket,"o":items[0]["o"],"h":max(x["h"] for x in items),
                    "l":min(x["l"] for x in items),"c":items[-1]["c"],
                    "v":sum(x["v"] for x in items)})
    return out,incomplete

def main():
    import os
    hourly_path=OUT/"BTCUSDT_1h.json"
    existing=[]
    if hourly_path.exists():
        try:
            existing=json.loads(hourly_path.read_text())
        except Exception:
            existing=[]
    full_refresh=os.getenv("WALLEX_FULL_REFRESH","0")=="1"
    if full_refresh or not existing:
        start=int(os.getenv("WALLEX_START_TS",START_DEFAULT))
    else:
        latest=max(int(x["t"]) for x in existing if isinstance(x,dict) and x.get("t"))
        # Re-fetch the last six hours to catch late corrections and append only
        # newly closed hourly bars; retain the complete normalized history.
        start=max(START_DEFAULT,int((latest-6*3600000)/1000))
    end=int(os.getenv("WALLEX_END_TS",time.time()))
    if end<=start: raise SystemExit("invalid Wallex time range")
    chunks=[]; errors=[]; cursor=start
    while cursor<end:
        nxt=min(cursor+CHUNK_SECONDS,end)
        try:
            got=fetch_chunk(cursor,nxt)
            chunks.extend(got)
            print("WALLEX_CHUNK",cursor,nxt,"rows",len(got),flush=True)
        except Exception as exc:
            errors.append({"from":cursor,"to":nxt,"error":str(exc)[:240]})
            print("WALLEX_CHUNK_FAILED",cursor,nxt,repr(exc),flush=True)
        cursor=nxt
        time.sleep(0.2)
    raw_count=len(chunks)
    merged={int(x["t"]):x for x in existing if isinstance(x,dict) and x.get("t")}
    before=len(merged)
    for x in chunks: merged[int(x["t"])]=x
    hourly=sorted(merged.values(),key=lambda x:x["t"])
    hourly_gaps=[(b["t"]-a["t"])/3600000 for a,b in zip(hourly,hourly[1:]) if b["t"]-a["t"]>5400000]
    four,incomplete=resample_4h(hourly)
    four_gaps=[(b["t"]-a["t"])/14400000 for a,b in zip(four,four[1:]) if b["t"]-a["t"]>21600000]
    OUT.mkdir(parents=True,exist_ok=True)
    hourly_path.write_text(json.dumps(hourly,indent=2),encoding="utf-8")
    (OUT/"BTCUSDT_4h.json").write_text(json.dumps(four,indent=2),encoding="utf-8")
    report={"symbol":SYMBOL,"resolution":"1h","source":"Wallex public UDF history",
        "refresh_mode":"full" if full_refresh or not existing else "incremental_tail",
        "requested_start":start,"requested_end":end,
        "rows_received":raw_count,"new_rows":max(0,len(merged)-before),
        "hourly_rows":len(hourly),"duplicates_in_response":raw_count-len({x["t"] for x in chunks}),
        "hourly_start":hourly[0]["t"] if hourly else None,"hourly_end":hourly[-1]["t"] if hourly else None,
        "hourly_gaps_over_90m":len(hourly_gaps),"max_hourly_gap_hours":max(hourly_gaps) if hourly_gaps else 0,
        "four_hour_rows":len(four),"incomplete_4h_buckets":incomplete,
        "four_hour_gaps_over_6h":len(four_gaps),"max_4h_gap_units":max(four_gaps) if four_gaps else 0,
        "failed_chunks":errors,"raw_files_modified":False}
    Path("wallex-history-refresh-report.json").write_text(json.dumps(report,indent=2),encoding="utf-8")
    print(json.dumps(report,indent=2))
    if not hourly: raise SystemExit("Wallex refresh returned no valid candles")

if __name__=="__main__": main()
