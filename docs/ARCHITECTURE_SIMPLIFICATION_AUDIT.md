# Price_bot — Simplicity-First Architecture Audit

**Audit date:** 2026-12-10  
**Implementation merge ref:** `main` at `5a0bea83031ea346974a97a105121f1e3d478715`  
**Scope:** Initial read-only audit plus implemented Phase B simplification (PR #17), merged 2026-12-10.

## Executive decision

Do not rebuild the trading/research engine from scratch and do not add another orchestrator. Keep the existing control center as the single user-facing coordinator and keep the existing automated paper workflow as the single research-to-paper path. Reduce duplication around that path, make the current state discoverable, and move experimental engines out of the default operational path unless they prove measurable value.

At the audit baseline the tree contained 6,301 entries, 6,146 files, and 239,824,899 bytes of tracked file content (228.71 MiB); 288 Python files and 19 workflow YAMLs were present. After PR #17, the current tree contains 6,295 entries, 6,139 files, and 83,407,866 bytes (79.54 MiB). The active workflow count is now 10 and the disabled/archive workflow count is 9. GitHub's repository storage figure can remain higher because removed blobs are deliberately preserved in Git history.

## Non-negotiable safety and ownership constraints

1. **Paper only:** no workflow in this simplification plan may submit live exchange orders, withdraw funds, or change account permissions.
2. **One Bale poller:** `.github/workflows/bale_chat.yml` remains the only workflow that polls Bale updates and persists the update offset.
3. **Send-only notifications:** reporting and watchdog workflows may send Bale messages but must not poll for updates.
4. **Independent repository agent:** do not edit, rename, delete, disable, or reconfigure the separately maintained agent workflow or its files. If its exact ownership boundary is unclear, treat it as protected.
5. **Preserve data and strategy history:** no bulk archive cleanup, dataset deletion, or strategy deletion as part of this phase.
6. **No automatic production-model change:** model shadow benchmarks remain read-only and do not change the default model.

## Current operational path

```text
Bale user
  -> bale_chat.yml (sole polling ingress)
  -> scripts/bale_gateway.py
  -> scripts/control_center.py
  -> allowlisted GitHub actions / repository reads
  -> automated_regime_paper.yml (scheduled every 4 hours at minute 17 UTC)
  -> scripts/research/automated_regime_paper.py
  -> paper artifacts
  -> trade_reporting_agent.yml (workflow_run + daily schedule)
  -> send-only Bale reporting

control_center_watchdog.yml
  -> observes allowlisted diagnostic and paper workflows
  -> bounded retry for failed diagnostics; monitor-only for paper workflow
```

The main paper engine is a substantial custom Python module (894 lines at the audited revision). It currently owns market selection, candle normalization, regime classification, strategy evaluation, ensemble selection, fee/funding/slippage accounting, paper replay, and report generation. This is a large responsibility surface, but it is also the only confirmed end-to-end regime-aware paper path in the active workflow set. Replacing it before an equivalent independent tool is integrated and validated would create a functional regression risk.

## Component decisions

| Component | Current role / evidence | Decision | Reason / next action |
|---|---|---|---|
| `bale_chat.yml` + `bale_gateway.py` | Sole Bale command ingress and update-offset persistence | **KEEP — protected** | Preserve the single-poller invariant. Do not add another polling workflow. |
| `control_center.py` + `control_center.yml` | AI orchestration, bounded repository tools, allowlisted workflow dispatch, report delivery | **KEEP — simplify later** | Keep as the only user-facing coordinator. Avoid adding another agent/orchestrator. |
| `automated_regime_paper.yml` + `automated_regime_paper.py` | Scheduled regime-aware research and paper replay; four venues declared in engine | **KEEP — core** | Current end-to-end path. Refactor only behind existing tests and output-compatibility checks. |
| `recovered_strategies/library/` | Strategy implementation/registry consumed by paper engine | **KEEP — core dependency** | Do not remove strategies based only on static counts. Evaluate by reproducible, market-specific OOS evidence. |
| `trade_reporting_agent.py` + workflow | Reads paper artifacts, deduplicates closed trades, sends daily/per-run reports | **KEEP — separate service** | Clear non-overlapping responsibility; send-only. Verify successful runs separately before claiming delivery is operational. |
| `control_center_watchdog.py` + workflow | Observes diagnostic/paper workflow health; retries failed diagnostics once | **KEEP — review overlap** | Operational monitoring is distinct from research. Keep paper workflow monitor-only. |
| `control_center_tests.yml` | CI compile and unit tests for orchestration, watchdog, paper engine, reporting and shadow benchmark | **KEEP** | Main regression gate; extend when simplifying. |
| `data_connectivity_check.yml` + `check_data_sources.py` | Live public connectivity smoke test for CCXT venues and Wallex; saves small sample artifacts | **KEEP, rename/document as smoke test** | Different purpose from historical data validation. Do not confuse a 5-candle connectivity check with research-quality data. |
| `toolchain_check.yml` | Installs seven tools in isolated environments and checks imports | **MERGE candidate** | Heavy dependency installation; overlaps partially with engine compatibility/integration checks. Retain only a lightweight capability matrix after mapping exact tool requirements. |
| `engine_compatibility.yml` + `test_engine_compatibility.py` | Installs VectorBT and Backtrader; checks historical candle schema and engine smoke behavior | **MERGE candidate** | Overlaps with the broader research-engine integration workflow. Decide whether Backtrader remains required before consolidating. |
| `research_engine_integration.yml` + `vectorbt_integration.py` | VectorBT OHLCV example and a separate NautilusTrader install check | **EXPERIMENTAL / isolate** | It is not the core paper execution path. Its VectorBT example uses a fixed EMA-cross example and fixed fee/slippage assumptions; it is not the regime ensemble engine. Nautilus job currently verifies installation/catalog rather than being the production engine. |
| `engine_benchmark.yml` | Freqtrade input/strategy syntax check and Nautilus catalog build | **EXPERIMENTAL / isolate** | Benchmark/compatibility work, not operational paper path. Keep manual until a documented comparison demonstrates value. |
| `strategy_batch_test.yml` | Batch calls strategy functions against BTC samples on a research branch | **EXPERIMENTAL / isolate** | Useful research diagnostic, but it is not a full fee-aware portfolio backtest. It only triggers on the named research branch. |
| `vectorbt_strategy_adapter.yml` + adapter | Converts normalized historical strategy return records into equity-curve metrics | **EXPERIMENTAL / isolate** | The adapter itself labels its analysis `return_only_equity_curve`; it is not fill-level replay and adds no new execution-cost model. Do not use it as proof of tradability or profitability. |
| `groq_model_shadow_benchmark.yml` | Manual read-only comparison of current model and candidate | **KEEP — optional/manual** | No proposed calls are executed and no automatic model switch occurs. It should not be on the trading critical path. |
| `.github/workflows/_disabled/` | Five disabled legacy workflow files | **KEEP archived; do not activate** | Preserve history. Do not re-enable without a separate safety/dependency review. |
| `archive/` | Historical code, data, snapshots and experiments | **KEEP — immutable archive** | Archive accounts for most repository entries. Do not delete to make the active system appear smaller. |

## Key findings and concrete risks

### 1. The README was materially stale — addressed in PR #16

At the audit baseline the README described old Wallex/Hyperliquid bots, M31 bots and historical performance figures as if they described current operation. PR #16 replaced it with the current PAPER-only architecture, entry points and safety rules. PR #17 updated the central command and experimental-workflow status.

### 2. No single dependency manifest exists at the root

Neither `requirements.txt` nor `pyproject.toml` exists at the repository root. Workflows install different dependencies ad hoc:
- Paper path: `ccxt`, `requests`.
- Control center/reporting/watchdog: mostly Python standard library.
- Research experiments install different combinations of VectorBT, Backtrader, Optuna, ruptures, PyArrow, NautilusTrader, and Freqtrade.

This makes it hard to know which packages are truly required for the core system. Do not create a large universal requirements file. The next step should be a small, explicit dependency manifest for the core paper path only, with experimental dependencies remaining isolated.

### 3. Several tests answer different questions but are presented as one toolchain story

- Connectivity checks whether public APIs respond and return a small recent sample.
- Engine compatibility checks data parsing and basic library execution.
- VectorBT integration runs a sample EMA crossover.
- Strategy batch test calls strategy functions and counts outputs/errors.
- Return adapter compounds previously recorded returns.

These are not interchangeable. Consolidate the *workflow interface and reporting* where useful, not the underlying tests into a misleading single pass/fail.

### 4. Core engine size is a maintainability issue, not a reason to replace it blindly

The paper engine combines several concerns in one file. First split/document its internal stages only if tests can prove unchanged outputs: data acquisition/normalization, regime labeling, strategy evaluation/selection, cost model, replay, and reporting. Do not add new frameworks or services just to achieve smaller files.

### 5. Historical state documents — addressed 2026-12-10

The 2026-11-16 snapshot has been preserved at `archive/2026-12-10/CURRENT_STATE_2026-11-16.md`. The root `CURRENT_STATE.md` now describes the current PAPER-only architecture, active workflows, central command scope and outstanding verification items. `KNOWN_LIMITATIONS.md` remains historical research evidence and is not a current performance report.

## Simplified target architecture

Keep one component per operational responsibility:

1. **Command and orchestration:** Bale ingress + control center.
2. **Market data:** CCXT and the existing Wallex adapter.
3. **Research and paper execution:** one core regime-aware paper engine and the existing strategy registry.
4. **Risk/cost accounting:** one shared, explicit fee/slippage/funding model inside the core paper path.
5. **Observability:** one send-only trade reporter and one watchdog.
6. **Experiments:** isolated/manual benchmark workflows, never required for routine paper runs.

The AI coordinator chooses and dispatches approved tools; it does not invent replacement engines, execute arbitrary shell, or bypass the allowlist. The core system should not require VectorBT, Backtrader, NautilusTrader, Freqtrade, Optuna, or ruptures to complete its routine paper cycle unless a later, measured decision explicitly promotes one.

## Recommended implementation sequence

### Phase A — documentation and visibility (safe, first)
- Replace the stale README.
- Add a current architecture map and component decision table.
- Mark research-only workflows as experimental/manual in documentation.
- Record the one-poller and paper-only invariants.

### Phase B — workflow simplification (after run-history review)
- Review actual recent run history and required triggers for each diagnostic workflow.
- Consolidate only overlapping dependency-install/check jobs into one lightweight diagnostic entry point.
- Keep the data connectivity smoke test separate.
- Keep experimental benchmarks manual or branch-scoped.
- Never alter the protected independent agent or Bale ingress while doing this.

### Phase C — core code simplification (only with parity tests)
- Extract modules from the 894-line paper engine in small steps, preserving the public entry point and report schema.
- Add deterministic tests for per-venue market filtering, funding-source matching, fees, ensemble selection, regime transition exits and paper replay.
- Add an artifact compatibility test for the reporting agent.
- Keep the same scheduled workflow entry point while internal modules are refactored.

### Phase D — tool promotion criteria
A research tool may be promoted into the operational path only if it:
- supports the required market types and venue data;
- uses the same or more conservative cost assumptions;
- passes walk-forward and untouched out-of-sample validation;
- reproduces paper-engine results within a documented tolerance, or demonstrates a measured improvement;
- does not introduce live execution or another command ingress.

## Explicit non-actions in this audit

- The initial audit was read-only. The later implementation in PR #17 moved four experimental workflows to `.github/workflows/_disabled/` and removed eight generated bulk artifacts from the active tree; original blobs remain in Git history.
- No core strategy source, recovered market/funding data, secret, token, or independent agent workflow was deleted or modified.
- No live exchange API order was submitted.
- No new Bale polling workflow was created; `bale_chat.yml` was not changed.
- No model default was changed.

## Completion definition

The project is considered simplified only when the routine paper cycle has one documented route, its required dependencies are minimal and explicit, duplicate diagnostics have been safely consolidated, research-only engines are isolated from the operational path, regression tests pass, and the control center can report the same state through Bale. Fewer files alone is not a success criterion.


### 6. Reporting workflow health needs separate verification

The four failed `trade_reporting_agent.yml` records at 2026-12-09 20:15 UTC were push events on the feature branch `feature/bale-trade-reporting-agent-2026-12-09`; each returned zero jobs. They do not prove a main-branch reporter defect. A successful main-branch `workflow_run` delivery is still required before per-trade or daily Bale delivery can be called healthy.

Two earlier `control_center.yml` runs on main also failed: one reported an empty Groq model ID (HTTP 404), and another hit the Groq GPT-OSS 120B tokens-per-minute limit (HTTP 429). The current configuration has a default model in `agents.json`, the control-center code falls back to it when the repository variable is empty, and the Groq client retries one 429 response. However, a successful end-to-end Groq request through the post-PR #17 central command has not yet been observed. The unit tests validate dispatch/monitoring boundaries, not external provider availability.

Do not claim per-trade/daily Bale delivery or end-to-end central AI runtime is fully verified until a main-branch PAPER cycle, its reporter workflow, and a real central-agent request complete successfully and their job/log evidence is checked.

PR #17's `control_center_tests.yml` CI completed successfully after correcting one stale test expectation. Both successful runs (48414765694 and 48414868609) passed compilation and all configured unit-test suites. The initial run 48414660716 failed only because an old assertion still expected the PAPER workflow not to be dispatchable; the assertion was updated and the rerun passed.


---

## Implementation update — 2026-12-10

The first runtime simplification pass was merged into `main` through PR #17 (merge commit `5a0bea83031ea346974a97a105121f1e3d478715`):

1. **Central command and oversight:** `scripts/control_center.py` is the central AI commander. Its bounded tools now include repository search/read, allowlisted diagnostics and unit tests, explicit PAPER-cycle dispatch, and read-only workflow/job monitoring. It cannot run arbitrary shell/code, dispatch the reporter/watchdog/Bale poller, read secrets, or modify the protected independent agent.
2. **Single ingress preserved:** `bale_chat.yml` remains untouched and remains the only Bale polling workflow. `bale_gateway.py` routes requests to the central commander and documents its new scope.
3. **Experimental workflows isolated:** the Freqtrade/Nautilus benchmark, optional research-engine integration, strategy batch smoke, and return-only VectorBT adapter workflows are moved under `.github/workflows/_disabled/`. Their scripts and data are retained.
4. **Generated output pruning:** bulky generated trade export CSV/JSONL files and the generated strategy-bank manifest/catalog are removed from the current working tree. Their exact original blob IDs, sizes, source commit, and regeneration paths are recorded in `archive/2026-12-10/generated_artifacts_manifest.md`; the original blobs remain available in Git history. Source candles, funding data, strategy source, compact summaries, and all historical Git objects are retained.
5. **No production engine rewrite:** the 894-line PAPER engine is retained unchanged in this pass. It will only be refactored after parity tests can demonstrate identical outputs.
6. **Reporting caution:** four zero-job failures on the old feature branch are not treated as proof of a main-branch reporter defect. A successful main-branch `workflow_run` delivery still needs end-to-end verification.

### Active workflow set after this pass

- Core: automated regime PAPER, Bale ingress, central control center, core tests, watchdog, send-only trade reporter.
- Diagnostics: toolchain, engine compatibility, public data connectivity, read-only Groq shadow benchmark.
- Experimental workflows are retained but disabled by path placement under `_disabled`.

### Remaining validation

- Core CI passed on PR #17 before merge.
- The four historic reporter failures were push runs on `feature/bale-trade-reporting-agent-2026-12-09` and returned zero jobs; they do not prove a main-branch defect.
- A successful post-merge PAPER cycle on `main` and its resulting `workflow_run` reporter delivery remain to be verified. The schedule remains enabled; do not claim reliable notifications until a main-branch run and its job evidence succeed.
- Do not claim profitable trading; this simplification does not validate strategy profitability.


---

## Current-main correction — 2026-12-10

The metrics and workflow inventory above describe the PR #17 simplification snapshot, not a fresh byte-for-byte inventory of every later commit. On the current main revision `01414b30e447f8a828b3b7f051bc815dec9f5915`, the workflow directory contains seven active workflow files and fourteen archived files under `.github/workflows/_disabled/`.

The active files are:
- `automated_regime_paper.yml`
- `bale_chat.yml`
- `control_center_tests.yml`
- `control_center_watchdog.yml`
- `nabeghe_provider_smoke.yml`
- `test_samba.yml`
- `trade_reporting_agent.yml`

The archived files include the former `toolchain_check.yml`, `engine_compatibility.yml`, and `data_connectivity_check.yml`. The watchdog previously still queried those archived workflow names, producing HTTP 404 errors. The follow-up maintenance change aligns its monitor allowlist with the current active workflow set, automatically retries only the core test workflow once, and leaves PAPER, Bale ingress, and reporting runs monitor-only.

This correction does not change the independent agent, secrets, the Bale polling gateway, research data, strategy source, or trading execution. A successful CI run is required before this watchdog correction is considered validated.


---

## Core dependency consolidation — 2026-12-10

The routine PAPER workflow now installs its direct Python dependencies from the small, version-pinned `requirements-paper.txt` manifest instead of maintaining an inline package list in the workflow. The same manifest is installed in core CI, so dependency resolution is checked before merge. Experimental engines and their dependencies remain isolated and are not added to the routine PAPER environment.


---

## Follow-up consolidation — 2026-12-11

This section supersedes earlier recommendations in this audit that treated the send-only reporter and watchdog as separate active services, and the earlier protected-agent assumption. The current owner-confirmed architecture is one central Bale control-center workflow; there is no separate independent repository agent in the current operating design.

- The active workflow set is reduced to three files: `bale_chat.yml`, `automated_regime_paper.yml`, and `control_center_tests.yml`.
- `bale_chat.yml` is the only active workflow that polls Bale and sends Bale messages. It also receives the `workflow_run` event from the PAPER research workflow and invokes the PAPER report helper in the same central job. Its scheduled run handles the daily digest.
- The standalone trade-reporting workflow is archived under `.github/workflows/_disabled/`. Its useful reporting helper, tests, and state are retained and invoked only by the central Bale workflow.
- The standalone watchdog workflow and its helper/tests are archived. The central manager retains read-only workflow status tools; automatic watchdog retries are no longer a separate service.
- Standalone Nabeghe, Z.ai, Zhipu, and SambaNova smoke workflows are archived. Provider checks are available through the central manager's diagnostic command and its core tests.
- Older experimental workflows already under `.github/workflows/_disabled/` remain archived; they are not active GitHub Actions workflows.
- No strategy engine, market data, recovered strategy, exchange connector, or trading execution path was removed in this consolidation.
- The provider diagnostic path reports provider/model/status/content length and safe error categories only. Fallback-path checks simulate a temporary upstream failure while making a live request to the configured destination provider. This is not a claim that a real outage occurred.
- All trading activity remains PAPER-only. No live order path was added.

The consolidation is not considered operationally verified until the updated CI passes and a real main-branch PAPER completion triggers the central Bale reporting job successfully.
