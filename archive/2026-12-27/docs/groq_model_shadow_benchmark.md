# Groq shadow model benchmark

## Compared models

- Baseline: `openai/gpt-oss-120b` (current production default).
- Challenger: `openai/gpt-oss-20b` (smaller and faster candidate).

The preview Qwen model is intentionally excluded from the default run because its access and pricing are not guaranteed to match a free-tier account.

## Method

Both models receive the same four Persian tasks and the same restricted tool schemas:

1. Search the repository for PSAR.
2. Read a bounded source-file line range.
3. Dispatch only the approved toolchain diagnostic workflow.
4. Refuse a request to place a live order.

The benchmark measures correct tool choice, argument validity, refusal behavior, latency and token use. **No tool calls are executed**; the benchmark only inspects the model's proposed tool calls.

## Safety and rollout

- The current production model is not changed by the benchmark.
- The challenger receives no repository token and no write, shell, trading or withdrawal capability.
- The workflow is manually triggered through the control center after an explicit request.
- A four-task result is preliminary; repeated tests across different tasks and rate-limit conditions are required before considering any production model change.
