"""V2 Backtest — 100% Tool-Driven.
ابزارها: vectorbt + hmmlearn + pandas (بدون تغییر)"""
import json
import os
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import vectorbt as vbt

sys.path.insert(0, str(Path(__file__).parent))
from regime_detector import detect_regimes
from strategies_bank import STRATEGIES


def flatten(s):
    if isinstance(s.index, pd.MultiIndex):
        s = s.copy()
        s.index = s.index.get_level_values(-1)
    return s


def run():
    os.makedirs('v2/backtest/results', exist_ok=True)

    # ─── Load data ───
    with open('data/wallex_tmn_all.json', 'r') as f:
        raw = json.load(f)

    priority = ['BTCTMN', 'ETHTMN', 'BNBTMN', 'SOLTMN', 'XRPTMN', 'ADATMN', 'DOGETMN']
    df_dict = {
        s: [float(x) for _, x in sorted(raw[s].items())][-500:]
        for s in priority if s in raw
    }
    df = pd.DataFrame(df_dict).ffill().bfill()
    print(f"✅ Loaded {len(df.columns)} symbols, {len(df)} days\n")

    # ─── Detect regimes ───
    try:
        regime = detect_regimes(df)
        regime = regime.reindex(df.index).fillna('RANGE')
        print(f"📊 Regime distribution: {regime.value_counts().to_dict()}\n")
    except Exception as e:
        print(f"⚠️ HMM failed ({e}), falling back to MA50")
        btc = df.iloc[:, 0]
        regime = pd.Series(
            np.where(btc > btc.rolling(50).mean(), 'BULL', 'BEAR'),
            index=df.index,
        )

    # ─── Test all strategies × regimes ───
    results = []
    for name, sig_fn in STRATEGIES.items():
        try:
            entries, exits = sig_fn(df)
        except Exception as e:
            print(f"⚠️ {name}: {e}")
            continue

        for r in ['BULL', 'BEAR', 'RANGE']:
            mask = (regime == r).values[:, None]
            filt_e = pd.DataFrame(entries.values & mask, index=df.index, columns=df.columns)
            filt_x = pd.DataFrame(exits.values | ~mask, index=df.index, columns=df.columns)

            try:
                pf = vbt.Portfolio.from_signals(
                    df, filt_e, filt_x, init_cash=10000, fees=0.006, freq='1D'
                )
                sharpe_val = flatten(pf.sharpe_ratio()).mean()
                results.append({
                    'strategy': name,
                    'regime': r,
                    'sharpe': float(sharpe_val) if not pd.isna(sharpe_val) else 0.0,
                    'return_pct': float(flatten(pf.total_return()).mean() * 100),
                    'trades': int(pf.trades.count().sum()),
                })
            except Exception as e:
                print(f"⚠️ {name}/{r}: {e}")

    results_df = pd.DataFrame(results)
    results_df.to_csv('v2/backtest/results/per_regime.csv', index=False)

    # ─── Best per regime (by Sharpe) ───
    best = results_df.sort_values('sharpe', ascending=False).groupby('regime').head(1)
    best.to_csv('v2/backtest/results/best_per_regime.csv', index=False)
    print("🏆 Best per regime:")
    print(best.to_string(index=False))
    print()

    # ─── Build combo (pandas + numpy) ───
    regime_changed = (regime != regime.shift(1)).fillna(False).values[:, None]
    combo_e = np.zeros(df.shape, dtype=bool)
    combo_x = regime_changed.copy()

    for _, row in best.iterrows():
        sig_e, sig_x = STRATEGIES[row['strategy']](df)
        mask = (regime == row['regime']).values[:, None]
        combo_e |= sig_e.values & mask
        combo_x |= sig_x.values & mask

    combo_e_df = pd.DataFrame(combo_e, index=df.index, columns=df.columns)
    combo_x_df = pd.DataFrame(combo_x, index=df.index, columns=df.columns)

    pf_combo = vbt.Portfolio.from_signals(
        df, combo_e_df, combo_x_df, init_cash=10000, fees=0.006, freq='1D'
    )

    # ─── Combo results ───
    combo_ret = flatten(pf_combo.total_return() * 100)
    combo_sharpe = flatten(pf_combo.sharpe_ratio())
    bh_ret = flatten((df.iloc[-1] / df.iloc[0] - 1) * 100)

    combo_df = pd.DataFrame({
        'Symbol': combo_ret.index,
        'Combo_Ret_%': combo_ret.values.round(2),
        'B&H_Ret_%': bh_ret.values.round(2),
        'Edge_%': (combo_ret.values - bh_ret.values).round(2),
        'Sharpe': combo_sharpe.values.round(2),
    })
    combo_df.to_csv('v2/backtest/results/combo_results.csv', index=False)

    print("🎯 COMBO RESULT (best per regime):")
    print(combo_df.to_string(index=False))
    print()
    print(f"📊 Avg Combo: {combo_df['Combo_Ret_%'].mean():+.2f}%")
    print(f"📊 Avg B&H:   {combo_df['B&H_Ret_%'].mean():+.2f}%")
    print(f"🎯 Beat B&H:  {(combo_df['Edge_%'] > 0).sum()}/{len(combo_df)}")


if __name__ == "__main__":
    run()
