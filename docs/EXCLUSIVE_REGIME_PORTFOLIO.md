# Exclusive regime portfolio engine

This research workflow replaces parallel per-regime strategy sleeves with an exclusive router.

## Invariants
- A venue has one active regime label at each closed 4h bar. The shared causal classifier uses 20-bar momentum, the recovered Wilder-style ADX(14) indicator, 20/60-bar moving-average direction, and rolling volatility. Live and backtest call the same classifier module.
- Trend labels require ADX >= 20, a 20-bar return of at least +/-1.5%, and aligned 20/60-bar averages. TRANSITION and CRISIS_VOL are cash states; no new entry is allowed.
- Exactly one strategy variant is selected for each eligible regime.
- A venue may hold at most one paper position at a time.
- A position is closed at the last bar before a regime transition; the next regime may only enter after the prior position is closed.
- The strategy receives all historical candles up to the test endpoint for indicator warm-up, but only entries inside the OOS window are scored.
- VectorBT performs portfolio accounting. Recovered strategy functions remain the signal source.
- A portfolio-level 2% stop and 4% take-profit apply consistently in backtest and paper monitoring. If both are touched in one candle, the stop is assumed first.
- Every candidate is evaluated net of per-venue fee assumptions, spread, slippage and historical funding. A 3x cost stress is mandatory.

## Selection and promotion
A single winner is chosen per regime using training data only. It must meet the training trade-count, positive net-return, profit-factor and drawdown checks. The exact strategy/parameter variant must then pass rolling OOS and untouched final-holdout checks at both 1x and 3x costs. The combined final portfolio must also pass its net return and drawdown gate.

The report includes a candidate-level rejection ledger (strategy_diagnostics.csv) and executed portfolio trades (portfolio_trades.csv). No gate is weakened merely to create a non-empty live configuration.

## Cost and data limitations
Fee values are conservative assumptions, not account-specific verified fee quotes; actual exchange tier, maker/taker status, funding and realized slippage must be confirmed before any live order capability is considered. Funding settlements are aligned to the nearest 4h candle for the research simulation. This is paper-only and BTC-only; it does not prove multi-asset robustness or guarantee profitability.

## Safety boundary
The live monitor is public-data paper-only. It has no authenticated order placement. The workflow and generated configuration remain on the research branch; production activation requires a separate explicit release decision.
