"""
V2 Backtest — Multi-Strategy + Regime Analysis.
- اجرای SMA, MACD, RSI
- پیدا کردن بهترین استراتژی در هر رژیم (BULL/BEAR)
"""
import json
import os
import pandas as pd
import numpy as np
import vectorbt as vbt

def get_signals(df):
    signals = {}
    # ۱. SMA Cross
    fast_ma = vbt.MA.run(df, 20).ma
    slow_ma = vbt.MA.run(df, 50).ma
    signals['SMA'] = {'entries': fast_ma.vbt.crossed_above(slow_ma), 'exits': fast_ma.vbt.crossed_below(slow_ma)}
    
    # ۲. MACD
    macd = vbt.MACD.run(df, fast_window=12, slow_window=26, signal_window=9)
    signals['MACD'] = {'entries': macd.macd.vbt.crossed_above(macd.signal), 'exits': macd.macd.vbt.crossed_below(macd.signal)}
    
    # ۳. RSI
    rsi = vbt.RSI.run(df, window=14)
    signals['RSI'] = {'entries': rsi.rsi.vbt.crossed_below(30), 'exits': rsi.rsi.vbt.crossed_above(70)}
    
    return signals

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

    # رژیم
    btc = df['BTCTMN']
    regime = pd.Series(np.where(btc > btc.rolling(50).mean(), 'BULL', 'BEAR'), index=df.index)

    all_signals = get_signals(df)
    final_results = []

    for strat_name, sig in all_signals.items():
        pf = vbt.Portfolio.from_signals(df, sig['entries'], sig['exits'], init_cash=10000, fees=0.006, freq='1D')
        
        total_ret = flatten_series(pf.total_return() * 100)
        trades = flatten_series(pf.trades.count().astype(int))
        
        # بازدهی در رژیم‌ها
        asset_returns = pf.asset_returns() * 100
        if isinstance(asset_returns.columns, pd.MultiIndex):
            asset_returns.columns = asset_returns.columns.get_level_values(-1)
        asset_returns = asset_returns.replace([np.inf, -np.inf], np.nan).fillna(0)
        regime_avg = asset_returns.groupby(regime).mean()
        
        res_df = pd.DataFrame({
            'Strategy': strat_name,
            'Symbol': total_ret.index,
            'Total_Ret_%': total_ret.values.round(2),
            'Trades': trades.values,
            'BULL_Avg_%': flatten_series(regime_avg.loc['BULL']).round(3).reindex(total_ret.index).values if 'BULL' in regime_avg.index else 0,
            'BEAR_Avg_%': flatten_series(regime_avg.loc['BEAR']).round(3).reindex(total_ret.index).values if 'BEAR' in regime_avg.index else 0,
        })
        final_results.append(res_df)

    combined = pd.concat(final_results, ignore_index=True)
    combined.to_csv('v2/backtest/results/regime_analysis.csv', index=False)
    
    # پیدا کردن بهترین استراتژی در هر رژیم (میانگین روی همه نمادها)
    print("\n" + "="*60)
    print("🏆 BEST STRATEGY PER REGIME (Avg across all symbols)")
    print("="*60)
    
    best_bull = combined.groupby('Strategy')['BULL_Avg_%'].mean().sort_values(ascending=False)
    best_bear = combined.groupby('Strategy')['BEAR_Avg_%'].mean().sort_values(ascending=False)
    
    print(f"\n🟢 BULL Market (بازار صعودی):")
    print(best_bull.to_string())
    
    print(f"\n🔴 BEAR Market (بازار نزولی):")
    print(best_bear.to_string())
    
    print("\n✅ Saved to v2/backtest/results/regime_analysis.csv")

if __name__ == "__main__":
    run()
