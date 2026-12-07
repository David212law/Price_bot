# Multi-asset regime strategy discovery — rebuild specification

## Why this branch exists

The previous exclusive BTC runner is not the requested discovery system. It restricted candle loading to BTC/XBT 4h, chose one training winner per regime, omitted funding strategies from the selector, and only accumulated rolling OOS evidence for variants that had already won a fold. That last design can label a final candidate as having insufficient rolling evidence even when the candidate was never independently tested in earlier folds.

This branch replaces that workflow in stages. Production/default branch and live order paths remain untouched.

## Universe requirements

1. Discover every valid OHLCV file under recovered_data/ and recovered_data_normalized/ for all four venues and all available timeframes.
2. Discover Wallex daily TMN and USDT series in data/wallex_tmn_all.json and data/wallex_usdt_all.json. Do not silently treat daily observations as 4h candles. Only derive intraday bars from actual intraday source data; never interpolate missing price paths.
3. Preserve raw files. Normalized/cleaned data must be written to a separate research directory.
4. Record per-file symbol, venue, timeframe, source, start/end, rows, duplicate timestamps, invalid OHLCV rows, gap counts and quality flags. Quality failures must quarantine only the affected series, not hide the rest of the universe.

## Strategy discovery

- Enumerate the complete registry, including every candle strategy and every funding strategy and every declared parameter combination.
- Candle strategies are evaluated only on compatible OHLCV series. Funding strategies are evaluated only on actual timestamped funding records, with funding cashflows and exposure modeled explicitly. Do not pass funding strategies through the candle adapter.
- Every candidate is evaluated separately in each causal regime. Regime labels use closed-bar information only and are calculated independently for each symbol/timeframe.
- Save candidate-level diagnostics, including execution errors, no-signal cases, trade count, net return, drawdown, profit factor, expectancy, cost sensitivity and data coverage.

## Correct validation design

Use chronological, non-overlapping rolling OOS windows plus an untouched final holdout:
- Fold 1: train through 50%, test 50–65%.
- Fold 2: train through 65%, test 65–80%.
- Fold 3: train through 80%, test 80–90%.
- Final holdout: 90–100%, untouched until the ensemble has been selected using training and rolling OOS only.

Crucial correction: each exact strategy/parameter candidate must be independently evaluated in every applicable OOS window, regardless of whether it was the winner in that fold's training period. Candidate selection and portfolio assembly must not depend on the final holdout. This prevents the previous winner-only evidence accounting defect.

## Ensemble construction

- Keep multiple strategies per regime when each has independent evidence.
- Deduplicate near-identical variants and measure return/signal correlation and trade overlap.
- Select a diversified set using rolling OOS evidence only; do not reward several strategies for duplicating the same trade.
- Apply conflict resolution, one-regime-at-a-time routing, per-symbol position constraints, venue and portfolio exposure caps, and deterministic priority rules.
- Crisis and transition states remain cash by default until separately validated.
- Funding strategies form a separate funding sleeve and may join the same portfolio only after funding-specific OOS tests and cross-sleeve risk accounting.

## Portfolio and paper execution

Use VectorBT or another suitable specialist portfolio engine for portfolio accounting. Include exchange fee schedules, spread, slippage, funding settlements, stop/exit behavior, position sizing, cash sharing, concurrency and portfolio drawdown. Assumptions must be visible in reports and stress-tested.

Only an ensemble that passes all pre-registered gates on rolling OOS and the untouched final holdout can be written to a PAPER_ONLY configuration. No real orders, private exchange credentials, or production activation are permitted in this branch.

## Acceptance criteria

The rebuild is not complete merely because a workflow is green. It is complete only when:
1. the universe catalog proves which series were included, excluded and why;
2. all registered strategy/parameter combinations have an auditable status;
3. the same exact candidates have independent OOS results across all eligible folds;
4. multiple complementary candidates per regime are retained where evidence supports them;
5. the combined multi-asset portfolio passes OOS, final holdout and stressed-cost checks;
6. live paper routing matches backtest routing and invariants;
7. artifacts and reproducible configuration are published on this research branch.

A negative result is valid and must be reported honestly. Gates are not weakened to force activation. Profitability is not guaranteed by regime specialization or ensemble construction.


## Shared-cash portfolio gate

After candle and funding discovery, the research workflow freezes candidates selected
from rolling OOS and evaluates them together in a separate shared-cash portfolio
simulation. It enforces one position per underlying asset across venues/timeframes,
at most five concurrent positions, at most two per venue, 10% margin per entry,
and 50% gross exposure. Candle positions use 1x; funding positions retain their
strategy-declared leverage, with margin reduced so leveraged gross exposure stays
inside the same portfolio cap. Wallex is long-only. Funding positions include
matched price PnL and settlement cashflows; entry/exit cost treatment is split at
fold and holdout boundaries.

The combined portfolio must pass both rolling-OOS and untouched final-holdout gates.
The final holdout requires at least 20 closed trades, positive net return at base
and 3x stressed costs, drawdown below 15%, and 3x profit factor of at least 1.05.
Rolling OOS requires at least 30 closed trades, positive return at base and 3x
stress, drawdown below 20%, and trades across at least three assets and two venues.
The final holdout must also span at least three assets and two venues, with no
single asset contributing over 60% or venue over 75% of positive PnL at either
cost level. A missing candidate set is a valid cash/reject
outcome, not a workflow failure. A passing historical gate still does not authorize
live orders; forward paper and live/backtest parity remain mandatory.

The generated `paper_ensemble_candidate.json` is a research artifact only:
`activation_authorized` remains false. It is not connected to the existing live
paper bot or any Bale agent workflow.
