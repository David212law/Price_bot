# Isolated coding-agent lab

This directory contains a synthetic, non-production coding task. It is not imported by Price_bot and has no trading, exchange, account, or Bale integration.

The manual workflow .github/workflows/agent_lab_qwen.yml copies only the synthetic task into disposable writer/reviewer workspaces. Qwen Code is restricted to file tools; the writer can edit only its disposable workspace, while the reviewer is read-only. Tests run in a separate workflow step. The workflow has no repository write permission, does not create branches or pull requests, and does not change repository files.

Only the existing GROQ_API_KEY secret is referenced. Its value is never printed. The workflow makes two bounded model sessions and uploads logs/reports as an artifact. It runs only on pull requests to main or by manual dispatch; do not add scheduled or push triggers.
