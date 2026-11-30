import math, random, pytest
from datetime import date, timedelta
from lab.core.defs import Spec, METRICS
def ser(vals, start="2024-01-01"):
    d = date.fromisoformat(start); out = {}
    for v in vals: out[d.isoformat()] = v; d += timedelta(days=1)
    return out
def S(val): return METRICS["sharpe"](val, Spec("t"))
def test_zero_sd_refused():
    assert S(ser([0.01]*100)) is None
def test_scale_invariance():
    a = [0.01,-0.005,0.02,-0.01]*25
    sa, sb = S(ser(a)), S(ser([x*10 for x in a]))
    assert abs(sa["value"] - sb["value"]) < 1e-9
def test_sign_flip_symmetry():
    a = [0.01,-0.005,0.02,-0.01]*25
    assert abs(S(ser(a))["value"] + S(ser([-x for x in a]))["value"]) < 1e-9
def test_annualization_is_sqrt():
    a = [0.01,-0.005,0.02,-0.01]*25
    x = Spec("a", ppy_mode="none"); y = Spec("b", ppy_mode="fixed", ppy_fixed=365)
    r = ser(a)
    assert abs(METRICS["sharpe"](r,y)["value"] / METRICS["sharpe"](r,x)["value"] - math.sqrt(365)) < 1e-9
def test_costs_monotone():
    r = ser([0.01,-0.008]*50)
    v = [METRICS["sharpe_net"](r, Spec("c", ppy_mode="none", fee_bps=f, slip_bps=f))["value"] for f in (0,5,10,25)]
    assert v == sorted(v, reverse=True)
def test_iid_normal_cannot_reach_sharpe_27():
    random.seed(7)
    worst = 0.0
    for _ in range(200):
        r = ser([random.gauss(0.0002, 0.003) for _ in range(92)])
        worst = max(worst, abs(S(r)["value"]))
    assert worst < 15, f"iid noise produced |sharpe|={worst} — suspect pipeline"
def test_against_empyrical_oracle():
    ep = pytest.importorskip("empyrical_reloaded")
    random.seed(11); a = [random.gauss(0.0004, 0.006) for _ in range(300)]
    ours = METRICS["sharpe"](ser(a), Spec("o", ppy_mode="none"))["value"]
    theirs = float(ep.sharpe_ratio(a, annualization=1))
    assert abs(ours - theirs) < 0.02, (ours, theirs)
