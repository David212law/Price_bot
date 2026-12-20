# Workflow architecture — complete manager-first freeze (2026-12-20)

## Top-level workflow files

Exactly one top-level workflow file remains. It is retained only for recovery and is disabled in GitHub:
- `.github/workflows/bale_chat.yml` — GitHub state `disabled_manually`; it does not poll Bale.

**No GitHub Actions workflow is active.** All other workflow files, including the test/CI workflow, are preserved under `.github/workflows/_disabled/` and are not recognized as active Actions workflows.

## Archived workflows

1. `.github/workflows/_disabled/ai-review.yml` — legacy Groq assistant workflow.
2. `.github/workflows/_disabled/automated_regime_paper.yml` — scheduled research and PAPER replay; paused.
3. `.github/workflows/_disabled/bale_schedule_watchdog.yml` — former Bale poller watchdog; paused so it cannot dispatch Bale.
4. `.github/workflows/_disabled/control_center_tests.yml` — regression CI; archived until manager acceptance.
5. `.github/workflows/_disabled/groq_no_tools_check.yml` — legacy provider-compatibility diagnostic.

Older experiments and retired workflows remain archived in the same directory. The Groq assistant source is preserved at `archive/disabled_agents/groq_agent.py`.

## Manager status

- ChatGPT Automation `مدیر اجرایی Price_bot` is configured but **PAUSED**.
- `scripts/control_center.py` and `control_center/config/agents.json` are legacy Groq-based components; role labels do not create independent agents.
- No new programmer, reviewer or external provider tools have been connected or validated.
- Intended order: freeze and archive → stabilize the executive manager → connect one free tool at a time → independently test programmer and reviewer → restore only the minimum required workflow.

## Restoration rules

- Read the five mandatory project documents from `main` before any action.
- Restore one workflow at a time through a separate PR, with a clear need, owner approval, CI and a recovery path.
- Restore `control_center_tests.yml` before future code-changing PRs that require automated validation.
- PAPER ONLY. No live trading, withdrawals, transfers or account-permission changes.
- No paid usage or automatic billing. Stop safely when a free quota ends or billing is required.

## Acceptance

The freeze is accepted only when main has no active workflow, Bale remains disabled, the archived workflow files are preserved, and the health monitor plus regression tests pass before archival. CI success alone does not prove that the manager or any external agent is operational.
