"""بانک استراتژی — vectorbt core + adapter برای v1 (اگر موجود بود)."""
import sys
from pathlib import Path
import numpy as np
import pandas as pd
import vectorbt as vbt


# ─── Core strategies (vectorbt indicators) ───
def sma_cross(df, n1, n2):
    fast, slow = vbt.MA.run(df, n1).ma, vbt.MA.run(df, n2).ma
    return fast.vbt.crossed_above(slow), fast.vbt.crossed_below(slow)

def macd_cross(df, f, s, sig):
    m = vbt.MACD.run(df, f, s, sig)
    return m.macd.vbt.crossed_above(m.signal), m.macd.vbt.crossed_below(m.signal)

def rsi_rev(df, p, lo, hi):
    r = vbt.RSI.run(df, p).rsi
    return r.vbt.crossed_below(lo), r.vbt.crossed_above(hi)

def bb_break(df, p, d):
    bb = vbt.BBANDS.run(df, p, d)
    return df.vbt.crossed_above(bb.upper), df.vbt.crossed_below(bb.lower)


STRATEGIES = {
    'SMA_10_30':  lambda df: sma_cross(df, 10, 30),
    'SMA_20_50':  lambda df: sma_cross(df, 20, 50),
    'SMA_50_200': lambda df: sma_cross(df, 50, 200),
    'MACD_12_26': lambda df: macd_cross(df, 12, 26, 9),
    'MACD_5_35':  lambda df: macd_cross(df, 5, 35, 5),
    'RSI_7':      lambda df: rsi_rev(df, 7, 25, 75),
    'RSI_14':     lambda df: rsi_rev(df, 14, 30, 70),
    'RSI_21':     lambda df: rsi_rev(df, 21, 35, 65),
    'BB_20':      lambda df: bb_break(df, 20, 2.0),
    'BB_50':      lambda df: bb_break(df, 50, 2.5),
}


# ─── Adapter: v1 candle strategies → vectorbt ───
def _candles_to_signals(df, fn):
    """تبدیل تابع candle-based v1 به entries/exits DataFrames."""
    entries_data, exits_data = {}, {}
    for sym in df.columns:
        prices = df[sym].values
        n = len(prices)
        candles = [{"t": i, "o": p, "h": p, "l": p, "c": p, "v": 1.0}
                   for i, p in enumerate(prices)]
        entries = np.zeros(n, dtype=bool)
        exits = np.zeros(n, dtype=bool)
        try:
            trades = fn(candles) or []
            for t in trades:
                idx = t.get("t")
                if idx is not None and 0 <= idx < n:
                    entries[idx] = True
                    if idx + 1 < n:
                        exits[idx + 1] = True
        except Exception:
            pass
        entries_data[sym] = entries
        exits_data[sym] = exits
    e_df = pd.DataFrame(entries_data, index=df.index)
    x_df = pd.DataFrame(exits_data, index=df.index)
    return e_df, x_df


# تلاش برای بارگذاری v1 library (اگر archve موجود بود)
V1_PATH = Path(__file__).parent.parent.parent / 'strategies' / 'library'
V1_LOADED = 0
if V1_PATH.exists():
    try:
        # اضافه کردن root به sys.path
        sys.path.insert(0, str(V1_PATH.parent.parent))
        from strategies.library.registry import CANDLE_STRATEGIES
        for name, fn in list(CANDLE_STRATEGIES.items())[:20]:  # فقط ۲۰ تا
            STRATEGIES[f'v1_{name}'] = (lambda df, f=fn: _candles_to_signals(df, f))
            V1_LOADED += 1
        print(f"✅ Loaded {V1_LOADED} strategies from v1 library")
    except Exception as e:
        print(f"⚠️ v1 library not loaded: {e}")
else:
    print(f"ℹ️ v1 library not found at {V1_PATH}")
