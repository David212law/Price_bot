import json
from pathlib import Path

import numpy as np
import pandas as pd
import vectorbt as vbt

ROOT = Path(".")
EXPORTS = ROOT / "research" / "exports"
OUT = ROOT / "reports" / "vectorbt_strategy_integration"
OUT.mkdir(parents=True, exist_ok=True)

files = sorted(EXPORTS.glob("*/trades_normalized.csv"))
if not files:
    raise SystemExit("ERROR: No normalized strategy exports found")

frames = []
for file in files:
    try:
        df = pd.read_csv(file)
        if "return_value" not in df.columns:
            continue
        df["source_export"] = file.parent.name
        frames.append(df)
    except Exception as exc:
        print("READ_ERROR", file, str(exc))

if not frames:
    raise SystemExit("ERROR: No usable return_value exports")

data = pd.concat(frames, ignore_index=True)
data["return_value"] = pd.to_numeric(data["return_value"], errors="coerce")
data = data.replace([np.inf, -np.inf], np.nan)
data = data.dropna(subset=["return_value"])
data = data[data["return_value"] > -1]

keys = [
    c for c in [
        "source_export", "exchange", "market",
        "symbol", "strategy", "params"
    ] if c in data.columns
]

results = []
errors = 0

for identity, group in data.groupby(keys, dropna=False):
    try:
        group = group.copy()

        if "record_time" in group.columns:
            group["_sort"] = pd.to_datetime(
                group["record_time"], utc=True, errors="coerce"
            )
            group = group.sort_values("_sort", kind="stable")
        elif "record_index" in group.columns:
            group = group.sort_values("record_index", kind="stable")

        # Each returned ret is treated as a sequential realized return.
        # This is an equity-curve analysis, not order-level execution.
        returns = group["return_value"].to_numpy(dtype=float)
        nav = np.cumprod(1.0 + returns)

        if len(nav) == 0 or not np.isfinite(nav).all():
            continue

        portfolio = vbt.Portfolio.from_holding(
            pd.Series(nav), init_cash=1.0
        )

        row = dict(zip(keys, identity if isinstance(identity, tuple) else (identity,)))
        row.update({
            "records": len(returns),
            "total_return": float(portfolio.total_return()),
            "max_drawdown": float(portfolio.max_drawdown()),
            "final_equity": float(nav[-1]),
            "analysis": "return_only_equity_curve"
        })
        results.append(row)

    except Exception as exc:
        errors += 1

result = pd.DataFrame(results)
result.to_csv(OUT / "vectorbt_strategy_metrics.csv", index=False)

report = {
    "input_files": len(files),
    "input_records": len(data),
    "strategy_groups": len(result),
    "errors": errors,
    "output": str(OUT / "vectorbt_strategy_metrics.csv"),
    "limitation": (
        "Return-only analysis; not a fill-level backtest. "
        "No new fees, slippage or execution assumptions were added."
    )
}
(OUT / "report.json").write_text(
    json.dumps(report, indent=2), encoding="utf-8"
)
print(json.dumps(report, indent=2))
