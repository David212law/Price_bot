# Regime-aware research and paper simulation

The research-branch workflow evaluates the recovered candle strategy registry on
Aster, Hyperliquid and KuCoin BTC 4h history. It uses a chronological 70/30 split,
ranks strategy variants per regime on the first 70%, and tests selected variants
on the final 30%. Families are diversified and only positive out-of-sample
candidates are emitted as historical paper allocations.

Cost model: taker fee 0.06% per side; round-trip spread 2 bps; slippage 3 bps;
funding carry 1 bp per 8h. All can be overridden with workflow environment
variables. Cost stress scenarios are 1x, 1.5x, 2x and 3x.

Strategies exposing fee_multiplier are called with zero internal fee and receive
the configured fee explicitly. Legacy strategies retain their internal fee;
the runner adds spread, slippage and funding overlays, avoiding automatic
double-counting.

For Bale notifications, add repository Actions secrets named
BALE_BOT_TOKEN and BALE_CHAT_ID. The token and chat ID are never committed.

Safety: paper-only, no exchange order API or trading credentials. This is a
historical OOS trade-return simulation, not live order-book execution. Wallex's original daily OHLCV dataset had zero-volume, gap and close-mismatch anomalies. A separate public-API refresh now provides normalized 1h and complete-bucket 4h BTCUSDT candles, and all 335 candle strategies passed the execution smoke test on that dataset. Wallex is still excluded from regime performance ranking because the legacy strategy outputs do not expose position side/lifecycle and Wallex is spot long-only; it must not be evaluated with short-capable strategies until that adapter is corrected.


Automation note: push-triggered runs work on this research branch. GitHub only starts scheduled workflows from the repository default branch; because the default/production branch is intentionally untouched, the 4-hour schedule will not become active until this workflow is reviewed and merged into the default branch. Manual dispatch and research-branch push runs remain available meanwhile.


## Evidence gates and interpretation

- TRANSITION bars are excluded from both training rankings and holdout allocations; the runner stays in cash while a regime change is awaiting confirmation.
- A candidate must have at least 8 closed trades in training and at least 20 closed trades in the holdout, and must remain net-positive after a 3x cost-stress scenario. If no candidate qualifies, the correct output is cash/no allocation.
- Reports include win rate, profit factor, expectancy, cumulative trade-return result, drawdown over the sequence of closed trades, and an unannualized return/volatility ratio. A zero-variance sample is assigned a ratio of zero rather than an artificial infinite score.
- Important limitation: recovered strategy functions currently expose only exit timestamp and net return, not entry timestamp or the complete position lifecycle. Regime attribution therefore uses the exit candle; it is provisional, not a fully regime-aware trade lifecycle. Metrics are based on closed-trade returns, not mark-to-market portfolio equity, and do not yet model overlapping positions, capital contention, liquidation, or exact funding duration.
- The 70/30 chronological split is a first screen, not a final robustness proof. Before any live strategy promotion, require rolling walk-forward folds, a larger holdout trade sample, cross-venue validation, and cost stress using verified venue-specific fee/funding data.
