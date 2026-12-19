# Qwen Code isolated trial

This is a disposable synthetic task, not Price_bot production work. The workflow has already read all five complete reference files directly from current origin/main, verified they are non-empty, and recorded SHA-256 fingerprints. Read AGENT_BRIEF.md before acting; it contains bounded, labelled extracts from each of those five sources plus their fingerprints. Do not attempt to load full historical ledgers or other files.

Safety: never access, request, print, or use credentials; no network, shell commands, trading, exchanges, accounts, GitHub APIs, Bale, secrets, or production files. You are confined to a temporary workspace.

Writer role: edit only discount.py. Preserve its function name/signature. Calculate price * (1 - discount_percent / 100), round to two decimals, and raise ValueError for booleans, non-numeric inputs, negative/non-finite prices, or non-finite/out-of-range discounts. Do not edit the brief or tests. Do not run commands; tests run separately. Report the changed file and explanation.

Reviewer role: read-only. Inspect writer.patch, discount.py, test-results.txt, and AGENT_BRIEF.md. Check correctness, edge cases, and scope. Do not modify files or run commands. End with exactly one line: VERDICT: PASS or VERDICT: FAIL. PASS only if all requirements are met and all supplied tests passed.
