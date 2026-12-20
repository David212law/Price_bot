# Workflow architecture — Groq assistant restoration (2026-12-20)

## Top-level workflow files

Two top-level workflows are allowed. This inventory must stay synchronized with `scripts/health_monitor.py EXPECTED_WORKFLOWS`; `tests/test_health_monitor.py` verifies the active root inventory and archive paths.

1. `.github/workflows/control_center_tests.yml` — CI guard for PR/manual; no schedule and no PAPER execution.
2. `.github/workflows/ai-review.yml` — Groq repository assistant for PR review, Issue triage, manual summary and daily report. It uses minimal repository permissions and reads the five mandatory project documents before provider calls. PR-review event succeeded and a Groq comment was observed; manual dispatch, Issue triage and scheduled report remain untested.

## Archived operational workflows

These files remain preserved but inactive:

1. `.github/workflows/_disabled/ai-review.yml` — backup copy of the pre-restoration Groq workflow.
2. `.github/workflows/_disabled/automated_regime_paper.yml` — scheduled research/PAPER workflow, paused.
3. `.github/workflows/_disabled/groq_no_tools_check.yml` — provider-compatibility diagnostic.
4. `archive/disabled_agents/bale/bale_chat.yml` — Bale polling workflow.
5. `archive/disabled_agents/bale/bale_gateway.py` — original Bale gateway implementation.
6. `archive/disabled_agents/bale/bale_schedule_watchdog.yml` — retired Bale watchdog.
7. `archive/disabled_agents/bale/test_bale_gateway.py` and `bale_state.json` — archived tests and runtime offset.
8. `archive/disabled_agents/groq_agent.py` — backup copy of Groq assistant source.

The original Bale implementation is recoverable from `archive/disabled_agents/bale/`. `scripts/bale_gateway.py` is an inert stub without polling, credentials, network or message delivery.

## Manager and assistant roles

- ChatGPT Automation «مدیر اجرایی ساده Price_bot» is configured but PAUSED; it is the no-code coordinator.
- `scripts/groq_agent.py` is the repo assistant; it reviews PRs, triages Issues and produces reports. It does not merge or modify code.
- Pullfrog and CodeRabbit are candidates for a separate independent reviewer/programmer layer; neither is connected yet.
- `scripts/control_center.py` and `control_center/config/agents.json` are legacy Groq-based components; role labels do not create independent agents.
- Bale is not scheduled for restoration.

## Safety and restoration

- Read the five mandatory project documents before any action; Groq script enforces the shared fail-closed document gate before provider calls.
- Groq token is read only from the `GROQ_API_KEY` Actions secret and must never be logged.
- Workflow permissions: `contents: read`, `pull-requests: write`, `issues: write`; no contents write, approval, auto-merge, PAPER or trading.
- HTTP 403 is diagnosed from response body and model permissions; User-Agent is only a compatibility measure, not a proven root cause.
- No automatic purchases, subscriptions or paid API usage. Stop when free quota ends or billing is required.
- PAPER ONLY; no live trading, withdrawals, transfers or account-permission changes.

## Acceptance

The restoration is accepted only when CI passes, Groq API returns a valid response for a permitted model, and a manual Actions run produces the expected report. PR review and Issue triage are accepted only after their own event-based runs and visible comments are verified. CI success alone does not prove that the assistant or any external agent is operational.
