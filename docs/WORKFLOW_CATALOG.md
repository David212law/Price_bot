# Workflow architecture — manager-first freeze (2026-12-20)

## Top-level workflow files

Exactly one top-level workflow is retained. This inventory must stay synchronized with scripts/health_monitor.py EXPECTED_WORKFLOWS; tests/test_health_monitor.py verifies the active root inventory and archive paths.

1. .github/workflows/control_center_tests.yml — the only active CI guard. It runs on pull requests or manual dispatch and has no schedule. It is not an operational agent and does not start PAPER research.

## Archived operational workflows

These files are preserved outside the active top-level workflow directory:

1. .github/workflows/_disabled/ai-review.yml — legacy Groq assistant workflow.
2. .github/workflows/_disabled/automated_regime_paper.yml — scheduled research/PAPER workflow, paused.
3. .github/workflows/_disabled/groq_no_tools_check.yml — provider-compatibility diagnostic.
4. archive/disabled_agents/bale/bale_chat.yml — Bale polling workflow.
5. archive/disabled_agents/bale/bale_gateway.py — original Bale gateway implementation.
6. archive/disabled_agents/bale/bale_schedule_watchdog.yml — retired Bale watchdog.
7. archive/disabled_agents/bale/test_bale_gateway.py and bale_state.json — archived tests and runtime offset.

The original Bale implementation is recoverable from archive/disabled_agents/bale/. scripts/bale_gateway.py is an inert stub without polling, credentials, network or message delivery.

## Manager status

- ChatGPT Automation «مدیر اجرایی ساده Price_bot» is configured but PAUSED.
- The manager is no-code: planning, prioritization, coordination, tool assessment and reporting only.
- scripts/control_center.py and control_center/config/agents.json are legacy Groq-based components; role labels do not create independent agents.
- No new programmer or independent reviewer tools have been connected or validated.
- Order: stabilize the no-code manager → connect one free tool at a time → independently test programmer and reviewer. Bale is not scheduled for restoration.

## Safety and restoration

- Read the five mandatory project documents from main before any action.
- Do not restore Bale. Restore any other archived workflow only by a separate PR, with owner approval, CI and a recovery path.
- Keep Control Center Tests as the only PR/manual CI guard; no schedule.
- PAPER ONLY; no live trading, withdrawals, transfers or account-permission changes.
- No paid usage or automatic billing. Stop safely when a free quota ends or billing is required.

## Acceptance

The freeze is accepted only when main has exactly one top-level workflow, Bale is archived outside the workflow tree, and health monitor plus regression tests pass. CI success alone does not prove that the manager or any external agent is operational.
