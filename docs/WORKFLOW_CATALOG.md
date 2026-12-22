# Workflow architecture — owner-authorized assistant and Pullfrog (2026-12-22)

## Top-level workflow files

Two top-level workflow files are retained. This inventory must match scripts/health_monitor.py EXPECTED_WORKFLOWS and tests/test_health_monitor.py.

1. .github/workflows/control_center_tests.yml — CI guard for PR/manual dispatch; no schedule and no PAPER execution.
2. .github/workflows/pullfrog.yml — manual-only read-only trial; exact confirmation RUN_READ_ONLY_TEST; no automatic event trigger or schedule. It requires owner installation of Pullfrog GitHub App and availability on the default branch before it can run.

## Archived operational workflows

- .github/workflows/_disabled/ai-review.yml — legacy Groq assistant.
- .github/workflows/_disabled/automated_regime_paper.yml — scheduled research/PAPER workflow.
- .github/workflows/_disabled/groq_no_tools_check.yml — provider diagnostic.
- archive/disabled_agents/bale/bale_chat.yml — Bale polling workflow.
- archive/disabled_agents/bale/bale_gateway.py — original Bale gateway.
- archive/disabled_agents/bale/bale_schedule_watchdog.yml — retired watchdog.
- Bale archived tests/state remain under archive/disabled_agents/bale/.

## Manager and agent status

- ChatGPT Automation «مدیر اجرایی ساده Price_bot» is configured but PAUSED; it coordinates and reports.
- Groq PR #114 is not approved as-is: it has a daily schedule, write permissions and untrusted issue/PR text in prompts.
- Qwen Code remains experimental; independent fixture tests rejected NaN inputs.
- Pullfrog workflow is prepared for manual read-only evaluation only. App/OAuth is not installed; do not claim it is operational.

## Safety

- Pullfrog Console initial settings: code pushes disabled, shell disabled, auto-merge false, approvals false; automatic event automations off until the read-only test passes.
- Use only a verified free model/quota; no Router, card, auto-reload, purchase or automatic billing.
- PAPER ONLY; no live trading, withdrawals, transfers or account-permission changes.
- CI success does not prove the external manager is operational.
