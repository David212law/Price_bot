"""
V2 Backtest — 100% Tool-Driven.
- اجرا با vectorbt
- تحلیل و مرج با pandas (بدون حلقه برای آمار)
"""
import json
import os
import pandas as pd
import numpy as np
import vectorbt as vbt


def flatten_series(s):
    """اگه MultiIndex بود، به index ساده تبدیل کن."""
    if isinstance(s.index, pd.MultiIndex):
        s = s.copy()
        s.index = s.index.get_level_values(-1)
    s.index.name = 'Symbol'
    return s


def run():
    os.makedirs('v2/backtest/results', exist_ok=True)

    # ─── ۱. بارگذاری داده ───
    with open('data/wallex_tmn_all.json', 'r') as f:
        raw = json.load(f)

    priority = ['BTCTMN', 'ETHTMN', 'BNBTMN', 'SOLTMN', 'XRPTMN', 'ADATMN', 'DOGETMN']
    df_dict = {}
    for s in priority:
        if s in raw:
            data = raw[s]
            prices = [float(x) for _, x in sorted(data.items())] if isinstance(data, dict) else [float(x) for x in data]
            df_dict[s] = prices[-500:]

    df = pd.DataFrame(df_dict).ffill().bfill()
    print(f"✅ Loaded {len(df.columns)} symbols, {len(df)} days.\n")

    # ─── ۲. اجرای استراتژی ───
    fast_ma = vbt.MA.run(df, 20).ma
    slow_ma = vbt.MA.run(df, 50).ma
    entries = fast_ma.vbt.crossed_above(slow_ma)
    exits = fast_ma.vbt.crossed_below(slow_ma)

    pf = vbt.Portfolio.from_signals(df, entries, exits, init_cash=10000, fees=0.006, freq='1D')

    # ─── ۳. جمع‌آوری آمار با ابزارها ───
    # هر سری را با ابزار vectorbt بساز، سپس flatten کن
    total_ret = flatten_series(pf.total_return() * 100)
    sharpe = flatten_series(pf.sharpe_ratio())
    max_dd = flatten_series(pf.max_drawdown() * 100)
    trades = flatten_series(pf.trades.count().astype(int))
    bh_ret = flatten_series((df.iloc[-1] / df.iloc[0] - 1) * 100)

    # ─── ۴. مرج همه با pandas (بدون حلقه) ───
    result_df = pd.concat({
        'Strategy_Ret_%': total_ret,
        'B&H_Ret_%': bh_ret,
        'Sharpe': sharpe,
        'Max_DD_%': max_dd,
        'Trades': trades,
    }, axis=1).round(2)

    result_df['Edge_%'] = (result_df['Strategy_Ret_%'] - result_df['B&H_Ret_%']).round(2)

    # ─── ۵. رژیم‌ها ───
    btc = df['BTCTMN']
    regime = pd.Series(np.where(btc > btc.rolling(50).mean(), 'BULL', 'BEAR'), index=df.index)

    asset_returns = pf.asset_returns() * 100
    if isinstance(asset_returns.columns, pd.MultiIndex):
        asset_returns.columns = asset_returns.columns.get_level_values(-1)

    regime_avg = asset_returns.groupby(regime).mean()

    # اضافه کردن per-regime (این‌ها هم ابزارمحور — با pandas)
    if 'BULL' in regime_avg.index:
        result_df['BULL_Avg_%'] = flatten_series(regime_avg.loc['BULL']).round(3).reindex(result_df.index)
    else:
        result_df['BULL_Avg_%'] = 0

    if 'BEAR' in regime_avg.index:
        result_df['BEAR_Avg_%'] = flatten_series(regime_avg.loc['BEAR']).round(3).reindex(result_df.index)
    else:
        result_df['BEAR_Avg_%'] = 0

    # ─── ۶. مرتب‌سازی ستون‌ها + ذخیره ───
    result_df = result_df.reset_index()
    cols = ['Symbol', 'Strategy_Ret_%', 'B&H_Ret_%', 'Edge_%', 'Sharpe', 'Max_DD_%', 'Trades', 'BULL_Avg_%', 'BEAR_Avg_%']
    result_df = result_df[cols]

    result_df.to_csv('v2/backtest/results/vbt_results.csv', index=False)
    print(result_df.to_string(index=False))
    print("\n✅ Saved to v2/backtest/results/vbt_results.csv")

    # ─── خلاصه ───
    wins = (result_df['Edge_%'] > 0).sum()
    avg_edge = result_df['Edge_%'].mean()
    print(f"\n📊 Beat B&H: {wins}/{len(result_df)} | Avg Edge: {avg_edge:+.2f}%")


if __name__ == "__main__":
    run()
