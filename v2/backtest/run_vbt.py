"""V2 Backtest — Multi-market + v1 strategies + regime-aware."""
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


def safe(v):
    if pd.isna(v) or np.isinf(v):
        return 0.0
    return float(v)


def load_market(filepath, suffix):
    if not Path(filepath).exists():
        return None
    with open(filepath) as f:
        raw = json.load(f)
    priority = ['BTC', 'ETH', 'BNB', 'SOL', 'XRP', 'ADA', 'DOGE']
    data = {}
    for sym in priority:
        key = f"{sym}{suffix}" if suffix else f"{sym}-USD"
        if key in raw:
            v = raw[key]
            prices = ([float(x) for _, x in sorted(v.items())]
                      if isinstance(v, dict) else [float(x) for x in v])
            if len(prices) >= 400:
                data[sym] = prices[-500:]
    return pd.DataFrame(data).ffill().bfill() if data else None


def test_market(name, df):
    print(f"\n{'='*60}")
    print(f"📊 Market: {name} | {len(df.columns)} symbols, {len(df)} days")
    print(f"{'='*60}")

    regime = detect_regimes(df)
    print(f"   Regime: {regime.value_counts().to_dict()}")

    results = []
    for strat_name, sig_fn in STRATEGIES.items():
        try:
            entries, exits = sig_fn(df)
            n_entries = int(entries.sum().sum())
            if n_entries == 0:
                print(f"  ⚠️ {strat_name}: 0 entries")
                continue
        except Exception as e:
            print(f"  ❌ {strat_name}: {e}")
            continue

        # Run full strategy (all days)
        try:
            pf_full = vbt.Portfolio.from_signals(
                df, entries, exits, init_cash=10000, fees=0.006, freq='1D'
            )
            ret_df = pf_full.returns()
        except Exception:
            continue

        # Measure returns per regime
        for r in ['BULL', 'BEAR', 'RANGE']:
            mask = (regime == r).values
            if mask.sum() < 20:
                continue

            regime_rets = ret_df.values[mask]
            trading = (regime_rets != 0).any(axis=0)
            if not trading.any():
                continue

            sub = regime_rets[:, trading]
            mean_per = sub.mean(axis=0)
            std_per = sub.std(axis=0)
            sharpe_arr = np.where(std_per > 1e-10,
                                   mean_per / std_per * np.sqrt(365), 0.0)
            total_per = (np.prod(1 + sub, axis=0) - 1) * 100

            results.append({
                'market': name,
                'strategy': strat_name,
                'regime': r,
                'sharpe': float(np.mean(sharpe_arr)),
                'return_pct': float(np.mean(total_per)),
                'regime_days': int(mask.sum()),
                'symbols_traded': int(trading.sum()),
            })

    return results


def run():
    os.makedirs('v2/backtest/results', exist_ok=True)

    markets = {
        'TMN':    load_market('data/wallex_tmn_all.json', 'TMN'),
        'USDT':   load_market('data/wallex_usdt_all.json', 'USDT'),
        'GLOBAL': load_market('data/crypto_5y_usd.json', ''),
    }

    all_results = []
    for name, df in markets.items():
        if df is None:
            print(f"⚠️ {name}: no data")
            continue
        all_results.extend(test_market(name, df))

    if not all_results:
        return

    results_df = pd.DataFrame(all_results)
    results_df = results_df.sort_values(['market', 'regime', 'sharpe'],
                                          ascending=[True, True, False])
    results_df.to_csv('v2/backtest/results/per_regime.csv', index=False)

    best = results_df.groupby(['market', 'regime']).head(1).reset_index(drop=True)
    best.to_csv('v2/backtest/results/best_per_regime.csv', index=False)

    print(f"\n{'='*60}")
    print("🏆 Best strategy per (market, regime)")
    print(f"{'='*60}")
    print(best[['market', 'regime', 'strategy', 'sharpe', 'return_pct',
                'regime_days', 'symbols_traded']].to_string(index=False))

    print(f"\n📊 Total strategies: {len(STRATEGIES)}")
    print(f"📊 Total results: {len(results_df)}")
    print(f"📊 Strategies with Sharpe > 0.5: {(results_df['sharpe'] > 0.5).sum()}")


if __name__ == "__main__":
    run()
