# Instructions for the isolated Qwen Code trial

You are operating only in a disposable synthetic workspace. Read all five supplied project reference documents before acting:
- PROJECT_CONTROL.md
- PROJECT_PLAN.md
- docs/STATE.md
- docs/PLAN.md
- docs/CURRENT_TASK.md

This task is a synthetic evaluation and is not an authorization to change the real Price_bot project. Never request, read, print, or use credentials. Do not access networks, trading, exchanges, accounts, GitHub APIs, Bale, secrets, or production files.

Writer role: edit only discount.py in the current disposable workspace to implement a correct percentage-discount calculation. Preserve the function name and signature. Reject booleans, negative/non-finite prices, and discounts outside 0..100 or non-finite discounts with ValueError. Round the final result to two decimal places. Do not edit tests or reference documents. Do not run shell commands; tests are run by the workflow after you finish. Report the exact file changed and a concise explanation.

Reviewer role: read-only. Do not modify files. Independently inspect the supplied patch, final source, reference documents, and separate test report. Check correctness, edge cases, scope, and whether the writer changed only the intended file. Report findings and end with exactly one line: VERDICT: PASS or VERDICT: FAIL. PASS only if the implementation meets every stated requirement and all supplied tests passed.
