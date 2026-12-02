"""
V2 Backtest — Combo + Trailing Stop (ابزار محور)
- رژیم: MA100 (برای پایداری بیشتر)
- سیگنال: MACD
- خروج: فقط اگر رژیم BEAR شد یا Trailing Stop 10% فعال شد.
"""
import json
import os
import pandas as pd
import numpy as np
import vectorbt as vbt

def flatten_series(s):
    if isinstance(s.index, pd.MultiIndex):
        s = s.copy()
        s.index = s.index.get_level_values(-1)
    s.index.name = 'Symbol'
    return s

def run():
    os.makedirs('v2/backtest/results', exist_ok=True)
    with open('data/wallex_tmn_all.json', 'r') as f:
        raw = json.load(f)

    priority = ['BTCTMN', 'ETHTMN', 'BNBTMN', 'SOLTMN', 'XRPTMN', 'ADATMN', 'DOGETMN']
    df_dict = {s: [float(x) for _, x in sorted(raw[s].items())][-500:] for s in priority if s in raw}
    df = pd.DataFrame(df_dict).ffill().bfill()
    print(f"✅ Loaded {len(df.columns)} symbols.\n")

    # ─── ۱. رژیم با MA100 ───
    btc = df['BTCTMN']
    regime = pd.Series(
        np.where(btc > btc.rolling(100).mean(), 'BULL', 'BEAR'),
        index=df.index,
    )
    is_bull_arr = (regime == 'BULL').values[:, None]
    is_bear_arr = ~is_bull_arr

    # ─── ۲. سیگنال MACD ───
    macd = vbt.MACD.run(df, fast_window=12, slow_window=26, signal_window=9)
    macd_entries = macd.macd.vbt.crossed_above(macd.signal)
    macd_exits = macd.macd.vbt.crossed_below(macd.signal)

    # ─── ۳. فیلتر رژیم ───
    smart_entries = pd.DataFrame(macd_entries.values & is_bull_arr, index=df.index, columns=df.columns)
    smart_exits = pd.DataFrame(macd_exits.values | is_bear_arr, index=df.index, columns=df.columns)

    # ─── ۴. اجرا با Trailing Stop (ابزار خود vectorbt) ───
    # sl_trail=True یعنی حد ضرر متحرک (وقتی قیمت بالا رفت، حد ضرر هم بالا می‌رود)
    # sl_stop=0.10 یعنی اگر ۱۰٪ از سقف افتاد، بفروش.
    pf = vbt.Portfolio.from_signals(
        df, smart_entries, smart_exits,
        init_cash=10000, fees=0.006, freq='1D',
        sl_stop=0.10,       # ۱۰٪ حد ضرر
        sl_trail=True,      # حد ضرر متحرک (Trailing)
    )

    # ─── ۵. آمار ───
    total_ret = flatten_series(pf.total_return() * 100)
    sharpe = flatten_series(pf.sharpe_ratio())
    trades = flatten_series(pf.trades.count().astype(int))
    bh_ret = flatten_series((df.iloc[-1] / df.iloc[0] - 1) * 100)

    res_df = pd.DataFrame({
        'Symbol': total_ret.index,
        'Combo_Ret_%': total_ret.values.round(2),
        'B&H_Ret_%': bh_ret.values.round(2),
        'Edge_%': (total_ret.values - bh_ret.values).round(2),
        'Sharpe': sharpe.values.round(2),
        'Trades': trades.values,
    })

    res_df.to_csv('v2/backtest/results/combo_results.csv', index=False)
    print(res_df.to_string(index=False))

    print("\n" + "=" * 60)
    print("📊 COMBO + TRAILING STOP (MA100 Regime)")
    print("=" * 60)
    wins = (res_df['Edge_%'] > 0).sum()
    print(f"Beat B&H        : {wins}/{len(res_df)}")
    print(f"Avg Combo Ret   : {res_df['Combo_Ret_%'].mean():+.2f}%")
    print(f"Avg B&H Ret     : {res_df['B&H_Ret_%'].mean():+.2f}%")

if __name__ == "__main__":
    run()
