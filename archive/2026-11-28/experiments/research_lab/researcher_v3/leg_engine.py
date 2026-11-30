import json,os,time,urllib.request
from datetime import datetime,timezone
API="https://api.hyperliquid.xyz/info"
FEE=0.0005
CACHE=os.path.expanduser("~/Price_bot/.hl_cache")
os.makedirs(CACHE,exist_ok=True)
def post(p,tries=5,timeout=30):
    err=None
    for a in range(tries):
        try:
            r=urllib.request.Request(API,data=json.dumps(p).encode(),
                headers={"Content-Type":"application/json","Connection":"close"})
            with urllib.request.urlopen(r,timeout=timeout) as z:
                return json.loads(z.read())
        except Exception as e:
            err=e
            time.sleep(1.5*(a+1))
    raise RuntimeError("HL unreachable after %d tries: %s"%(tries,err))
def dk(t):
    return datetime.fromtimestamp(t,tz=timezone.utc).strftime("%Y-%m-%d")
def candles(coin="BTC",days=400):
    f=os.path.join(CACHE,"c_%s_%d.json"%(coin,days))
    if os.path.exists(f):
        return json.load(open(f))
    e=int(datetime.now().timestamp()*1000)
    d=post({"type":"candleSnapshot","req":{"coin":coin,"interval":"1d",
        "startTime":e-days*86400000,"endTime":e}})
    d=sorted(d,key=lambda x:int(x["t"]))
    out=[{"t":int(x["t"])//1000,"h":float(x["h"]),"l":float(x["l"]),
          "c":float(x["c"])} for x in d]
    json.dump(out,open(f,"w"))
    return out
