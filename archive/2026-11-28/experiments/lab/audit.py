import os,glob,json,re,math,collections,statistics as S
R=os.path.expanduser("~/Price_bot/research_lab/logs/profiles/returns_matrices")
PH=re.compile(r"^(?P<f>.+?)_(?P<h>[0-9a-f]{8})_(?P<a>[A-Z0-9]+)\.json$")
rows=[]
for ex in ("aster","kucoin","hyperliquid","wallex"):
    for p in glob.glob(R+"/"+ex+"/*.json"):
        if not PH.match(os.path.basename(p)): continue
        try: s=json.load(open(p))
        except Exception: continue
        if not isinstance(s,dict): continue
        ks=sorted(s)
        try: r=[float(s[k]) for k in ks]
        except Exception: continue
        if len(r)<30: continue
        sd=S.pstdev(r)
        if not sd: continue
        pos=sum(1 for v in r if v>0); neg=sum(1 for v in r if v<0)
        rows.append(dict(p=p,ex=ex,n=len(r),ks=ks[:4]+ks[-2:],pos=pos,neg=neg,
            mean=S.mean(r),sd=sd,act=sum(1 for v in r if v!=0),
            uniq=len(set(round(v,10) for v in r)),
            sh=S.mean(r)/sd*math.sqrt(365)))
rows.sort(key=lambda z:-z["sh"])
print("total_series=%d  sharpe>5=%d  sharpe>10=%d" %
      (len(rows),sum(1 for z in rows if z["sh"]>5),sum(1 for z in rows if z["sh"]>10)))
print("median_sharpe=%.2f" % S.median([z["sh"] for z in rows]))
for z in rows[:6]:
    hit=100*z["pos"]/max(z["pos"]+z["neg"],1)
    print("sh=%6.2f n=%4d act=%4d hit=%4.1f%% ms=%.3f sd=%.4f uniq=%4d %s/%s" %
          (z["sh"],z["n"],z["act"],hit,z["mean"],z["sd"],z["uniq"],
           os.path.basename(os.path.dirname(z["p"])),os.path.basename(z["p"])[:40]))
top=rows[0]
s=json.load(open(top["p"])); ks=sorted(s)
print("\nTOP FILE:",top["p"])
print("keys head:",ks[:4]," tail:",ks[-2:])
print("vals head:",[s[k] for k in ks[:6]])
print("vals tail:",[s[k] for k in ks[-6:]])
print("mean*1e4=%.2f  sd*1e4=%.2f bps-ish" % (top["mean"]*1e4,top["sd"]*1e4))
