# Workflow architecture (2026-12-10)

## Active workflows on main

Only five workflows should remain active:

1. `.github/workflows/bale_chat.yml` — the sole Bale polling ingress. Protected; do not duplicate or modify its polling behavior.
2. `.github/workflows/automated_regime_paper.yml` — the single scheduled research and PAPER replay cycle.
3. `.github/workflows/trade_reporting_agent.yml` — send-only reporting, triggered after PAPER completion and daily schedule.
4. `.github/workflows/control_center_watchdog.yml` — monitoring and bounded recovery; it does not poll Bale.
5. `.github/workflows/control_center_tests.yml` — regression tests on relevant PRs and manual diagnostics.

## Archived workflows

The following former workflows were moved under `.github/workflows/_disabled/` without deleting their history or contents:

- `control_center.yml`: redundant manual AI entry point; Bale already invokes the central commander.
- `data_connectivity_check.yml`: one-off diagnostic, not part of routine operation.
- `engine_compatibility.yml`: optional research-engine experiment.
- `toolchain_check.yml`: installs a large experimental toolchain and is not required by the core engine.
- `groq_model_shadow_benchmark.yml`: optional model comparison, not a routine dependency.

Older experimental workflows remain archived. Do not re-enable them without a specific measured need.

## Commander and Groq budget

- Explicit PAPER requests use deterministic, allowlisted GitHub dispatch and do not call Groq for a task whose action is already known.
- General AI requests use a shorter system prompt, fewer tool definitions, smaller tool results, a 450-token output ceiling, and at most three tool calls.
- A dispatch response means GitHub accepted the request; it does not mean the research run succeeded.
- Reporter and Watchdog are status-only from the AI commander. They cannot be dispatched by the model.
- Live exchange orders, withdrawals, arbitrary shell execution, secret readback, Bale polling changes, and changes to the independent repository agent remain forbidden.

## Operational acceptance criteria

A complete operational validation still requires a successful PAPER run on `main`, the corresponding reporter `workflow_run` delivery, a scheduled Watchdog run, and a real Bale command processed successfully. Structural simplification and passing CI alone do not prove these runtime events.
