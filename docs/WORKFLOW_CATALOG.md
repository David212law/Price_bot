# Workflow architecture (2026-12-18)

## Active workflows on main

Exactly five top-level workflows are expected to be active. This list must stay synchronized with `scripts/health_monitor.py:EXPECTED_WORKFLOWS`; `tests/test_health_monitor.py` checks that this catalog and README mention every allowlisted workflow.

1. `.github/workflows/bale_chat.yml` — the single central Bale control-center workflow. It polls Bale, routes requests to `control_center.py`, receives completed PAPER workflow events, sends PAPER reports, and sends the daily digest.
2. `.github/workflows/bale_schedule_watchdog.yml` — a fail-closed liveness watchdog. It reads all five mandatory project documents, checks the latest `bale_chat.yml` run, and dispatches only that existing poller if it is stale for more than 12 minutes. It does not create a bot, access Bale/provider secrets, or run PAPER research.
3. `.github/workflows/automated_regime_paper.yml` — the scheduled research and PAPER replay cycle. It does not submit exchange orders.
4. `.github/workflows/control_center_tests.yml` — core regression tests, including the control-center and provider-diagnostic tests.
5. `.github/workflows/groq_no_tools_check.yml` — an opt-in/push-scoped provider-compatibility diagnostic. It performs direct Groq no-tools checks and synthetic tool-call/follow-up plus read-only Z.ai fallback probes; the synthetic tool is never executed and no other workflow is dispatched.

There is no separate active trade-reporting workflow. The PAPER reporting helper is invoked inside the central Bale workflow and has no independent schedule. The Watchdog is active but only supervises the existing Bale poller.

## Archived workflows

Retired standalone workflows are stored under `.github/workflows/_disabled/`. This includes former control-center entry points, data/toolchain/engine experiments, standalone provider smoke tests, and the former separate trade reporter. They are not active GitHub Actions workflows and should not be re-enabled without a specific measured need and owner review.

The historical workflow files remain available for reference. Useful retired scripts, tests, and state are retained under `archive/` or remain as central-workflow helper code; they are not parallel services.

## Central manager and provider diagnostics

- Bale is the only user-facing command ingress.
- Explicit PAPER requests use deterministic, allowlisted GitHub dispatch.
- General AI requests use the central provider order: Groq primary, Nabeghe fallback, then Z.ai fallback for temporary provider failures.
- The provider diagnostic command tests configured providers directly and exercises fallback destinations by simulating a temporary upstream failure while calling the destination API live.
- Reports contain provider/model/status/content length and safe error categories only. Secrets and raw provider output are never printed.
- A dispatch response means GitHub accepted the request; it does not mean the research run succeeded.
- The manager can inspect only allowlisted workflow status. It cannot run arbitrary shell commands or submit live exchange orders.

## Operational acceptance criteria

A complete operational validation requires:
- successful core CI after the consolidation;
- a real Bale diagnostic request showing direct provider outcomes;
- a successful PAPER run on `main`;
- the resulting `workflow_run` event and report delivered by the central Bale workflow;
- a real scheduled Watchdog event and successful job/log, separate from a successful Bale schedule run.

Passing CI or a simulated fallback-path test alone does not prove live provider availability, real outage recovery, or trading profitability.
