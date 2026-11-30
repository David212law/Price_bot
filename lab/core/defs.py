"""Definitions as data. One place. Every number must come from here."""
import math, json, hashlib, statistics as S
from dataclasses import dataclass, asdict
from datetime import date

VERSION = "2.0.0"

@dataclass(frozen=True)
class Spec:
    name: str
    ppy_mode: str = "duty"      # duty | fixed | none
    ppy_fixed: float = 365.0
    gap_mode: str = "drop"      # drop | zero_fill
    min_obs: int = 60
    fee_bps: float = 0.0
    slip_bps: float = 0.0
    n_trials: int = 1
    def __post_init__(self):
        assert self.ppy_mode in ("duty","fixed","none"), self.ppy_mode
        assert self.gap_mode in ("drop","zero_fill"), self.gap_mode
        assert self.min_obs >= 2 and self.n_trials >= 1
    def hash(self):
        return hashlib.sha256(json.dumps(asdict(self),sort_keys=True).encode()).hexdigest()[:16]

# ---------- helpers ----------
def _days(keys):
    a=date.fromisoformat(keys[0][:10]); b=date.fromisoformat(keys[-1][:10])
    return max((b-a).days+1,1)

def _prep(series, spec):
    """series: dict date->ret. Returns (list, ppy) or None."""
    ks=sorted(series)
    if len(ks) < spec.min_obs: return None
    r=[float(series[k]) for k in ks]
    if spec.gap_mode=="zero_fill":
        span=_days(ks); out=[]
        have=set(ks); d=date.fromisoformat(ks[0][:10]); end=date.fromisoformat(ks[-1][:10])
        while d<=end:
            out.append(float(series.get(d.isoformat(),0.0))); d=date.fromordinal(d.toordinal()+1)
        r=out; n_cal=span
    else:
        n_cal=_days(ks)
    if spec.ppy_mode=="duty":  ppy=len(r)/(n_cal/365.25)      # چگالی واقعی مشاهده
    elif spec.ppy_mode=="fixed": ppy=spec.ppy_fixed
    else: ppy=1.0
    return r, ppy

def _sd(x):
    return S.pstdev(x) if len(x)>1 else 0.0

def _cost_per_obs(r,spec):
    flips=0; prev=0
    for v in r:
        s=(v>0)-(v<0)
        if s:
            if prev and s!=prev: flips+=1
            prev=s
    return flips*2*(spec.fee_bps+spec.slip_bps)/1e4/len(r), flips

# ---------- registry ----------
METRICS={}
def metric(fn):
    METRICS[fn.__name__]=fn; return fn

@metric
def sharpe(series,spec):
    p=_prep(series,spec)
    if not p: return None
    r,ppy=p; sd=_sd(r)
    if sd<=0: return None
    return dict(value=S.mean(r)/sd*math.sqrt(ppy), n=len(r), ppy=ppy)

@metric
def sharpe_net(series,spec):
    p=_prep(series,spec)
    if not p: return None
    r,ppy=p; sd=_sd(r)
    if sd<=0: return None
    c,flips=_cost_per_obs(r,spec)
    return dict(value=(S.mean(r)-c)/sd*math.sqrt(ppy), n=len(r), ppy=ppy, cost=c*ppy, flips=flips)

@metric
def pertrade_ir(series,spec):
    """بدون سالانه‌سازی: هر مشاهده یک شرط‌بندی."""
    p=_prep(series,spec)
    if not p: return None
    r,_=p; sd=_sd(r)
    if sd<=0: return None
    return dict(value=S.mean(r)/sd, n=len(r), ppy=1.0)

@metric
def sortino(series,spec):
    p=_prep(series,spec)
    if not p: return None
    r,ppy=p
    d=[min(v,0.0) for v in r]; ds=math.sqrt(sum(v*v for v in d)/len(r))
    if ds<=0: return None
    return dict(value=S.mean(r)/ds*math.sqrt(ppy), n=len(r), ppy=ppy)

@metric
def hit_rate(series,spec):
    p=_prep(series,spec)
    if not p: return None
    r,_=p; act=[v for v in r if v!=0.0]
    if not act: return None
    return dict(value=sum(1 for v in act if v>0)/len(act), n=len(r), ppy=1.0)

@metric
def deflated_sharpe(series,spec):
    """Bailey & Lopez de Prado: شارپ پس از جریمه‌ی چندگانگی آزمون."""
    p=_prep(series,spec)
    if not p: return None
    r,_=p; sd=_sd(r)
    n=len(r)
    if sd<=0 or n<10: return None
    sr=S.mean(r)/sd
    m=S.mean(r)
    skew=sum(((v-m)/sd)**3 for v in r)/n
    kurt=sum(((v-m)/sd)**4 for v in r)/n
    from scipy.stats import norm
    N=spec.n_trials
    e=0.5772156649
    sr0=(1/math.sqrt(n))*((1-e)*norm.ppf(1-1/N)+e*norm.ppf(1-1/(N*math.e)))
    den=math.sqrt(max(1e-12, 1-skew*sr+((kurt-1)/4)*sr*sr))
    return dict(value=float(norm.cdf((sr-sr0)*math.sqrt(n-1)/den)), n=n, ppy=1.0,
                sr=sr, sr0=sr0, skew=skew, kurt=kurt)
