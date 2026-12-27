# Paper market universe and cost policy

## Market universe

For each CCXT venue, the paper runner selects:
- BTC (or XBT) as the mandatory anchor market when available.
- Up to two additional active markets with the highest reported 24-hour quote volume.
- Only USDT/USDC quote markets are eligible.
- KuCoin is spot-only; Aster and Hyperliquid are linear perpetual-only.
- Stablecoin bases, inverse contracts and inactive markets are excluded.

The default cap is three assets per CCXT venue and can be changed with `PAPER_MAX_ASSETS_PER_EXCHANGE` (1–10). Wallex remains on its current BTCTMN 4-hour data feed; it is not yet a multi-asset connector.

## Costs

- Taker fee uses CCXT market metadata first, then CCXT exchange-level taker metadata.
- If neither is available, the runner uses a clearly reported 6 bps per-side proxy.
- Wallex uses a 6 bps per-side proxy unless `WALLEX_TAKER_FEE_RATE` is supplied.
- Slippage remains a conservative configurable proxy, default 2 bps per side.
- Perpetual markets are rejected if complete funding history is unavailable. Recovered BTC funding is applied only to BTC/USDT; other contracts must provide their own public funding history.
- Every market report records the selected fee source and rate.

## Interpretation

The universe is a bounded liquid-market sample, not every listed asset. Each venue/asset is researched independently; a profitable result on one symbol does not validate another. The runner remains PAPER-only and does not send exchange orders.
