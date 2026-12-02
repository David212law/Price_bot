"""V2 Backtest — Tool-Driven with hysteresis + position state."""
import json
import os
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import vectorbt as vbt

sys.path.insert(0, str(Path(__file__).parent))
from regime_detector import detect_regimes, apply_hysteresis
from strategies_bank import STRATEGIES


def flatten(s):
    if isinstance(s.index, pd.MultiIndex):
        s = s.copy()
        s.index = s.index.get_level_values(-1)
    return s


def safe(v):
    if pd.isna(v) or np.isinf(v):
        return 0.0
    return float(v)


def entries_exits_to_position(entries, exits):
    """sparse entry/exit → continuous 0/1 position (vectorized)."""
    n = len(entries)
    idx_e = np.where(entries, np.arange(n)[:, None], -1)
    idx_x = np.where(exits, np.arange(n)[:, None], -1)
    last_e = np.maximum.accumulate(idx_e, axis=0)
    last_x = np.maximum.accumulate(idx_x, axis=0)
    return (last_e > last_x).astype(float)


def test_restricted(df, entries, exits, mask_series):
    """تست استراتژی که فقط در رژیم mask اجازه معامله دارد."""
    mask_2d = mask_series.values[:, None]
    filt_e = entries.values & mask_2d
    filt_x = exits.values | ~mask_2d

    if filt_e.sum() == 0:
        return {'sharpe': 0.0, 'return_pct': 0.0, 'trades': 0}

    pf = vbt.Portfolio.from_signals(
        df,
        pd.DataFrame(filt_e, index=df.index, columns=df.columns),
        pd.DataFrame(filt_x, index=df.index, columns=df.columns),
        init_cash=10000, fees=0.006, freq='1D',
    )
    s = flatten(pf.sharpe_ratio()).mean()
    r = flatten(pf.total_return() * 100).mean()
    return {
        'sharpe': safe(s),
        'return_pct': safe(r),
        'trades': int(pf.trades.count().sum()),
    }


def run():
    os.makedirs('v2/backtest/results', exist_ok=True)
    with open('data/wallex_tmn_all.json', 'r') as f:
        raw = json.load(f)

    priority = ['BTCTMN', 'ETHTMN', 'BNBTMN', 'SOLTMN', 'XRPTMN', 'ADATMN', 'DOGETMN']
    df_dict = {s: [float(x) for _, x in sorted(raw[s].items())][-500:]
               for s in priority if s in raw}
    df = pd.DataFrame(df_dict).ffill().bfill()
    print(f"✅ Loaded {len(df.columns)} symbols, {len(df)} days\n")

    # ─── Regime: HMM + hysteresis ───
    try:
        raw_regime = detect_regimes(df)
        regime = apply_hysteresis(raw_regime, min_days=7).reindex(df.index).bfill()
        print(f"📊 Raw HMM regime:        {raw_regime.value_counts().to_dict()}")
        print(f"📊 After hysteresis (7d): {regime.value_counts().to_dict()}\n")
    except Exception as e:
        print(f"⚠️ HMM failed: {e}, using MA50")
        btc = df.iloc[:, 0]
        regime = pd.Series(np.where(btc > btc.rolling(50).mean(), 'BULL', 'BEAR'),
                            index=df.index)

    # ─── Test: each strategy restricted to each regime ───
    results = []
    for name, sig_fn in STRATEGIES.items():
        try:
            entries, exits = sig_fn(df)
        except Exception:
            continue

        for r in ['BULL', 'RANGE', 'BEAR']:
            mask = (regime == r)
            if mask.sum() < 10:
                continue
            m = test_restricted(df, entries, exits, mask)
            results.append({
                'strategy': name,
                'regime': r,
                'sharpe': m['sharpe'],
                'return_pct': m['return_pct'],
                'trades': m['trades'],
                'regime_days': int(mask.sum()),
            })

    results_df = pd.DataFrame(results)
    results_df = results_df.sort_values(['regime', 'sharpe'], ascending=[True, False])
    results_df.to_csv('v2/backtest/results/per_regime.csv', index=False)

    best = results_df.groupby('regime').head(1).reset_index(drop=True)
    best.to_csv('v2/backtest/results/best_per_regime.csv', index=False)
    print("🏆 Best per regime (by Sharpe):")
    print(best.to_string(index=False))
    print()

    # ─── Build combo: use position state per regime ───
    best_map = dict(zip(best['regime'], best['strategy']))
    print(f"📋 Active strategies: {best_map}\n")

    # get each strategy's position state
    positions = {}
    for name in set(best_map.values()):
        if name not in STRATEGIES:
            continue
        e, x = STRATEGIES[name](df)
        positions[name] = entries_exits_to_position(e.values, x.values)

    # build target position: pick strategy based on regime
    target = np.zeros(df.shape, dtype=float)
    for r_name, s_name in best_map.items():
        if s_name not in positions:
            continue
        mask = (regime == r_name).values[:, None]
        target = np.where(mask, positions[s_name], target)

    # convert target → entries/exits
    prev = np.roll(target, 1, axis=0)
    prev[0] = 0
    combo_e = ((target == 1) & (prev == 0))
    combo_x = ((target == 0) & (prev == 1))

    pf = vbt.Portfolio.from_signals(
        df,
        pd.DataFrame(combo_e, index=df.index, columns=df.columns),
        pd.DataFrame(combo_x, index=df.index, columns=df.columns),
        init_cash=10000, fees=0.006, freq='1D',
    )

    combo_ret = flatten(pf.total_return() * 100)
    combo_sharpe = flatten(pf.sharpe_ratio())
    bh_ret = flatten((df.iloc[-1] / df.iloc[0] - 1) * 100)

    combo_df = pd.DataFrame({
        'Symbol': combo_ret.index,
        'Combo_Ret_%': combo_ret.values.round(2),
        'B&H_Ret_%': bh_ret.values.round(2),
        'Edge_%': (combo_ret.values - bh_ret.values).round(2),
        'Sharpe': [round(safe(x), 2) for x in combo_sharpe.values],
    })
    combo_df.to_csv('v2/backtest/results/combo_results.csv', index=False)
    print("🎯 COMBO RESULT:")
    print(combo_df.to_string(index=False))
    print()
    print(f"📊 Avg Combo: {combo_df['Combo_Ret_%'].mean():+.2f}%")
    print(f"📊 Avg B&H:   {combo_df['B&H_Ret_%'].mean():+.2f}%")
    print(f"🎯 Beat B&H:  {(combo_df['Edge_%'] > 0).sum()}/{len(combo_df)}")


if __name__ == "__main__":
    run()
