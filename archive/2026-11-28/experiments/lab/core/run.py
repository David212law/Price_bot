import os, glob, json, re
from lab.core.defs import Spec, METRICS, VERSION
R = os.path.expanduser("~/Price_bot/research_lab/logs/profiles/returns_matrices")
PH = re.compile(r"^(?P<f>.+?)_(?P<h>[0-9a-f]{8})_(?P<a>[A-Z0-9]+)\.json$")
SPECS = [
 Spec("A_fix365", ppy_mode="fixed", ppy_fixed=365, gap_mode="drop",      min_obs=60, n_trials=4076),
 Spec("B_duty",   ppy_mode="duty",                   gap_mode="drop",      min_obs=60, n_trials=4076),
 Spec("C_fill",   ppy_mode="fixed", ppy_fixed=365, gap_mode="zero_fill", min_obs=60, n_trials=4076),
 Spec("D_cost",   ppy_mode="duty",                   gap_mode="drop",      min_obs=60, fee_bps=10, slip_bps=10, n_trials=4076),
]
def load():
    for p in sorted(glob.glob(R + "/*/*.json")):
        m = PH.match(os.path.basename(p))
        if not m: continue
        try: s = json.load(open(p))
        except Exception: continue
        if isinstance(s, dict) and len(s) >= 60: yield m, s, os.path.basename(p)
def main():
    rows = []
    for m, s, base in load():
        for spec in SPECS:
            for name in ("sharpe", "sharpe_net", "pertrade_ir", "deflated_sharpe"):
                o = METRICS[name](s, spec)
                if o: rows.append(dict(fam=m["f"], asset=m["a"], spec=spec.name,
                                       metric=name, v=o["value"], n=o["n"], ppy=o["ppy"], f=base))
    out = os.path.expanduser("~/Price_bot/lab/out.json")
    json.dump(dict(version=VERSION, specs=[x.hash() for x in SPECS], rows=rows), open(out, "w"))
    print("rows:", len(rows), "->", out)
if __name__ == "__main__": main()
