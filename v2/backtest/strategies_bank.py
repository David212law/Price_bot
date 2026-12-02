"""بانک استراتژی‌ها — فقط اتصال به vectorbt indicators.
هر استراتژی = یک تابع که (entries, exits) برمی‌گرداند.
هیچ محاسبه‌ای اینجا نیست، همه از vectorbt."""
import vectorbt as vbt


def sma_cross(df, n1, n2):
    fast = vbt.MA.run(df, n1).ma
    slow = vbt.MA.run(df, n2).ma
    return fast.vbt.crossed_above(slow), fast.vbt.crossed_below(slow)


def macd_cross(df, fast, slow, signal):
    m = vbt.MACD.run(df, fast, slow, signal)
    return m.macd.vbt.crossed_above(m.signal), m.macd.vbt.crossed_below(m.signal)


def rsi_reversion(df, period, lo, hi):
    r = vbt.RSI.run(df, period).rsi
    return r.vbt.crossed_below(lo), r.vbt.crossed_above(hi)


def bb_breakout(df, period, dev):
    bb = vbt.BBANDS.run(df, period, dev)
    return df.vbt.crossed_above(bb.upper), df.vbt.crossed_below(bb.lower)


# ─── بانک استراتژی‌ها (فقط دیکشنری) ───
STRATEGIES = {
    'SMA_10_30':  lambda df: sma_cross(df, 10, 30),
    'SMA_20_50':  lambda df: sma_cross(df, 20, 50),
    'SMA_50_200': lambda df: sma_cross(df, 50, 200),
    'MACD_12_26': lambda df: macd_cross(df, 12, 26, 9),
    'MACD_5_35':  lambda df: macd_cross(df, 5, 35, 5),
    'RSI_7':      lambda df: rsi_reversion(df, 7, 25, 75),
    'RSI_14':     lambda df: rsi_reversion(df, 14, 30, 70),
    'RSI_21':     lambda df: rsi_reversion(df, 21, 35, 65),
    'BB_20':      lambda df: bb_breakout(df, 20, 2.0),
    'BB_50':      lambda df: bb_breakout(df, 50, 2.5),
}
