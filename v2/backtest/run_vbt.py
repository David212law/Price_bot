"""V2 Backtest — core (vectorbt) + v1 (direct) در یک جدول."""
import json
import os
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import vectorbt as vbt

sys.path.insert(0, str(Path(__file__).parent))
from regime_detector import detect_regimes
from strategies_bank import STRATEGIES as CORE_STRATEGIES
from v1_runner import run_v1_on_market, trades_to_stats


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


def test_core_strategies(df, regime, market):
    """تست core strategies (vectorbt)."""
    results = []
    for strat_name, sig_fn in CORE_STRATEGIES.items():
        try:
            entries, exits = sig_fn(df)
        except Exception:
            continue
        if entries.sum().sum() == 0:
            continue

        try:
            pf_full = vbt.Portfolio.from_signals(
                df, entries, exits, init_cash=10000, fees=0.006, freq='1D'
            )
            ret_df = pf_full.returns()
        except Exception:
            continue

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
                'market': market,
                'regime': r,
                'strategy': strat_name,
                'n_trades': int(trading.sum()),
                'win_rate': float((mean_per > 0).mean()),
                'avg_ret': float(mean_per.mean()),
                'sharpe': float(np.mean(sharpe_arr)),
                'return_pct': float(np.mean(total_per)),
                'source': 'vectorbt',
            })
    return results


def run():
    os.makedirs('v2/backtest/results', exist_ok=True)

    # Fee multipliers برای v1 (fee = 0.0006 * multiplier per side)
    markets_config = {
        'TMN':    ('data/wallex_tmn_all.json', 'TMN', 10.0),
        'USDT':   ('data/wallex_usdt_all.json', 'USDT', 4.33),
        'GLOBAL': ('data/crypto_5y_usd.json', '', 1.67),
    }

    all_core_results = []
    all_v1_trades = []

    for name, (path, suffix, fee_mult) in markets_config.items():
        df = load_market(path, suffix)
        if df is None:
            print(f"⚠️ {name}: no data")
            continue

        regime = detect_regimes(df)
        print(f"\n{'='*60}")
        print(f"📊 Market: {name} | {len(df.columns)} symbols")
        print(f"   Regime: {regime.value_counts().to_dict()}")
        print(f"{'='*60}")

        # Core strategies (vectorbt)
        core = test_core_strategies(df, regime, name)
        all_core_results.extend(core)
        print(f"   Core strategies: {len(core)} results")

        # v1 strategies (direct)
        v1_trades = run_v1_on_market(df, regime, name, fee_multiplier=fee_mult)
        all_v1_trades.extend(v1_trades)
        print(f"   v1 trades: {len(v1_trades)}")

    # ─── Combine ───
    core_df = pd.DataFrame(all_core_results)
    if len(core_df) > 0:
        core_df['source'] = 'vectorbt'

    v1_stats = pd.DataFrame()
    if all_v1_trades:
        trades_df = pd.DataFrame(all_v1_trades)
        v1_stats = trades_to_stats(trades_df, min_trades=10)
        if len(v1_stats) > 0:
            v1_stats['source'] = 'v1'

    # Union
    combined = pd.concat([core_df, v1_stats], ignore_index=True)
    combined = combined.sort_values(['market', 'regime', 'sharpe'],
                                     ascending=[True, True, False])
    combined.to_csv('v2/backtest/results/all_strategies.csv', index=False)

    # ─── Best per (market, regime) ───
    best = combined.groupby(['market', 'regime']).head(1).reset_index(drop=True)
    best.to_csv('v2/backtest/results/best_per_regime.csv', index=False)

    print(f"\n{'='*60}")
    print("🏆 Best per (market, regime) — Combined")
    print(f"{'='*60}")
    print(best[['market', 'regime', 'strategy', 'sharpe', 'return_pct', 'source']].to_string(index=False))

    print(f"\n📊 Total core strategies tested: {len(CORE_STRATEGIES)}")
    print(f"📊 Total v1 strategies tested: {v1_stats['strategy'].nunique() if len(v1_stats) > 0 else 0}")
    print(f"📊 Total results: {len(combined)}")
    print(f"📊 Beat B&H (sharpe > 0.5): {(combined['sharpe'] > 0.5).sum()}")


if __name__ == "__main__":
    run()
