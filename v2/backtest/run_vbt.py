"""
V2 Backtest — 100% Tool-Driven (vectorbt + pandas).
- تست استراتژی SMA
- مقایسه با Buy & Hold
- بررسی عملکرد در رژیم‌های BULL و BEAR (بر اساس MA50)
- خروجی CSV
"""
import json
import os
import pandas as pd
import numpy as np
import vectorbt as vbt

def run():
    os.makedirs('v2/backtest/results', exist_ok=True)
    
    # ۱. بارگذاری دیتا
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

    # ۲. استراتژی (SMA Cross)
    fast_ma = vbt.MA.run(df, 20).ma
    slow_ma = vbt.MA.run(df, 50).ma
    entries = fast_ma.vbt.crossed_above(slow_ma)
    exits = fast_ma.vbt.crossed_below(slow_ma)

    # ۳. اجرای پورتفولیو (ابزار اصلی)
    pf = vbt.Portfolio.from_signals(df, entries, exits, init_cash=10000, fees=0.006, freq='1D')

    # ۴. استخراج آمار با خود ابزار (بدون حلقه!)
    stats = pf.stats()
    
    # ۵. محاسبه Buy & Hold با pandas
    bh_ret = (df.iloc[-1] / df.iloc[0] - 1) * 100

    # ۶. تعریف رژیم با pandas (MA50 روی BTC)
    btc = df['BTCTMN'] if 'BTCTMN' in df else df.iloc[:, 0]
    regime = pd.Series(np.where(btc > btc.rolling(50).mean(), 'BULL', 'BEAR'), index=df.index)
    
    # ۷. میانگین بازدهی پورتفولیو در هر رژیم (با pandas groupby)
    port_returns = pf.returns() * 100
    regime_avg = port_returns.groupby(regime).mean()

    # ۸. ساخت جدول خروجی نهایی
    results = []
    for sym in df.columns:
        results.append({
            'Symbol': sym,
            'Strategy_Ret_%': round(stats.loc['Total Return [%]', sym], 2),
            'B&H_Ret_%': round(bh_ret[sym], 2),
            'Edge_%': round(stats.loc['Total Return [%]', sym] - bh_ret[sym], 2),
            'Sharpe': round(stats.loc['Sharpe Ratio', sym], 2) if not pd.isna(stats.loc['Sharpe Ratio', sym]) else 0,
            'Max_DD_%': round(stats.loc['Max Drawdown [%]', sym], 2),
            'Trades': int(stats.loc['Total Trades', sym]),
            'Avg_BULL_Ret_%': round(regime_avg.loc['BULL', sym], 3) if 'BULL' in regime_avg.index else 0,
            'Avg_BEAR_Ret_%': round(regime_avg.loc['BEAR', sym], 3) if 'BEAR' in regime_avg.index else 0,
        })

    res_df = pd.DataFrame(results)
    res_df.to_csv('v2/backtest/results/vbt_results.csv', index=False)
    
    print(res_df.to_string(index=False))
    print("\n✅ Results saved to v2/backtest/results/vbt_results.csv")

if __name__ == "__main__":
    run()
