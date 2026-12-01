"""
V2 Backtest — 100% Tool-Driven.
استفاده از متدهای مستقیم vectorbt برای آمار (بدون stats()).
"""
import json
import os
import pandas as pd
import numpy as np
import vectorbt as vbt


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

    # ─── ۲. اجرای استراتژی با vectorbt ───
    fast_ma = vbt.MA.run(df, 20).ma
    slow_ma = vbt.MA.run(df, 50).ma
    entries = fast_ma.vbt.crossed_above(slow_ma)
    exits = fast_ma.vbt.crossed_below(slow_ma)

    pf = vbt.Portfolio.from_signals(df, entries, exits, init_cash=10000, fees=0.006, freq='1D')

    # ─── ۳. تحلیل با متدهای مستقیم vectorbt (ابزارمحور) ───
    # به جای stats_df.loc[...]، مستقیماً متد صدا می‌زنیم
    total_ret = pf.total_return() * 100
    sharpe = pf.sharpe_ratio()
    max_dd = pf.max_drawdown() * 100
    trades = pf.trades.count()
    
    bh_ret = (df.iloc[-1] / df.iloc[0] - 1) * 100

    # تعریف رژیم (MA50 روی BTC)
    btc = df['BTCTMN']
    regime = pd.Series(np.where(btc > btc.rolling(50).mean(), 'BULL', 'BEAR'), index=df.index)

    # استخراج بازدهی هر دارایی و گروه‌بندی بر اساس رژیم
    asset_returns = pf.asset_returns() * 100
    if isinstance(asset_returns.columns, pd.MultiIndex):
        asset_returns.columns = asset_returns.columns.get_level_values(-1)
    
    regime_avg = asset_returns.groupby(regime).mean()

    # ─── ۴. ساخت جدول نهایی (ابزار تحلیل pandas) ───
    results = []
    for sym in df.columns:
        bull = regime_avg.loc['BULL', sym] if 'BULL' in regime_avg.index else 0
        bear = regime_avg.loc['BEAR', sym] if 'BEAR' in regime_avg.index else 0

        results.append({
            'Symbol': sym,
            'Strategy_Ret_%': round(float(total_ret[sym]), 2),
            'B&H_Ret_%': round(float(bh_ret[sym]), 2),
            'Edge_%': round(float(total_ret[sym] - bh_ret[sym]), 2),
            'Sharpe': round(float(sharpe[sym]), 2) if not pd.isna(sharpe[sym]) else 0,
            'Max_DD_%': round(float(max_dd[sym]), 2),
            'Trades': int(trades[sym]),
            'BULL_Avg_%': round(float(bull), 3),
            'BEAR_Avg_%': round(float(bear), 3)
        })

    res_df = pd.DataFrame(results)
    res_df.to_csv('v2/backtest/results/vbt_results.csv', index=False)

    print(res_df.to_string(index=False))
    print("\n✅ Results saved to v2/backtest/results/vbt_results.csv")


if __name__ == "__main__":
    run()
