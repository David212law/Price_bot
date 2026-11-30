import json,glob,os,re,statistics as st
S={}
for f in glob.glob("archive/**/price_volume_*.json",recursive=True):
    m=re.match(r"price_volume_\d+_(.+)\.json",os.path.basename(f))
    if m and not m.group(1).endswith("M") and m.group(1) not in S: S[m.group(1)]=json.load(open(f))
sym=[s for s in ("BTCUSDT","ETHUSDT","BNBUSDT") if s in S]
print("symbols",sym)
D=sorted(set.intersection(*[set(S[s]) for s in sym]))
C={s:[S[s].get(d,0.0) for d in D] for s in sym}
n=len(D)
print("dates",D[0],D[-1],n)
print("mean",round(st.mean(C[sym[0]]),5),"sample",C[sym[0]][:4])
def lab(r): return "BULL_STRONG" if r>15 else "BULL" if r>5 else "FLAT" if r>-5 else "BEAR" if r>-15 else "CRASH"
W=120
T=90
btc="BTCUSDT" if "BTCUSDT" in sym else sym[0]
eq=1.0
eqs=1.0
eqb=1.0
folds=0
for s0 in range(W,n-T,T):
    hist={s:st.mean([C[s][i] for i in range(s0-W,s0)]) for s in sym}
    best=max(sym,key=lambda s:hist[s])
    prev=""
    prevs=""
    for i in range(s0,s0+T):
        reg=lab(100*sum(C[btc][i-30:i]))
        pick="CASH" if reg in ("BEAR","CRASH") else best
        x=0.0 if pick=="CASH" else C[pick][i]
        if pick!=prev: eq*=0.999
        prev=pick
        eq*=1+x
        if best!=prevs: eqs*=0.999
        prevs=best
        eqs*=1+C[best][i]
        eqb*=1+sum(C[s][i] for s in sym)/len(sym)
    folds+=1
    print("fold",s0,s0+T,round(eq,3),round(eqs,3),round(eqb,3))
m=folds*T
print("oos_days",m)
print("regime  %",round((eq**(365/m)-1)*100,2))
print("static  %",round((eqs**(365/m)-1)*100,2))
print("buyhold %",round((eqb**(365/m)-1)*100,2))
