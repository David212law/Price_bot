"""v1_runner — اجرای مستقیم استراتژی‌های v1 (بدون آداپتر).
از همان فرمت خود v1 استفاده می‌کند: یک تابع، یک لیست ترید.
"""
import sys
from pathlib import Path
import numpy as np
import pandas as pd

# اضافه کردن archive v1 به sys.path
V1_ROOT = Path.home() / 'Price_bot_archive' / 'v1_2026-12-01'
if str(V1_ROOT) not in sys.path:
    sys.path.insert(0, str(V1_ROOT))

START_MS = 1700000000000
DAY_MS = 86400000
SPREAD = 0.005


def to_candles(prices):
    """تبدیل قیمت‌ها به candle format (همان v1)."""
    return [
        {"t": START_MS + i * DAY_MS, "o": p,
         "h": p * (1 + SPREAD), "l": p * (1 - SPREAD),
         "c": p, "v": 1.0}
        for i, p in enumerate(prices)
    ]


def load_v1_strategies(max_n=20):
    """بارگذاری استراتژی‌های v1 از registry."""
    try:
        from strategies.library.registry import CANDLE_STRATEGIES
        items = list(CANDLE_STRATEGIES.items())[:max_n]
        print(f"✅ Loaded {len(items)} v1 strategies (from {len(CANDLE_STRATEGIES)} total)")
        return dict(items)
    except Exception as e:
        print(f"⚠️ v1 registry failed: {e}")
        return {}


def run_v1_on_market(df, regime, market, fee_multiplier, max_n=20):
    """
    اجرای همه v1 استراتژی‌ها روی یک بازار.

    Args:
        df: DataFrame (rows=days, cols=symbols)
        regime: Series (index=dates, values=BULL/BEAR/RANGE)
        market: str (TMN/USDT/GLOBAL)
        fee_multiplier: v1 fee=0.0006*fee_multiplier per side
                       TMN: 10.0 → 0.006
                       USDT: 4.33 → 0.0026
                       GLOBAL: 1.67 → 0.001
        max_n: حداکثر تعداد استراتژی

    Returns:
        list of trade dicts: {strategy, symbol, regime, ret}
    """
    strategies = load_v1_strategies(max_n)
    if not strategies:
        return []

    all_trades = []

    for sym in df.columns:
        prices = df[sym].values
        if len(prices) < 100:
            continue
        candles = to_candles(prices)

        for strat_name, strat_fn in strategies.items():
            try:
                trades = strat_fn(candles, fee_multiplier=fee_multiplier) or []
            except Exception:
                continue

            for t in trades:
                ts = t.get("t")
                if ts is None:
                    continue
                idx = int((ts - START_MS) / DAY_MS)
                if 0 <= idx < len(regime):
                    r = regime.iloc[idx]
                    all_trades.append({
                        'market': market,
                        'strategy': f'v1_{strat_name}',
                        'symbol': sym,
                        'regime': r,
                        'ret': float(t.get('ret', 0)),
                    })

    return all_trades


def trades_to_stats(trades_df, min_trades=10):
    """
    تبدیل trades → DataFrame آمار per (market, regime, strategy).
    از pandas.groupby (بدون محاسبه دستی).
    """
    if len(trades_df) == 0:
        return pd.DataFrame()

    stats = trades_df.groupby(['market', 'regime', 'strategy']).agg(
        n_trades=('ret', 'count'),
        win_rate=('ret', lambda x: (x > 0).mean()),
        avg_ret=('ret', 'mean'),
        std_ret=('ret', 'std'),
    ).reset_index()

    # Sharpe-like metric (per-trade, annualized approximation)
    stats['sharpe'] = np.where(
        stats['std_ret'] > 1e-10,
        stats['avg_ret'] / stats['std_ret'] * np.sqrt(50),  # ~50 trades/year
        0.0
    )

    # فقط استراتژی‌هایی که حداقل min_trades ترید دارند
    stats = stats[stats['n_trades'] >= min_trades].copy()
    stats['return_pct'] = (stats['avg_ret'] * stats['n_trades'] * 100).round(2)

    return stats[['market', 'regime', 'strategy', 'n_trades',
                   'win_rate', 'avg_ret', 'sharpe', 'return_pct']]
