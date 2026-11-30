import os,glob,json,re,math,collections,statistics as S
R=os.path.expanduser("~/Price_bot/research_lab/logs/profiles/returns_matrices")
F0={"aster":5.0,"kucoin":5.0,"hyperliquid":3.5,"wallex":20.0}
S0={"aster":3.0,"kucoin":3.0,"hyperliquid":2.0,"wallex":15.0}
PH=re.compile(r"^(?P<f>.+?)_(?P<h>[0-9a-f]{8})_(?P<a>[A-Z0-9]+)\.json$")

def calc(s,fee,slip):
    r=[float(s[k]) for k in sorted(s)]
    if len(r)<30: return None
    act=[v for v in r if v!=0.0]; na=len(act)
    if na<10: return None
    sd=S.pstdev(r)
    if not sd: return None
    flips=0; prev=0
    for v in r:
        sg=(v>0)-(v<0)
        if sg:
            if prev and sg!=prev: flips+=1
            prev=sg
    drag=flips*2*(fee+slip)/1e4
    sna=(S.mean(r)-drag/len(r))/sd*math.sqrt(365)
    sa=S.pstdev(act) if na>1 else 0.0
    t=(S.mean(act)/(sa/math.sqrt(na))) if sa else 0.0
    return sna,t

SER=collections.defaultdict(dict)
for ex in F0:
    for p in glob.glob(R+"/"+ex+"/*.json"):
        m=PH.match(os.path.basename(p))
        if not m: continue
        try: s=json.load(open(p))
        except Exception: continue
        if not isinstance(s,dict) or len(s)<30: continue
        k=(m["f"],m["h"],re.sub(r"(USDTM|USDT)$","",m["a"]))
        SER[k][ex]=s

def keeps(df,ds):
    out={}
    for k,per in SER.items():
        v={}
        for ex,s in per.items():
            c=calc(s,F0[ex]+df,S0[ex]+ds)
            if c: v[ex]=c
        if len(v)>1 and all(x[0]>0 for x in v.values()) and min(x[1] for x in v.values())>2:
            out[k]=v
    return out

B=keeps(0,0); C=keeps(10,5)
surv=[k for k in B if k in C]
assets=collections.Counter(k[2] for k in surv)
fam=collections.Counter(k[0] for k in surv)
print("base=%d stress=%d survive=%d (%.0f%%)" % (len(B),len(C),len(surv),100*len(surv)/max(len(B),1)))
print("assets:", dict(assets.most_common(6)))
print("families:", dict(fam.most_common(6)))
print("multi-ex in survivors:",
      collections.Counter(len(B[k]) for k in surv))
