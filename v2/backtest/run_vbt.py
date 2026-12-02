"""V2 Backtest — Multi-market + ruptures regime + v1 strategies."""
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
    """بارگذاری داده‌های یک بازار."""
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
    if not data:
        return None
    return pd.DataFrame(data).ffill().bfill()


def test_market(name, df):
    print(f"\n{'='*60}")
    print(f"📊 Market: {name} | {len(df.columns)} symbols, {len(df)} days")
    print(f"{'='*60}")

    # Regime detection
    regime = detect_regimes(df)
    print(f"   Regime distribution: {regime.value_counts().to_dict()}")

    # Test all strategies × regimes
    results = []
    for strat_name, sig_fn in STRATEGIES.items():
        try:
            entries, exits = sig_fn(df)
        except Exception as e:
            continue

        for r in ['BULL', 'BEAR', 'RANGE']:
            mask = (regime == r)
            if mask.sum() < 10:
                continue

            mask_2d = mask.values[:, None]
            filt_e = pd.DataFrame(entries.values & mask_2d, index=df.index, columns=df.columns)
            filt_x = pd.DataFrame(exits.values | ~mask_2d, index=df.index, columns=df.columns)

            if filt_e.sum().sum() == 0:
                continue

            try:
                pf = vbt.Portfolio.from_signals(df, filt_e, filt_x, init_cash=10000, fees=0.006, freq='1D')
                results.append({
                    'market': name,
                    'strategy': strat_name,
                    'regime': r,
                    'sharpe': safe(flatten(pf.sharpe_ratio()).mean()),
                    'return_pct': safe(flatten(pf.total_return() * 100).mean()),
                    'regime_days': int(mask.sum()),
                })
            except Exception:
                continue

    return results


def run():
    os.makedirs('v2/backtest/results', exist_ok=True)

    # ─── ۳ بازار ───
    markets = {
        'TMN':    load_market('data/wallex_tmn_all.json', 'TMN'),
        'USDT':   load_market('data/wallex_usdt_all.json', 'USDT'),
        'GLOBAL': load_market('data/crypto_5y_usd.json', ''),
    }

    all_results = []
    for name, df in markets.items():
        if df is None:
            print(f"⚠️ {name}: no data, skipping")
            continue
        results = test_market(name, df)
        all_results.extend(results)

    if not all_results:
        print("❌ No results")
        return

    results_df = pd.DataFrame(all_results)
    results_df = results_df.sort_values(['market', 'regime', 'sharpe'],
                                          ascending=[True, True, False])
    results_df.to_csv('v2/backtest/results/per_regime.csv', index=False)

    # ─── بهترین در هر (market, regime) ───
    best = results_df.groupby(['market', 'regime']).head(1).reset_index(drop=True)
    best.to_csv('v2/backtest/results/best_per_regime.csv', index=False)

    print(f"\n{'='*60}")
    print("🏆 Best strategy per (market, regime)")
    print(f"{'='*60}")
    print(best[['market', 'regime', 'strategy', 'sharpe', 'return_pct']].to_string(index=False))

    print(f"\n📊 Total strategies tested: {len(STRATEGIES)}")
    print(f"📊 Total (market × regime × strategy) combos: {len(results_df)}")


if __name__ == "__main__":
    run()
