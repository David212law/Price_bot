# Research data quality and refresh

## Raw-data preservation
Raw recovered files remain immutable. Refresh jobs write normalized copies under `recovered_data_normalized/` and upload quality reports as workflow artifacts. Wallex's older daily `data/wallex_*.json` files are not modified.

## Wallex BTC candles
The refresh job pulls public Wallex UDF 1h BTCUSDT candles in bounded time chunks, validates OHLCV envelopes, removes duplicate timestamps, and resamples to 4h only when all four hourly bars are present. It records gaps and incomplete buckets instead of fabricating candles. The latest verified refresh produced 19,447 unique hourly rows and 4,859 complete 4h bars, with no failed API chunks. The derived 4h series contained three gaps longer than 6h; no interpolation was applied.

## Funding history
The funding audit normalizes exchange-specific schemas to `{t, rate}` in memory and writes normalized copies separately. KuCoin's `timepoint/fundingRate` fields are mapped to `t/rate`. Hyperliquid BTC funding history was refreshed to fill large missing intervals; raw data remains unchanged. A second refresh job attempts to update the trailing records for Aster, KuCoin and Hyperliquid using public endpoints. Refresh failures are recorded rather than silently treated as fresh data.

## Scope of current tests
- Candle smoke test: 335 candle strategies, 4 venues, parameter grids executed; this checks runtime compatibility, not profitability.
- Funding audit: 6 funding strategies and 72 parameter variants across Aster, Hyperliquid and KuCoin; gross funding returns are screened on chronological train/holdout periods.
- Funding results are not live-eligible until strategy entry/exit events are exposed and trading fees, spread, slippage, funding settlement, and venue-specific execution costs are modeled.
- Regime-based candidate selection currently uses Aster, Hyperliquid and KuCoin only. Wallex remains excluded from that selection until side-aware spot-only strategy adapters are implemented.
