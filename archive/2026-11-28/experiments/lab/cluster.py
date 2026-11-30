import os,glob,json,re,math,collections,statistics as S
R=os.path.expanduser("~/Price_bot/research_lab/logs/profiles/returns_matrices")
F0={"aster":5.0,"kucoin":5.0,"hyperliquid":3.5,"wallex":20.0}
S0={"aster":3.0,"kucoin":3.0,"hyperliquid":2.0,"wallex":15.0}
PH=re.compile(r"^(?P<f>.+?)_(?P<h>[0-9a-f]{8})_(?P<a>[A-Z0-9]+)\.json$")

def metrics(r,fee,slip):
    if len(r)<30: return None
    act=[v for v in r if v!=0.0]
    if len(act)<10: return None
    sd=S.pstdev(r)
    if not sd: return None
    fl=0; pr=0
    for v in r:
        sg=(v>0)-(v<0)
        if sg:
            if pr and sg!=pr: fl+=1
            pr=sg
    drag=fl*2*(fee+slip)/1e4
    sh=(S.mean(r)-drag/len(r))/sd*math.sqrt(365)
    sa=S.pstdev(act)
    t=S.mean(act)/(sa/math.sqrt(len(act))) if sa else 0.0
    return sh,t

SER=collections.defaultdict(dict)
for ex in F0:
    for p in glob.glob(R+"/"+ex+"/*.json"):
        m=PH.match(os.path.basename(p))
        if not m: continue
        try: s=json.load(open(p))
        except Exception: continue
        if not isinstance(s,dict) or len(s)<30: continue
        SER[(m["f"],m["h"],re.sub(r"(USDTM|USDT)$","",m["a"]))][ex]=s

cand=[]
for k,per in SER.items():
    v={}
    for ex,s in per.items():
        r=[float(s[x]) for x in sorted(s)]
        c=metrics(r,F0[ex],S0[ex])
        if c: v[ex]=(c,r,sorted(s))
    if len(v)>1 and all(x[0][0]>0 for x in v.values()) and min(x[0][1] for x in v.values())>2:
        sh=S.mean([x[0][0] for x in v.values()])
        cand.append((k,sh,v))

def corr(a,b):
    ka=set(a[2]); kb=set(b[2]); com=sorted(ka&kb)
    if len(com)<20: return None
    ia={d:i for i,d in enumerate(a[2])}; ib={d:i for i,d in enumerate(b[2])}
    x=[a[1][ia[d]] for d in com]; y=[b[1][ib[d]] for d in com]
    mx,my=S.mean(x),S.mean(y)
    sx=math.sqrt(sum((v-mx)**2 for v in x)); sy=math.sqrt(sum((v-my)**2 for v in y))
    if not sx or not sy: return None
    return sum((x[i]-mx)*(y[i]-my) for i in range(len(x)))/(sx*sy)

cand.sort(key=lambda z:-z[1])
TH=0.6
clusters=[]; assigned=set()
for k,sh,v in cand:
    if k in assigned: continue
    rep=max(v.items(),key=lambda z:z[1][0])
    mem=[k]; assigned.add(k)
    for k2,sh2,v2 in cand:
        if k2 in assigned: continue
        if rep[0] not in v2: continue
        c=corr((rep[0],rep[1][1],rep[1][2]),(rep[0],v2[rep[0]][1],v2[rep[0]][2]))
        if c is not None and c>TH:
            mem.append(k2); assigned.add(k2)
    clusters.append((sh,mem))

print("survivors=%d  independent_bets=%d  (thr=%.1f)" % (len(cand),len(clusters),TH))
sz=collections.Counter(len(m) for _,m in clusters)
print("cluster sizes:",dict(sorted(sz.items())))
for sh,mem in clusters[:8]:
    fams=collections.Counter(x[0].split("_")[0] for x in mem)
    print("  n=%2d sharpe=%5.2f lead=%s %s" % (len(mem),sh,mem[0][2],dict(fams.most_common(2))))
