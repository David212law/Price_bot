"""
V2 Backtest — 100% Tool-Driven (vectorbt + pandas).
- SMA Cross روی ۷ نماد
- مقایسه با Buy & Hold
- میانگین بازدهی در رژیم‌های BULL/BEAR (MA50 روی BTC)
- خروجی CSV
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
            prices = (
                [float(x) for _, x in sorted(data.items())]
                if isinstance(data, dict)
                else [float(x) for x in data]
            )
            df_dict[s] = prices[-500:]

    df = pd.DataFrame(df_dict).ffill().bfill()
    print(f"✅ Loaded {len(df.columns)} symbols, {len(df)} days.\n")

    # ─── ۲. استراتژی SMA Cross (۲۰/۵۰) ───
    fast_ma = vbt.MA.run(df, 20).ma
    slow_ma = vbt.MA.run(df, 50).ma
    entries = fast_ma.vbt.crossed_above(slow_ma)
    exits = fast_ma.vbt.crossed_below(slow_ma)

    # ─── ۳. اجرای پورتفولیو (ابزار اصلی) ───
    pf = vbt.Portfolio.from_signals(
        df, entries, exits,
        init_cash=10000,
        fees=0.006,
        freq='1D',
    )

    # ─── ۴. آمار per-symbol با agg_func=None ───
    stats_df = pf.stats(agg_func=None)  # ← کلید fix

    # ─── ۵. Buy & Hold ───
    bh_ret = (df.iloc[-1] / df.iloc[0] - 1) * 100

    # ─── ۶. رژیم‌ها با pandas (MA50 روی BTC) ───
    btc = df['BTCTMN'] if 'BTCTMN' in df else df.iloc[:, 0]
    regime = pd.Series(
        np.where(btc > btc.rolling(50).mean(), 'BULL', 'BEAR'),
        index=df.index,
    )

    # ─── ۷. میانگین بازدهی روزانه به تفکیک رژیم (pandas groupby) ───
    port_returns = pf.returns() * 100
    regime_avg = port_returns.groupby(regime).mean()

    # ─── ۸. ساخت جدول ───
    results = []
    for sym in df.columns:
        bull_ret = regime_avg.loc['BULL', sym] if 'BULL' in regime_avg.index else 0
        bear_ret = regime_avg.loc['BEAR', sym] if 'BEAR' in regime_avg.index else 0

        strat_ret = stats_df.loc['Total Return [%]', sym]
        sharpe = stats_df.loc['Sharpe Ratio', sym]
        dd = stats_df.loc['Max Drawdown [%]', sym]
        trades = stats_df.loc['Total Trades', sym]

        results.append({
            'Symbol': sym,
            'Strategy_Ret_%': round(float(strat_ret), 2),
            'B&H_Ret_%': round(float(bh_ret[sym]), 2),
            'Edge_%': round(float(strat_ret - bh_ret[sym]), 2),
            'Sharpe': round(float(sharpe), 2) if not pd.isna(sharpe) else 0.0,
            'Max_DD_%': round(float(dd), 2),
            'Trades': int(trades),
            'Avg_BULL_Ret_%': round(float(bull_ret), 3),
            'Avg_BEAR_Ret_%': round(float(bear_ret), 3),
        })

    res_df = pd.DataFrame(results)
    res_df.to_csv('v2/backtest/results/vbt_results.csv', index=False)

    print(res_df.to_string(index=False))
    print("\n✅ Results saved to v2/backtest/results/vbt_results.csv")

    # ─── خلاصه ───
    wins = (res_df['Edge_%'] > 0).sum()
    avg_edge = res_df['Edge_%'].mean()
    print(f"\n📊 Beat B&H: {wins}/{len(res_df)} | Avg Edge: {avg_edge:+.2f}%")


if __name__ == "__main__":
    run()
