"""V2 Backtest — Tool-Driven (vectorbt + hmmlearn + pandas)."""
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


def safe_sharpe(val):
    """Sharpe=inf یا nan → 0"""
    if pd.isna(val) or np.isinf(val):
        return 0.0
    return float(val)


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

    # ─── Test: measure strategy returns DURING each regime's days ───
    results = []
    for name, sig_fn in STRATEGIES.items():
        try:
            entries, exits = sig_fn(df)
        except Exception as e:
            print(f"⚠️ {name}: {e}")
            continue

        # Run full strategy (no regime filter)
        try:
            pf_full = vbt.Portfolio.from_signals(
                df, entries, exits, init_cash=10000, fees=0.006, freq='1D'
            )
            ret_df = pf_full.returns()
        except Exception as e:
            print(f"⚠️ {name} exec: {e}")
            continue

        # For each regime, measure returns ON regime days only
        for r in ['BULL', 'BEAR', 'RANGE']:
            mask = (regime == r).values
            if mask.sum() < 5:
                continue

            regime_rets = ret_df.values[mask]  # (days_in_regime, n_symbols)

            # Only consider symbols that actually traded
            trading = (regime_rets != 0).any(axis=0)
            if not trading.any():
                continue

            sub = regime_rets[:, trading]
            mean_per = sub.mean(axis=0)
            std_per = sub.std(axis=0)

            sharpe_arr = np.where(
                std_per > 1e-10,
                mean_per / std_per * np.sqrt(365),
                0.0,
            )
            total_per = (np.prod(1 + sub, axis=0) - 1) * 100

            results.append({
                'strategy': name,
                'regime': r,
                'sharpe': float(np.mean(sharpe_arr)),
                'return_pct': float(np.mean(total_per)),
                'days_in_regime': int(mask.sum()),
                'symbols_traded': int(trading.sum()),
            })

    results_df = pd.DataFrame(results)
    results_df = results_df.sort_values(
        ['regime', 'sharpe', 'return_pct'],
        ascending=[True, False, False],
    )
    results_df.to_csv('v2/backtest/results/per_regime.csv', index=False)

    # ─── Best per regime (top 1 by Sharpe, min 5 days) ───
    best = results_df.groupby('regime').head(1).reset_index(drop=True)
    best.to_csv('v2/backtest/results/best_per_regime.csv', index=False)
    print("🏆 Best per regime:")
    print(best.to_string(index=False))
    print()

    # ─── Build combo (fix broadcasting) ───
    n_rows, n_cols = df.shape
    combo_e = np.zeros((n_rows, n_cols), dtype=bool)
    combo_x = np.zeros((n_rows, n_cols), dtype=bool)

    # Force close on regime change
    regime_changed_2d = (regime != regime.shift(1)).fillna(False).values[:, None]
    combo_x |= regime_changed_2d  # (N,7) |= (N,1) → broadcasts fine

    for _, row in best.iterrows():
        if row['strategy'] not in STRATEGIES:
            continue
        sig_e, sig_x = STRATEGIES[row['strategy']](df)
        mask = (regime == row['regime']).values[:, None]
        combo_e |= (sig_e.values & mask)  # (N,7) |= (N,7)
        combo_x |= (sig_x.values & mask)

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
        'Sharpe': [round(safe_sharpe(x), 2) for x in combo_sharpe.values],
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
