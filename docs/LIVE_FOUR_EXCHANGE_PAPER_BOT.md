# Live Four-Exchange Paper Bot

## Purpose
This is a live-market-data shadow/paper runner. It fetches public BTC candles from Aster, Hyperliquid, KuCoin and Wallex, evaluates a small initial set of indicator strategies, and simulates positions. It does not import authenticated trading credentials and does not call any order-placement endpoint.

## Tools used
- CCXT for public market discovery and OHLCV retrieval on Aster and Hyperliquid.
- KuCoin spot BTC-USDT candles via the documented public REST kline endpoint (explicit time range, newest-first normalization).
- Wallex public Markets + UDF History endpoints for Wallex OHLCV. The historical refresh pipeline pulls 1h candles and resamples only complete 4h buckets into a separate normalized research directory; original `data/wallex_*.json` files are not changed.
- VectorBT indicators for moving averages and RSI.
- GitHub Actions for scheduled execution, reports and state cache.
- Bale Bot API for notifications.

## Initial signal adapters
The first live adapter runs EMA 20/50 crossover (exponential moving averages), RSI 14 reversal and 20-bar Donchian breakout on the latest fully closed 1h candle. KuCoin is monitored through its spot market and is therefore long-only in paper mode; Wallex is also long-only. These are operational baseline strategies, not a claim that they are the statistically best of the 335 recovered strategies. The historical regime runner remains separate; its current input is historical candles and it has not yet been connected to live signal generation. Legacy strategy outputs expose exit timestamps and returns but not full entry/exit lifecycle, so regime attribution is provisional and must not be treated as portfolio-grade evidence. Expand the adapter only after strategy-specific signal/position semantics are validated.

Wallex is treated as spot and therefore opens long-only paper positions. The three derivatives venues can simulate long and short signals. One BTC market is monitored per exchange in this first safe rollout.

## Paper assumptions
- One independent virtual account per exchange; initial quote balances are placeholders, not actual deposits.
- Position margin is 10% of available cash.
- Stop loss 2.5%; take profit 5%.
- Default taker fee assumptions: 0.06% per side for derivatives and 0.26% for Wallex. These are configurable in source and must be replaced with verified account-tier fees before performance comparisons.
- Spread 2 bps and slippage 3 bps are charged round-trip in closed-trade PnL.
- Funding proxy is 1 bp per 8 hours on derivatives; it is not exchange-specific live funding and should be replaced with actual funding history/rates.
- Only completed 1h candles are evaluated. The workflow is scheduled every 15 minutes, but signals only change when a new hourly candle closes.

## State and reporting
The workflow restores and saves runtime-state/ using GitHub Actions cache. Cache is a convenience persistence layer, not a durable database; a production-grade long-running paper engine should use a dedicated database or state service with backups and transaction locking. Reports are uploaded as live-four-exchange-paper-report artifacts. Bale delivery requires BALE_BOT_TOKEN and BALE_CHAT_ID repository secrets.

## Safety and rollout limits
- No API keys for trading are required or read.
- No live order endpoints are called.
- The current bot is a one-symbol-per-exchange prototype, not yet a multi-asset portfolio engine. A verified connectivity run on 2026-12-07 received 239 fresh hourly candles from Aster, Hyperliquid and Wallex, and 240 from KuCoin; Bale delivery succeeded. No new closed-candle signal occurred in that run.
- It does not yet reconcile actual exchange funding, maker/taker tiers, market impact, partial fills, liquidation or venue-specific contract sizing.
- GitHub scheduled workflows only run when the workflow exists on the repository default branch. While this file remains on the research branch, pushes to that branch can trigger tests, but the 15-minute schedule will not become active until the workflow is reviewed and merged into the default branch.
- Do not use the resulting paper PnL as a live-trading recommendation.
- The historical selection pipeline now excludes TRANSITION regimes from ranking and allocation and requires at least eight holdout trades per candidate. It still uses closed-trade return sequences rather than mark-to-market portfolio equity; overlap, capital contention and exact funding duration remain limitations.
- KuCoin spot is intentionally long-only because the futures endpoint returned stale candles in connectivity tests. The latest connectivity run must confirm fresh spot candles before the venue is considered healthy.
- Wallex public UDF history has been confirmed in the official API reference, but GitHub runner connectivity has timed out. Wallex is not considered connected until a fresh, timestamp-validated candle response is received.
