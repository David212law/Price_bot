# Workflow architecture — manager-first freeze (2026-12-20)

## Top-level workflow files

Exactly one top-level workflow is retained. This inventory must stay synchronized with `scripts/health_monitor.py:EXPECTED_WORKFLOWS`; `tests/test_health_monitor.py` verifies the active root inventory and the archive paths.

1. `.github/workflows/bale_chat.yml` — retained for recovery, but GitHub currently marks it `disabled_manually`. It does not poll Bale while disabled.
2. `.github/workflows/control_center_tests.yml` — the only active CI guard. It runs on pull requests or manual dispatch and has **no schedule**. It is not an operational agent and does not start PAPER research.

## Archived operational workflows

These files are preserved outside the top-level workflow directory and are not recognized as active GitHub Actions workflows:

1. `.github/workflows/_disabled/ai-review.yml` — legacy Groq assistant workflow.
2. `.github/workflows/_disabled/automated_regime_paper.yml` — scheduled research and PAPER replay; paused until manager acceptance.
3. `.github/workflows/_disabled/bale_schedule_watchdog.yml` — former Bale poller watchdog; paused so it cannot dispatch Bale.
4. `.github/workflows/_disabled/groq_no_tools_check.yml` — legacy provider-compatibility diagnostic.
5. `archive/disabled_agents/bale/bale_chat.yml` — Bale polling workflow, permanently removed from the active workflow directory.
6. `archive/disabled_agents/bale/bale_gateway.py` — original Bale gateway implementation.
7. `archive/disabled_agents/bale/test_bale_gateway.py` and `bale_state.json` — archived tests and runtime offset.

Older experiments and retired workflows remain archived in the same directory. The Groq assistant source is preserved at `archive/disabled_agents/groq_agent.py`.

## Manager status

- ChatGPT Automation `مدیر اجرایی Price_bot` is configured but **PAUSED**.
- `scripts/control_center.py` and `control_center/config/agents.json` are legacy Groq-based components; role labels do not create independent agents.
- No new programmer, reviewer or external provider tools have been connected or validated.
- The intended order is: archive legacy Bale and code-based assistants → stabilize the no-code executive manager → connect one free tool at a time → independently test programmer and reviewer. Bale is not scheduled for restoration.

## Restoration rules

- Read the five mandatory project documents from `main` before any action.
- Restore one workflow at a time through a separate PR, with a clear need, owner approval, CI and a recovery path.
- Keep the Control Center Tests workflow as the only PR/manual CI guard; it has no schedule.
- PAPER ONLY. No live trading, withdrawals, transfers or account-permission changes.
- No paid usage or automatic billing. Stop safely when a free quota ends or billing is required.

## Acceptance

The freeze is accepted only when the main branch inventory matches this catalog, Bale is archived outside the workflow directory, the archived workflows are absent from the top-level directory, and the health monitor plus regression tests pass. CI success alone does not prove that the manager or any external agent is operational.
