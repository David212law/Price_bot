# Regime-specific strategy ensemble policy

The automated paper engine now selects a **portfolio ensemble** for each market regime rather than one standalone strategy.

## Selection rules

1. Each candidate strategy is scored on the chronological training segment only.
2. Every member must independently pass the existing train and untouched holdout gates after fees, slippage and applicable funding.
3. A regime needs at least two eligible members from different strategy families; the maximum is three.
4. Strategy families are kept distinct inside one regime (trend, mean reversion, momentum, volatility, volume, funding or exotic).
5. Highly overlapping entry signals are rejected. Candidate overlap is measured on entry-candle indices; the maximum permitted overlap ratio is 70%.
6. The combined portfolio is built from non-overlapping trades and must pass the train and holdout gates again.
7. A strategy name cannot be allocated to more than one regime in the same market run.
8. If fewer than two independent members pass, that regime remains inactive. The engine does not silently fall back to a single strategy.

## Paper execution

- The ensemble is a strategy portfolio, not a simultaneous multi-position order router.
- Candidate trades are ranked by training score when entry times collide.
- Only one paper position may be open at a time across the selected regime portfolios; overlapping trades are skipped.
- The configured paper exposure is applied to each accepted trade after net costs.
- The report records each executed member, family, score, gross/net return, fees, slippage, funding and simulated PnL.

## Limits

- This change does not enable live trading.
- Current data acquisition remains one BTC market per configured venue; it does not yet establish multi-asset coverage.
- Exchange-specific fee schedules, market depth and realistic order-book slippage still need venue-level validation.
- A positive historical holdout is not a guarantee of future profitability. Every asset/venue combination needs its own validation.
