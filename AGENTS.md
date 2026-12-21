# Price_bot agent contract

This file is the repository-wide starting contract for coding agents that support `AGENTS.md`. It complements, and does not replace, the five authoritative project documents.

## Mandatory study gate

Before any task, decision, tool call, dispatch, file change, or automated action on this repository, read these files directly from the target branch (normally `main`):

1. `docs/STATE.md`
2. `docs/PLAN.md`
3. `docs/CURRENT_TASK.md`
4. `PROJECT_CONTROL.md`
5. `PROJECT_PLAN.md`

Do not substitute chat memory, a prior summary, a local stale checkout, or a previous session. Verify the STATE update/expiry dates, the current task, relevant approvals, and consistency between the two authoritative books. If a document is missing, empty, unreadable, over budget, or contradictory, stop the affected action and record/report the blocker. STATE expiry alone may be resolved only through the owner-authorized recovery procedure in PROJECT_CONTROL.md section 0 and docs/PLAN.md A5; until recovery is complete, do not run workflows, provider calls, PAPER, or operational actions.

Re-read the relevant source documents and re-check the scope before each materially separate action. A new session starts from the documents, not from assumptions about the previous session.

## Action ledger and evidence

- Before a material action, append a pre-action record to `reports/control_center/action_ledger.md` with goal, reason, scope, explicit authority, risk, five document fingerprints, and pre-state.
- After the action, append its exact result, tests, commit/PR/run/log/artifact evidence, limitations, and next step. Record failures and stops as such; never relabel them as success.
- Read back every changed file from the target branch after merge. Keep `docs/STATE.md` at 50 lines or fewer and update it together with `docs/CURRENT_TASK.md` at the end of a work session.
- Do not claim a message was received, a report was persisted, or a workflow succeeded without matching identifiers and source evidence.

## Scope, approvals, and safety

- For work already explicitly scoped and authorized by the owner, proceed within that scope without asking for repetitive confirmation.
- Do not infer permission for work outside that scope. Stop for explicit owner approval before live trading, orders, withdrawals, account or credential changes, secret access, purchases, external publication, destructive operations, or changes to protected/ownership-unclear components.
- PAPER ONLY. Never place real orders or move funds.
- Use a working branch and pull request; do not push directly to `main`. Merge only when the owner has explicitly authorized the merge and required checks pass.
- Never expose API keys, tokens, chat IDs, or other secrets in code, prompts, reports, or logs.
- Prefer independent tools and minimal code. Do not build or change a trading engine merely for convenience.
- Bale is archived and disabled by the owner's 2026-12-20 decision; do not restore its poller/Gateway unless the owner gives a new explicit instruction.

## Agent compatibility

Agents that support `AGENTS.md` must load and follow it. GitHub Copilot also receives `.github/copilot-instructions.md`. This file does not prove that every external agent, model, or ChatGPT session automatically reads repository instructions. For any agent without native support, configure an equivalent project instruction and test that it actually loads the five documents before claiming compliance.

## Required response discipline

State the current phase, current task, three most important safety rules, and next acceptance criterion from the documents. This is a compact audit note, not a request for repeated owner confirmation when the task is already authorized. Distinguish implemented, CI-tested, live-tested, and still-open behavior.
