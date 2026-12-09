# Research Toolchain Simplification Audit

Date: 2026-12-09
Repository: David212law/Price_bot
Scope: research/regime-discovery-multiasset-2026-12-07 only
Audited head: 4662076126f346f332cb9e210a9717afe8f33899

## Safety boundaries

- No changes to `main`, production configuration, raw market data, Bale/agent workflows, or the existing paper/live bot.
- No live orders. Research and paper-only validation remain separate.
- No deletion is justified by file count alone; every retirement requires a call-site/workflow check and a replacement test.

## Current active discovery path

The active multi-asset workflow runs this sequence:

1. Python environment and strategy-library compilation.
2. Catalog and invariant tests.
3. Wallex 4h refresh and Aster/Hyperliquid daily refresh.
4. Research-universe catalog build.
5. Candle-regime candidate discovery.
6. Funding candidate discovery.
7. Shared-cash multi-asset portfolio validation.
8. Artifact publication.

Core module dependencies observed:

- `multi_asset_regime_discovery.py` imports `exclusive_regime_portfolio` and `candidate_validation`.
- `funding_regime_discovery.py` imports `exclusive_regime_portfolio`, `multi_asset_regime_discovery`, and `candidate_validation`.
- `combined_portfolio_validation.py` consumes the candle/funding candidate libraries and reuses the portfolio base logic.
- `exclusive_regime_portfolio.py` delegates regime labels to the shared `regime_classifier.py`.
- `build_research_universe.py` is the catalog builder.
- `refresh_daily_exchange_data.py` uses CCXT for supported exchange OHLCV refresh.
- `refresh_wallex_universe.py` uses Wallex's HTTP API directly; this is a venue-specific adapter, not proof of a duplicate CCXT adapter.

## Tool and code disposition

| Component | Current role | Decision | Reason |
|---|---|---|---|
| GitHub Actions | Orchestration, isolated jobs, artifacts | KEEP as orchestrator | Already performs the long-running work in hosted runners. |
| CCXT | Supported exchange market/data adapter | KEEP; expand only after capability checks | Avoids maintaining exchange-specific adapters where CCXT supports the required market and history. |
| Wallex HTTP adapter | Wallex universe OHLCV refresh | KEEP for now | Must verify CCXT market/history support and parity before replacing it. |
| NumPy / pandas | Array, time-series and tabular data layer | KEEP | Foundational data processing dependencies. |
| VectorBT | Portfolio calculations and export analysis | KEEP as a specialist engine | Already used in the existing research stack; do not pretend it replaces funding, regime-transition and shared-cash accounting by itself. |
| Candidate validation | Exact-variant rolling OOS evaluation and diverse selection | KEEP | Safety-critical selection logic with dedicated tests. |
| Shared regime classifier | Causal regime labels | KEEP | Shared by the core discovery path; replacing it risks inconsistent regime semantics. |
| Combined portfolio simulator | Multi-asset shared-cash, venue/asset caps, funding and stress-cost accounting | KEEP pending independent validation | This is domain-specific portfolio glue not safely delegated to a generic single-series backtester without parity tests. |
| `vectorbt_integration.py` | Small BTC EMA engine smoke test | RETIRE candidate, not yet removed | It is a demonstration/smoke test, not evaluation of the recovered strategy library. Its workflow is scoped to the older engine-compatibility branch. |
| `vectorbt_strategy_adapter.py` | Return-only analysis of normalized historical exports | ISOLATE / REVIEW | Its own report states it is not fill-level execution and adds no fees/slippage; it must not be treated as strategy validation or mixed with the core OOS gate. |
| `walkforward_portfolio_runner.py` | Separate legacy research runner using VectorBT/Optuna/ruptures | ISOLATE; no changes | Separate workflow and behavior; needs branch/workflow and Bale impact review before any retirement. |
| `regime_paper_runner.py` / `live_paper_bot.py` | Existing paper workflow / bot integration | PROTECTED | Explicitly out of scope; no edits or activation. |

## Confirmed duplication and complexity

- The repository contains multiple research execution paths: the current multi-asset discovery path, an older exclusive-regime path, a separate walk-forward optimizer, and return-export analytics.
- The active multi-asset workflow already reuses the shared classifier and candidate-validation module; those should remain shared rather than copied into new runners.
- The two VectorBT scripts have different input semantics: one is a synthetic BTC EMA smoke test; the other analyzes precomputed return-only exports. They are not interchangeable with the active multi-asset event-based OOS pipeline.
- The current active workflow installs NumPy, pandas, VectorBT and CCXT. All four have an identifiable role in the current research stack; removing dependencies blindly would be counterproductive.
- The repository tree contains 35 Python files under `scripts/research/`, including tests. This is not 35 production modules.

## Safe simplification sequence

### Phase A — completed audit
Map active workflow steps, module imports, outputs and tool roles. Preserve protected paths.

### Phase B — next
1. Establish one canonical data-refresh entry point while retaining venue-specific adapters underneath.
2. Establish one canonical strategy-validation contract and prohibit return-only exports from satisfying OOS gates.
3. Keep the active discovery pipeline as the sole source of candidate libraries for the combined portfolio gate.
4. Mark old runners as legacy and verify their workflow branch filters before any retirement.
5. Compare VectorBT outputs against the current event-based evaluator on identical fixtures before shifting any calculations.

### Phase C — only after parity tests
Retire redundant scripts/workflow steps, reduce duplicate dependency installation, and run all affected tests plus the full research workflow.

## Acceptance gates

- No lookahead; only closed candles.
- Exact candidate variants validated on rolling OOS and untouched final holdout.
- Fees, spread, slippage and funding included.
- Shared cash, one active regime strategy set per asset, venue/asset caps and exposure caps enforced.
- Positive net returns at base and stressed costs, acceptable drawdown and adequate trade/asset/venue breadth.
- Existing portfolio gate remains fail-closed. No threshold weakening to manufacture a pass.
- A simplification is accepted only if tests and the full workflow pass and the resulting report is at least as conservative as before.

## Changes made by this audit

- Added this audit document.
- Replaced the duplicate asset-symbol suffix parsing in `combined_portfolio_validation.py` with the shared `canonical_base()` function from `multi_asset_regime_discovery.py`.
- Added regression assertions for `BTCUSDCM` and `ETHUSDTP` aliases.
- No data, workflows, Bale integration, paper bot, or production configuration was changed.
- No strategy has been promoted or activated.

The full workflow run for the code change is still in progress. Therefore this consolidation is implemented but not yet accepted as complete until the updated test suite and end-to-end workflow finish successfully.
