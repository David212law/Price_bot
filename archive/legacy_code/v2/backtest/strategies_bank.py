"""بانک استراتژی — vectorbt core + v1 library adapter."""
import sys
from pathlib import Path
import numpy as np
import pandas as pd
import vectorbt as vbt


# ─── Core (vectorbt indicators) ───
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


# ─── v1 adapter (fixed: timestamp → index) ───
START_MS = 1700000000000
DAY_MS = 86400000


def _candles_to_signals(df, fn):
    """v1 candle strategy → vectorbt entries/exits.

    Assumptions (matching v1):
    - Candles have SPREAD (h != l != c)
    - Exit = next entry, or 5 days later (whichever sooner)
    """
    entries_df = pd.DataFrame(False, index=df.index, columns=df.columns)
    exits_df = pd.DataFrame(False, index=df.index, columns=df.columns)

    SPREAD = 0.005  # v1 default
    for sym in df.columns:
        prices = df[sym].values
        n = len(prices)
        candles = [
            {"t": START_MS + i * DAY_MS, "o": p,
             "h": p * (1 + SPREAD), "l": p * (1 - SPREAD),
             "c": p, "v": 1.0}
            for i, p in enumerate(prices)
        ]

        try:
            trades = fn(candles) or []
        except Exception:
            continue

        if not trades:
            continue

        # Extract entry indices from trades
        entry_indices = []
        for t in trades:
            ts = t.get("t")
            if ts is None:
                continue
            idx = int((ts - START_MS) / DAY_MS)
            if 0 <= idx < n:
                entry_indices.append(idx)

        entry_indices = sorted(set(entry_indices))
        if not entry_indices:
            continue

        col_idx = entries_df.columns.get_loc(sym)
        for i, entry_idx in enumerate(entry_indices):
            entries_df.iloc[entry_idx, col_idx] = True
            # Exit: 5 days later, or next entry (whichever sooner)
            exit_idx = entry_idx + 5
            if i + 1 < len(entry_indices) and entry_indices[i + 1] < exit_idx:
                exit_idx = entry_indices[i + 1]
            exit_idx = min(exit_idx, n - 1)
            exits_df.iloc[exit_idx, col_idx] = True

    return entries_df, exits_df


# ─── Load v1 library (if available) ───
V1_PATH = Path(__file__).parent.parent.parent / 'strategies' / 'library'
V1_LOADED = 0
if V1_PATH.exists():
    try:
        sys.path.insert(0, str(V1_PATH.parent.parent))
        from strategies.library.registry import CANDLE_STRATEGIES
        for name, fn in list(CANDLE_STRATEGIES.items())[:20]:
            STRATEGIES[f'v1_{name}'] = (lambda df, f=fn: _candles_to_signals(df, f))
            V1_LOADED += 1
        print(f"✅ Loaded {V1_LOADED} strategies from v1 library")
    except Exception as e:
        print(f"⚠️ v1 library failed: {e}")
else:
    print(f"ℹ️ v1 library not found")
