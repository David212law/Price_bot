import json, math
from pathlib import Path
from collections import defaultdict

import numpy as np
import pandas as pd
import vectorbt as vbt

ROOT = Path("recovered_data")
OUT = Path("vectorbt-integration-report")
OUT.mkdir(exist_ok=True)

def load(path):
    raw = json.loads(path.read_text())
    rows = raw if isinstance(raw, list) else raw.get("candles", [])
    df = pd.DataFrame(rows)
    required = ["t", "o", "h", "l", "c", "v"]
    if not set(required).issubset(df.columns):
        raise ValueError("OHLCV schema missing")
    for k in required:
        df[k] = pd.to_numeric(df[k], errors="coerce")
    df = df.replace([np.inf, -np.inf], np.nan).dropna(subset=required)
    df = df[(df.o > 0) & (df.h >= df[["o","l","c"]].max(axis=1))
            & (df.l <= df[["o","h","c"]].min(axis=1)) & (df.v >= 0)]
    unit = "ms" if df.t.abs().median() > 1e12 else "s"
    df["dt"] = pd.to_datetime(df.t, unit=unit, utc=True)
    return df.drop_duplicates("dt").sort_values("dt").set_index("dt")

candidates = []
for p in ROOT.rglob("*.json"):
    n = p.name.lower()
    if "funding" in n or "4h" not in n:
        continue
    if ("btc" in n or "xbt" in n):
        candidates.append(p)

# Prefer BTC samples across venues, including Wallex if present.
selected = []
seen = set()
for p in sorted(candidates, key=lambda x: ("wallex" not in str(x).lower(), str(x))):
    group = "wallex" if "wallex" in str(p).lower() else p.parts[1]
    if group not in seen:
        selected.append(p)
        seen.add(group)

if not selected:
    raise RuntimeError("No BTC 4h OHLCV datasets found")

results = []
for path in selected:
    df = load(path)
    if len(df) < 100:
        print("SKIP", path, "insufficient rows:", len(df))
        continue

    close = df["c"].astype(float)
    fast = close.ewm(span=12, adjust=False).mean()
    slow = close.ewm(span=26, adjust=False).mean()

    entries = (fast > slow) & (fast.shift(1) <= slow.shift(1))
    exits = (fast < slow) & (fast.shift(1) >= slow.shift(1))

    # Conservative example assumptions; replace with venue-specific
    # fee/slippage models before strategy ranking or live use.
    pf = vbt.Portfolio.from_signals(
        close, entries, exits,
        init_cash=10000,
        fees=0.0006,
        slippage=0.0005,
        freq="4h"
    )

    row = {
        "dataset": str(path),
        "bars": int(len(close)),
        "total_return": float(pf.total_return()),
        "max_drawdown": float(pf.max_drawdown()),
        "trade_count": int(pf.trades.count()),
        "fees_assumption": 0.0006,
        "slippage_assumption": 0.0005,
    }
    if not all(math.isfinite(row[k]) for k in ("total_return","max_drawdown")):
        raise RuntimeError(f"Non-finite VectorBT result: {path}")
    results.append(row)
    print("PASS", path, "bars=",len(close),
          "trades=",row["trade_count"],
          "return=",round(row["total_return"],6))

if not results:
    raise RuntimeError("No datasets passed the minimum history check")

(OUT / "results.json").write_text(json.dumps(results, indent=2))
pd.DataFrame(results).to_csv(OUT / "results.csv", index=False)
print("\nVECTORBT INTEGRATION PASSED:", len(results), "datasets")
print("REPORT:", OUT)
print("NOTE: EMA crossover is an engine integration test, not validation of the 335 recovered strategies.")
