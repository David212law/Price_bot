import os,glob,json,re,math,collections,statistics as S
R=os.path.expanduser("~/Price_bot/research_lab/logs/profiles/returns_matrices")
FEE={"aster":5.0,"kucoin":5.0,"hyperliquid":3.5,"wallex":20.0}
SLIP={"aster":3.0,"kucoin":3.0,"hyperliquid":2.0,"wallex":15.0}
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

G=collections.defaultdict(dict); A=collections.Counter(); bad=0
for ex in FEE:
    for p in glob.glob(R+"/"+ex+"/*.json"):
        m=PH.match(os.path.basename(p))
        if not m: continue
        try: s=json.load(open(p))
        except Exception: bad+=1; continue
        if not isinstance(s,dict): continue
        c=calc(s,FEE[ex],SLIP[ex])
        if c: G[(m["f"],m["h"],re.sub(r"(USDTM|USDT)$","",m["a"]))][ex]=c
for k,v in G.items():
    if len(v)>1 and all(x[0]>0 for x in v.values()) and min(x[1] for x in v.values())>2:
        A[k[0]]+=1
print("KEEP by family:", dict(A.most_common(5)) or "NONE")
print("groups=%d multi=%d keep_total=%d" % (len(G),sum(1 for v in G.values() if len(v)>1),sum(A.values())))
