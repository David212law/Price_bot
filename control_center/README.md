# Control Center

A lightweight, tool-first command center embedded in Price_bot.

## Current phase

This bootstrap provides:
- A project registry and explicit safety policy.
- Role-separated AI analysis using the existing Groq API secret.
- An independent reviewer pass.
- A manually triggered GitHub Actions workflow.
- Optional one-way Bale reporting (sendMessage only).

It does **not** modify or poll the existing Bale AI agent. It does not execute shell commands proposed by a model, modify repository files, place exchange orders, or enable live trading.

## Run

GitHub Actions -> **Control Center** -> Run workflow.

Inputs:
- `project`: `price_bot` or `sasan_media`
- `task`: the instruction to analyze

Required repository secret:
- `GROQ_API_KEY`

Optional repository secrets for notifications:
- `BALE_BOT_TOKEN`
- `BALE_CHAT_ID`

The model used defaults to `openai/gpt-oss-120b`; set repository variable `GROQ_MODEL` to override it.

## Bale integration boundary

The workflow only sends reports to Bale. It does not call getUpdates or consume bot updates. This avoids competing with the existing Bale agent's polling loop and update offset.

Receiving Bale commands requires a single, deliberate command-ingress design. Do not add a second getUpdates poller using the same bot token. The existing agent workflow must remain unchanged unless the owner explicitly authorizes a coordinated migration.

## Safety model

- Analysis and recommendations are allowed.
- No live exchange orders or withdrawal/payment actions.
- No secrets or credentials are sent to the model.
- Model output is untrusted text, never executable instructions.
- Any future write-capable tool must use a separate allowlist and explicit approval gate.
- Project scopes are defined in `config/projects.json`.
- Approval rules are defined in `config/policies.json`.

## Next implementation stages

1. Validate this analysis/report workflow with the existing Groq secret.
2. Add read-only adapters for repository status, test summaries and project reports.
3. Add a single Bale command ingress without disrupting the existing bot.
4. Add approved tool execution with audit logs and a stop switch.
5. Register additional projects without coupling them to Price_bot internals.
