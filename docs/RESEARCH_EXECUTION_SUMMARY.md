# Research execution summary — 2026-12-07

## Scope and safety
All changes and normalized data are on `research/engine-compatibility-2026-12-03`. The default branch and Production trading code were not changed. Raw historical files were preserved. No authenticated order endpoints or real orders were used.

## Candle strategy execution
- 335 recovered candle strategies were executed across Aster, Hyperliquid, KuCoin and Wallex.
- 1,340 strategy/venue checks; 1,828 parameter executions; 41,539 outputs; 207 empty results; 0 execution errors.
- The smoke test uses the most recent 1,000 valid 4h candles per venue. This proves execution compatibility, not profitability.

## Historical candle strategy selection
- The regime research runner uses Aster, Hyperliquid and KuCoin; Wallex is excluded from ranking until legacy strategy outputs expose side and position lifecycle, because Wallex is spot long-only.
- TRANSITION regime bars are excluded from ranking and allocation.
- Selection requires at least 20 holdout trades and positive net return under 3x cost stress.
- Latest run produced zero eligible allocations. Correct system behavior is cash/no-trade, not forcing a weak candidate.
- Legacy outputs expose exit timestamps and returns only. Regime attribution is based on exit candle; metrics are closed-trade sequence metrics, not mark-to-market portfolio equity. This remains a limitation.

## Funding strategy audit and data refresh
- All 6 funding strategies and 72 parameter variants were executed across Aster, Hyperliquid and KuCoin; 0 execution errors.
- Latest funding data was refreshed to 2026-12-07 16:00 UTC in normalized copies:
  - Aster: 2,296 records, 0 invalid, 0 duplicates, no gaps over 12h.
  - Hyperliquid: 18,500 records, 0 invalid, 0 duplicates, no gaps over 12h; maximum remaining interval gap about 2h.
  - KuCoin: 3,395 records, 0 invalid, 0 duplicates, no gaps over 12h.
- Gross out-of-sample funding screens showed positive candidates (for example Hyperliquid M31_MOMENTUM variant 1 about +14.87% on holdout), but these are pre-execution-cost results. Funding functions do not expose position events/turnover, so no funding strategy is live-eligible yet.

## Wallex historical data
- Downloaded 19,447 valid hourly BTCUSDT rows and derived 4,859 complete 4h bars.
- 40 duplicate rows were removed; four incomplete 4h buckets were excluded; three 4h gaps longer than 6h remain and are reported, not interpolated.
- No API chunk failed. Derived files are stored under `recovered_data_normalized/wallex/`; original `data/wallex_*.json` files were not changed.

## Live four-venue paper monitor
- Verified fresh closed-candle data from all four venues in one run: Aster 239 bars, Hyperliquid 239, KuCoin 240, Wallex 239.
- Bale report delivered successfully.
- No new signals/trades were generated in that run.
- Live monitor currently uses only 3 baseline strategies (EMA, RSI, Donchian), not the full recovered library. It is a one-symbol BTC prototype and paper-only.

## Remaining promotion gates
1. Add entry timestamp, side, exit event and position lifecycle to strategy outputs through a tested adapter.
2. Build portfolio-level overlapping-position, capital, mark-to-market, funding-duration and venue-specific fee/slippage accounting.
3. Run rolling walk-forward and larger multi-symbol holdouts; only promote candidates that pass net-cost and regime-transition gates.
4. Keep paper mode until all gates pass.

## Automation boundary
The 15-minute live schedule is defined in the workflow but GitHub scheduled workflows only run from the default branch. It is not active while the workflow remains only on this research branch. Activating it requires explicit approval to merge/release; Production was left untouched.

## Final BTC 4h walk-forward and paper monitor — 2026-12-07 16:58 UTC
- Full pipeline succeeded: public candle refresh, ruptures regime detection, all 335 candle strategies, Optuna allocation, VectorBT OOS portfolio simulation, paper monitor and Bale delivery.
- Normalized BTC 4h rows: Aster 5,246; Hyperliquid 4,864; KuCoin Futures 6,787; Wallex 4,859. Raw source files remain unchanged.
- Walk-forward windows: 50–65%, 65–80%, 80–90%; untouched final 10% holdout.
- Final holdout event counts: Aster 25, Hyperliquid 11, KuCoin 11, Wallex 15. No strategy passed all rolling OOS, final holdout and 3x cost gates; portfolio gate false for all four venues.
- `research-live-config.json` contains no eligible strategies. This is intentional: no live paper positions are opened when the evidence is not robust.
- The four-venue paper monitor then received fresh 4h data from all venues, reported zero eligible strategies and zero positions, and delivered the report to Bale.
- A follow-up run with downsampled PELT structural-break detection and unbuffered progress logging is queued/running; it does not relax the performance gates.

## Run references
- Completed end-to-end BTC 4h walk-forward + paper monitor: https://github.com/David212law/Price_bot/actions/runs/47871505012
- Optimized follow-up using downsampled PELT: https://github.com/David212law/Price_bot/actions/runs/47872634966
- Funding event lifecycle validation: https://github.com/David212law/Price_bot/actions/runs/47870942989
- Four-venue candle strategy event validation: https://github.com/David212law/Price_bot/actions/runs/47866998625
