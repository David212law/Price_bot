# Workflow architecture (2026-12-11)

## Active workflows on main

Exactly three workflows are intended to remain active:

1. `.github/workflows/bale_chat.yml` — the single central Bale control-center workflow. It polls Bale, routes requests to `control_center.py`, receives completed PAPER workflow events, sends PAPER reports, and sends the daily digest.
2. `.github/workflows/automated_regime_paper.yml` — the scheduled research and PAPER replay cycle. It does not submit exchange orders.
3. `.github/workflows/control_center_tests.yml` — core regression tests, including the control-center provider diagnostic tests.

There is no separate active trade-reporting workflow or watchdog workflow. The PAPER reporting helper is invoked inside the central Bale workflow and has no independent schedule. Workflow status can be inspected through the central manager when requested.

## Archived workflows

All retired standalone workflows are stored under `.github/workflows/_disabled/`. This includes the former control-center entry point, data/toolchain/engine experiments, standalone provider smoke tests (Nabeghe, Z.ai/Zhipu, SambaNova), and the former separate trade reporter and watchdog. They are not active GitHub Actions workflows and should not be re-enabled without a specific measured need and owner review.

The historical workflow files remain available for reference. Useful retired scripts, tests, and state are retained under `archive/` or remain as central-workflow helper code; they are not parallel services.

## Central manager and provider diagnostics

- Bale is the only user-facing command ingress.
- Explicit PAPER requests use deterministic, allowlisted GitHub dispatch.
- General AI requests use the central provider order: Groq primary, Nabeghe fallback, then Z.ai fallback for temporary provider failures.
- The provider diagnostic command tests each configured provider directly and exercises the fallback destinations by simulating a temporary upstream failure while calling the destination API live.
- Reports contain provider/model/status/content length and safe error categories only. Secrets and raw provider output are never printed.
- A dispatch response means GitHub accepted the request; it does not mean the research run succeeded.
- The manager can inspect only allowlisted workflow status. It cannot run arbitrary shell commands or submit live exchange orders.

## Operational acceptance criteria

A complete operational validation requires:
- successful core CI after the consolidation;
- a real Bale diagnostic request showing direct provider outcomes;
- a successful PAPER run on `main`;
- the resulting `workflow_run` event and report delivered by the central Bale workflow.

Passing CI or a simulated fallback-path test alone does not prove live provider availability, real outage recovery, or trading profitability.
