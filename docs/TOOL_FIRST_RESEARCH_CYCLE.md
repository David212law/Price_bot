# Tool-first research and paper execution cycle

## Operating principle
Specialist packages and public exchange APIs perform the research, market-data retrieval, optimization and portfolio simulation. Custom Python is limited to adapters that normalize schemas, expose strategy events, coordinate tools and persist the paper ledger. No real exchange order endpoint is called.

## Specialist tools
- CCXT: public Aster and Hyperliquid perpetual OHLCV and market discovery.
- Official KuCoin Futures public Kline API: XBTUSDTM 4h candles, 240-minute granularity.
- Wallex public UDF history: 1h candles, with only complete 4h buckets derived.
- VectorBT: signal-based portfolio backtesting, per-sleeve equity and execution costs.
- Optuna: training-only allocation weights for candidate strategies within each regime.
- ruptures PELT: structural-break detection on training data; test/live regimes use causal two-bar confirmation.
- Bale Bot API: research and paper execution summaries.

## Data layout and preservation
- Original files in `recovered_data/` and `data/wallex_*.json` are immutable.
- Normalized exchange candles and funding records are written to `recovered_data_normalized/<venue>/`.
- Quality and refresh reports are uploaded as GitHub Actions artifacts.
- Candle validation removes invalid OHLCV rows and duplicate timestamps; gaps are reported, never interpolated.
- KuCoin live and historical BTC perpetual data use `XBTUSDTM`, not stale spot candles.

## Strategy event adapters
- 335 candle strategies preserve their legacy list interface while exposing entry timestamp, exit timestamp, side, entry/exit prices and current open-position state.
- The candle event audit validated 41,539 closed events and 792 open-position snapshots across four venues, with zero adapter errors.
- Six funding strategies and 72 parameter variants preserve their legacy daily-return dictionary while exposing funding entry/exit events and open-position state; the audit validated 8,530 closed events and 26 open-position snapshots. The funding event audit validated 8,530 closed events and 26 open snapshots across Aster, Hyperliquid and KuCoin.

## Candle portfolio research gates
- Current live-selection scope is BTC 4h on each venue (Wallex spot BTCUSDT; Aster, Hyperliquid and KuCoin perpetual BTC). Other recovered altcoin markets are preserved but not yet part of the live portfolio universe.
- Three expanding walk-forward validation windows: 50–65%, 65–80%, and 80–90%; the final 10% is an untouched holdout.
- Training candidates require at least 8 closed trades, positive net return, profit factor above 1 and drawdown below 40%.
- Candidate promotion requires at least 20 rolling OOS trades, positive net return and profit factor above 1.05; final holdout requires at least 5 closed trades and positive return under 1x and 3x cost stress.
- The combined final portfolio must also be positive at 1x and 3x cost stress, with 3x drawdown below 25%.
- Optuna allocates no more than 25% of capital to each active regime. Crisis-volatility and transition regimes receive no new allocation.
- Wallex is spot long-only; short signals are excluded.
- Costs: Aster/Hyperliquid/KuCoin perpetual fees assumed 0.06% per side; Wallex spot assumed 0.26% per side; 2 bps spread and 3 bps slippage round trip; actual historical funding rates are applied to derivative holding intervals. These are conservative research assumptions, not account-specific fee quotes.

## Funding strategy boundary
Funding event metadata is now available, but funding strategies are not included in the live candle portfolio. A live funding-carry strategy needs a spot/perpetual hedge, basis PnL, borrow availability and four-leg execution-cost validation. Until that is modeled and independently tested, funding strategies remain research-only.

## Live paper monitor
- Uses only the latest committed OOS-validated selection configuration.
- Reads fully closed 4h candles from Aster, Hyperliquid, KuCoin Futures and Wallex.
- Wallex cannot open shorts. Regime changes close strategy sleeves; TRANSITION receives no new entries.
- Virtual capital, open positions, closed trades and cash are persisted in `runtime-state/live-paper.json` on the research branch.
- Derivative paper positions reconcile public funding settlements from Aster, Hyperliquid and KuCoin Futures; if settlement history is unavailable beyond the expected interval, the report flags the issue and applies the documented conservative fallback proxy.
- Reports are sent to Bale. No real order placement or exchange trading credentials are used.

## Automation boundary
The 15-minute live schedule and 4-hour research schedule are prepared in workflow files. GitHub scheduled workflows only execute from the repository default branch. They are not active while these workflows exist only on the research branch. Enabling recurring schedules requires explicit approval to merge the scheduler workflows; the Production trading code remains separate and unchanged.
