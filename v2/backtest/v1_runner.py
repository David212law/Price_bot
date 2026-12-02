"""v1_runner — اجرای مستقیم استراتژی‌های v1.

از v1_package (کپی‌شده از آرشیو) ایمپورت می‌کند تا روی GitHub Actions
هم بدون نیاز به آرشیو کار کند.

فرمت CANDLE_STRATEGIES:
    {name: (func, grid)}
    grid = {"param": [v1, v2, ...]}
"""
import sys
from pathlib import Path
import numpy as np
import pandas as pd

# اضافه کردن v1_package به sys.path (نسبی به این فایل)
V1_PKG = Path(__file__).parent / 'v1_package'
if str(V1_PKG) not in sys.path:
    sys.path.insert(0, str(V1_PKG))

START_MS = 1700000000000
DAY_MS = 86400000
SPREAD = 0.005


def to_candles(prices):
    return [
        {"t": START_MS + i * DAY_MS, "o": p,
         "h": p * (1 + SPREAD), "l": p * (1 - SPREAD),
         "c": p, "v": 1.0}
        for i, p in enumerate(prices)
    ]


def load_v1_strategies(max_n=20):
    try:
        from strategies.library.registry import CANDLE_STRATEGIES
        items = list(CANDLE_STRATEGIES.items())[:max_n]
        print(f"✅ Loaded {len(items)} v1 strategies")
        return items
    except Exception as e:
        print(f"⚠️ v1 registry failed: {e}")
        return []


def _grid_to_defaults(grid):
    if not isinstance(grid, dict):
        return {}
    params = {}
    for k, v in grid.items():
        if isinstance(v, list) and len(v) > 0:
            params[k] = v[0]
        else:
            params[k] = v
    return params


def _call_strategy(strat_entry, candles, fee_multiplier):
    if isinstance(strat_entry, tuple):
        fn, grid = strat_entry
        params = _grid_to_defaults(grid)
        try:
            return fn(candles, **params, fee_multiplier=fee_multiplier)
        except TypeError:
            return fn(candles, **params)
    else:
        try:
            return strat_entry(candles, fee_multiplier=fee_multiplier)
        except TypeError:
            return strat_entry(candles)


def run_v1_on_market(df, regime, market, fee_multiplier, max_n=20):
    strategies = load_v1_strategies(max_n)
    if not strategies:
        return []

    all_trades = []
    failed = []
    zero = []

    for sym in df.columns:
        prices = df[sym].values
        if len(prices) < 100:
            continue
        candles = to_candles(prices)

        for strat_name, strat_entry in strategies:
            try:
                trades = _call_strategy(strat_entry, candles, fee_multiplier) or []
            except Exception as e:
                if len(failed) < 3:
                    failed.append((strat_name, str(e)[:100]))
                continue

            if not trades:
                if len(zero) < 3 and strat_name not in zero:
                    zero.append(strat_name)
                continue

            for t in trades:
                ts = t.get("t")
                if ts is None:
                    continue
                idx = int((ts - START_MS) / DAY_MS)
                if 0 <= idx < len(regime):
                    all_trades.append({
                        'market': market,
                        'strategy': f'v1_{strat_name}',
                        'symbol': sym,
                        'regime': regime.iloc[idx],
                        'ret': float(t.get('ret', 0)),
                    })

    if failed:
        print(f"   ❌ failed (first 3): {failed}")
    if zero:
        print(f"   ⚠️ 0-trade (first 3): {zero}")

    return all_trades


def trades_to_stats(trades_df, min_trades=10):
    if len(trades_df) == 0:
        return pd.DataFrame()

    stats = trades_df.groupby(['market', 'regime', 'strategy']).agg(
        n_trades=('ret', 'count'),
        win_rate=('ret', lambda x: (x > 0).mean()),
        avg_ret=('ret', 'mean'),
        std_ret=('ret', 'std'),
    ).reset_index()

    stats['sharpe'] = np.where(
        stats['std_ret'] > 1e-10,
        stats['avg_ret'] / stats['std_ret'] * np.sqrt(50),
        0.0,
    )
    stats = stats[stats['n_trades'] >= min_trades].copy()
    stats['return_pct'] = (stats['avg_ret'] * stats['n_trades'] * 100).round(2)

    return stats[['market', 'regime', 'strategy', 'n_trades',
                   'win_rate', 'avg_ret', 'sharpe', 'return_pct']]