def funding(coin="BTC",days=200):
    f=os.path.join(CACHE,"f_%s_%d.json"%(coin,days))
    if os.path.exists(f):
        return json.load(open(f))
    e=int(datetime.now().timestamp()*1000)
    cur=e-days*86400000
    out={}
    for _ in range(40):
        d=post({"type":"fundingHistory","coin":coin,"startTime":cur,"endTime":e})
        if not d:
            break
        for x in d:
            k=dk(int(x["time"])//1000)
            out[k]=out.get(k,0.0)+float(x["fundingRate"])
        n=int(d[-1]["time"])+1
        if n<=cur:
            break
        cur=n
        time.sleep(0.4)
    json.dump(out,open(f,"w"))
    return out
def ema(v,n):
    if len(v)<n:return None
    k=2/(n+1);x=sum(v[:n])/n
    for y in v[n:]:
        x=y*k+x*(1-k)
    return x
def atr(cd,i,n=14):
    if i<n:return None
    s=0.0
    for j in range(i-n+1,i+1):
        s+=max(cd[j]["h"]-cd[j]["l"],abs(cd[j]["h"]-cd[j-1]["c"]),abs(cd[j]["l"]-cd[j-1]["c"]))
    return s/n
def pos_keltner(cd,i,n=20,m=2.0):
    if i<n:return 0.0
    c=[x["c"] for x in cd[:i+1]]
    e=ema(c,n);a=atr(cd,i,n)
    if e is None or a is None or a<=0:return 0.0
    if c[-1]>e+m*a:return 1.0
    if c[-1]<e-m*a:return -1.0
    return 0.0
def pos_mom(cd,i,look=30):
    if i<look:return 0.0
    return 1.0 if cd[i]["c"]>cd[i-look]["c"] else 0.0
def pos_flat(cd,i):return 0.0
def leg(cd,fn):
    r=[0.0]*len(cd);p=0.0
    for i in range(len(cd)-1):
        w=fn(cd,i)
        r[i+1]=w*(cd[i+1]["c"]/cd[i]["c"]-1)-FEE*abs(w-p)
        p=w
    return r
def leg_fund(cd,fd,reb=0.0001):
    return [fd.get(dk(x["t"]),0.0)-reb for x in cd]
def regime(cd,i,look=20):
    if i<look+1:return "UNK"
    ret=cd[i]["c"]/cd[i-look]["c"]-1
    e=ema([x["c"] for x in cd[:i+1]],20)
    rng=(cd[i]["h"]-cd[i]["l"])/cd[i]["c"]
    if abs(ret)<0.05 and rng<0.03:return "RANGE"
    if ret>0.05 and e and cd[i]["c"]>e:return "BULL"
    if ret<-0.05:return "BEAR"
    return "CHOP"
def stats(r):
    n=len(r);eq=1.0;pk=1.0;mdd=0.0
    for x in r:
        eq*=(1+x);pk=max(pk,eq);mdd=max(mdd,1-eq/pk)
    mu=sum(r)/n
    sd=(sum((x-mu)**2 for x in r)/n)**0.5
    sh=mu/sd*(365**0.5) if sd>0 else 0.0
    return {"total":eq-1,"sharpe":sh,"mdd":mdd,
            "hit":sum(1 for x in r if x>0)/n,"days":n}
import statistics as st
def comb(ls,ws):
    n=min(len(r) for r in ls);rs=[r[-n:] for r in ls]
    return [sum(w*r[i] for w,r in zip(ws,rs)) for i in range(n)]
def rcontrib(ls,ws):
    p=comb(ls,ws);n=len(p);m=st.mean(p)
    v=sum((x-m)**2 for x in p)/n;out=[]
    for w,r in zip(ws,[r[-n:] for r in ls]):
        mi=st.mean(r)
        cv=sum((r[i]-mi)*(p[i]-m) for i in range(n))/n
        out.append(w*cv/v if v>0 else 0.0)
    return out
def enb(rc):
    s=sum(x*x for x in rc)
    return 1/s if s>0 else 0.0
def loo(ls,ws):
    b=stats(comb(ls,ws));out=[]
    for i in range(len(ls)):
        s=stats(comb(ls[:i]+ls[i+1:],ws[:i]+ws[i+1:]))
        out.append((i,round(s["sharpe"]-b["sharpe"],2),round(s["mdd"]-b["mdd"],4)))
    return out
def corr(a,b):
    n=min(len(a),len(b));a=a[-n:];b=b[-n:]
    ma=st.mean(a);mb=st.mean(b)
    va=sum((x-ma)**2 for x in a);vb=sum((x-mb)**2 for x in b)
    if va<=0 or vb<=0:return 0.0
    return sum((a[i]-ma)*(b[i]-mb) for i in range(n))/(va*vb)**0.5
def combine(ls,ws):
    n=min(len(r) for r in ls)
    return [sum(w*r[i] for w,r in zip(ws,[x[-n:] for x in ls])) for i in range(n)]
def conc(r,k=5):
    t=sum(r)
    return (sum(sorted(r,reverse=True)[:k])/t) if t else 0.0
def pos_kg(cd,i,ok=("BULL","BEAR","CHOP")):
    if regime(cd,i) not in ok:return 0.0
    return pos_keltner(cd,i)
def pos_kg2(cd,i,ok=("BEAR","CHOP")):
    if regime(cd,i) not in ok:return 0.0
    return pos_keltner(cd,i)
def _eig(A):
    n=len(A);A=[r[:] for r in A]
    for _ in range(80):
        off=sum(A[i][j]**2 for i in range(n) for j in range(i+1,n))
        if off<1e-14:break
        for p in range(n-1):
            for q in range(p+1,n):
                if abs(A[p][q])<1e-15:continue
                th=(A[q][q]-A[p][p])/(2*A[p][q])
                t=(1 if th>=0 else -1)/(abs(th)+(th*th+1)**0.5)
                c=1/(1+t*t)**0.5;s=t*c
                for k in range(n):
                    kp,kq=A[k][p],A[k][q]
                    A[k][p]=c*kp-s*kq;A[k][q]=s*kp+c*kq
                for k in range(n):
                    pk,qk=A[p][k],A[q][k]
                    A[p][k]=c*pk-s*qk;A[q][k]=s*pk+c*qk
    return [A[i][i] for i in range(n)]
def enb_true(ls):
    n=len(ls);m=min(len(r) for r in ls);xs=[r[-m:] for r in ls]
    C=[[1.0 if i==j else corr(xs[i],xs[j]) for j in range(n)] for i in range(n)]
    lam=[max(x,0.0) for x in _eig(C)]
    s1=sum(lam);s2=sum(x*x for x in lam)
    return n if s2<=0 else s1*s1/s2
def loo_fix(ls,ws):
    b=stats(comb(ls,ws));out=[]
    for i in range(len(ls)):
        L=ls[:i]+ls[i+1:];W=ws[:i]+ws[i+1:];t=sum(W) or 1.0
        W=[x/t for x in W];s=stats(comb(L,W))
        out.append((i,round(s["sharpe"]-b["sharpe"],2),
                    round(s["mdd"]-b["mdd"],4),round(s["total"]-b["total"],3)))
    return out
def vol(r):
    m=st.mean(r);return (sum((x-m)**2 for x in r)/len(r))**0.5
def scale(r,k):return [x*k for x in r]
def norm(r,tv=0.01):
    v=vol(r);return scale(r,tv/v) if v>0 else list(r)
def pos_mom_r(cd,i):return -pos_mom(cd,i)
