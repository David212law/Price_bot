"""
V2 Backtest — Multi-Strategy Tool-Driven.
- تست SMA، MACD، RSI با vectorbt
- مقایسه با B&H
- تحلیل رژیم با pandas
"""
import json
import os
import pandas as pd
import numpy as np
import vectorbt as vbt

# ─── تعریف استراتژی‌ها با ابزارهای vectorbt ───
def get_signals(df):
    signals = {}
    
    # ۱. SMA Cross (20/50)
    fast_ma = vbt.MA.run(df, 20).ma
    slow_ma = vbt.MA.run(df, 50).ma
    signals['SMA_20_50'] = {
        'entries': fast_ma.vbt.crossed_above(slow_ma),
        'exits': fast_ma.vbt.crossed_below(slow_ma)
    }
    
    # ۲. MACD (12/26/9)
    macd = vbt.MACD.run(df, fast_window=12, slow_window=26, signal_window=9)
    signals['MACD_12_26'] = {
        'entries': macd.macd.vbt.crossed_above(macd.signal),
        'exits': macd.macd.vbt.crossed_below(macd.signal)
    }
    
    # ۳. RSI Mean Reversion (14)
    rsi = vbt.RSI.run(df, window=14)
    signals['RSI_14'] = {
        'entries': rsi.rsi.vbt.crossed_below(30),
        'exits': rsi.rsi.vbt.crossed_above(70)
    }
    
    return signals

def flatten_series(s):
    if isinstance(s.index, pd.MultiIndex):
        s = s.copy()
        s.index = s.index.get_level_values(-1)
    s.index.name = 'Symbol'
    return s

def run():
    os.makedirs('v2/backtest/results', exist_ok=True)

    # ─── بارگذاری داده ───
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

    # ─── تعریف رژیم (MA50) ───
    btc = df['BTCTMN']
    regime = pd.Series(np.where(btc > btc.rolling(50).mean(), 'BULL', 'BEAR'), index=df.index)

    # ─── اجرای همه استراتژی‌ها ───
    all_signals = get_signals(df)
    final_results = []

    for strat_name, sig in all_signals.items():
        print(f"⏳ Running {strat_name}...")
        pf = vbt.Portfolio.from_signals(df, sig['entries'], sig['exits'], init_cash=10000, fees=0.006, freq='1D')
        
        # آمار
        total_ret = flatten_series(pf.total_return() * 100)
        sharpe = flatten_series(pf.sharpe_ratio())
        trades = flatten_series(pf.trades.count().astype(int))
        bh_ret = flatten_series((df.iloc[-1] / df.iloc[0] - 1) * 100)
        
        # رژیم‌ها (بدون inf)
        asset_returns = pf.asset_returns() * 100
        if isinstance(asset_returns.columns, pd.MultiIndex):
            asset_returns.columns = asset_returns.columns.get_level_values(-1)
        asset_returns = asset_returns.replace([np.inf, -np.inf], np.nan).fillna(0)
        regime_avg = asset_returns.groupby(regime).mean()
        
        # ساخت جدول برای این استراتژی
        res_df = pd.concat({
            'Strategy_Ret_%': total_ret,
            'B&H_Ret_%': bh_ret,
            'Sharpe': sharpe,
            'Trades': trades,
        }, axis=1).round(2)
        
        res_df['Edge_%'] = (res_df['Strategy_Ret_%'] - res_df['B&H_Ret_%']).round(2)
        res_df['BULL_Avg_%'] = flatten_series(regime_avg.loc['BULL']).round(3) if 'BULL' in regime_avg.index else 0
        res_df['BEAR_Avg_%'] = flatten_series(regime_avg.loc['BEAR']).round(3) if 'BEAR' in regime_avg.index else 0
        res_df['Strategy'] = strat_name
        
        final_results.append(res_df.reset_index())

    # ─── ترکیب نهایی ───
    combined = pd.concat(final_results, ignore_index=True)
    
    cols = ['Strategy', 'Symbol', 'Strategy_Ret_%', 'B&H_Ret_%', 'Edge_%', 'Sharpe', 'Trades', 'BULL_Avg_%', 'BEAR_Avg_%']
    combined = combined[cols]
    
    combined.to_csv('v2/backtest/results/multi_strategy_results.csv', index=False)
    print("\n✅ Saved to v2/backtest/results/multi_strategy_results.csv")
    
    # ─── خلاصه ───
    print("\n" + "="*80)
    print("📊 STRATEGY COMPARISON (Avg Edge across all symbols)")
    print("="*80)
    summary = combined.groupby('Strategy')[['Edge_%', 'Strategy_Ret_%', 'B&H_Ret_%']].mean().round(2)
    print(summary.to_string())

if __name__ == "__main__":
    run()
