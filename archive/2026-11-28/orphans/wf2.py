import json,glob,os,re,statistics as st
from collections import Counter
S={}
for f in glob.glob("archive/**/price_volume_*.json",recursive=True):
    m=re.match(r"price_volume_\d+_(.+)\.json",os.path.basename(f))
    if not m or m.group(1).endswith("M"): continue
    g=re.search(r"/([^/]+)/price_volume_",f)
    S.setdefault(g.group(1) if g else "?",{})[m.group(1)]=json.load(open(f))
for s in sorted(S): print("SRC",s,sorted(S[s]))
src=sorted(S,key=lambda x:-len(S[x].get("BTCUSDT",{})))[0]
print("PICK",src)
nb=len(S[src]["BTCUSDT"])
sym=[x for x in sorted(S[src]) if x.endswith("USDT") and len(S[src][x])>=0.95*nb]
D=sorted(set.intersection(*[set(S[src][x]) for x in sym]))
R={x:[float(S[src][x].get(d,0.0)) for d in D] for x in sym}
n=len(D)
print("SYMS",sym)
print("DAYS",D[0],D[-1],n)
for x in sym:
    k=sum(1 for v in R[x] if v!=0.0)
    print("cov",x,k,round(100.0*k/n,1))
btc="BTCUSDT" if "BTCUSDT" in sym else sym[0]
def lab(r): return "BULL_STRONG" if r>0.15 else "BULL" if r>0.05 else "FLAT" if r>-0.05 else "BEAR" if r>-0.15 else "CRASH"
c=Counter()
for i in range(30,n): c[lab(sum(R[btc][i-30:i]))]+=1
print("REG",dict(c))
print("bear_share",round(100.0*(c["BEAR"]+c["CRASH"])/max(1,sum(c.values())),1))
W,T=120,90
eq=eqs=eqb=1.0; folds=0; cash=0; tot=0
for s0 in range(W,n-T,T):
    hist={x:st.mean([R[x][i] for i in range(s0-W,s0)]) for x in sym}
    best=max(sym,key=lambda x:hist[x])
    prev=prevs=""
    for i in range(s0,s0+T):
        pick="CASH" if lab(sum(R[btc][i-30:i])) in ("BEAR","CRASH") else best
        x=0.0 if pick=="CASH" else R[pick][i]
        if pick!=prev: eq*=0.999
        prev=pick
        eq*=1+x
        cash+=(pick=="CASH"); tot+=1
        if best!=prevs: eqs*=0.999
        prevs=best
        eqs*=1+R[best][i]
        eqb*=1+sum(R[x][i] for x in sym)/len(sym)
    folds+=1
    print("fold",s0,s0+T,round(eq,3),round(eqs,3),round(eqb,3))
m=folds*T
print("oos_days",m,"cash_days",cash,"cash_pct",round(100.0*cash/max(1,tot),1))
for nm,x in (("regime",eq),("static",eqs),("buyhold",eqb)):
    print(nm,"total_pct",round((x-1)*100,1),"ann_pct",round((x**(365.0/m)-1)*100,2))
