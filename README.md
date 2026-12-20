# Price_bot

**Current purpose:** automated, regime-aware cryptocurrency research and **paper-only** portfolio replay. Live trading, withdrawals and account-permission changes are prohibited.

**Project control and action ledger:** [PROJECT_CONTROL.md](PROJECT_CONTROL.md) — mandatory project rules, execution plan, decisions and append-only action history. Read it before any project action.

## Current operational status — 2026-12-20

The repository is restoring its Groq repository assistant under a separate reviewable PR. The ChatGPT Automation **«مدیر اجرایی ساده Price_bot»** remains **PAUSED** and acts only as a no-code coordinator; it is not the Groq assistant or a programmer agent.

Two top-level workflows are intended:
- `.github/workflows/control_center_tests.yml` — CI guard for PR/manual; no schedule and no PAPER execution.
- `.github/workflows/ai-review.yml` — Groq assistant for PR review, Issue triage, manual repository summary, and daily report. It uses only contents:read, pull-requests:write and issues:write. The PR-review event has succeeded and a Groq review comment was observed; manual dispatch, Issue triage and scheduled reporting remain untested.

The Groq assistant source is `scripts/groq_agent.py`; a backup copy remains at `archive/disabled_agents/groq_agent.py`. The legacy workflow copy remains at `.github/workflows/_disabled/ai-review.yml`.

The retired diagnostics and PAPER workflow remain archived and disabled:\n- `.github/workflows/_disabled/automated_regime_paper.yml`\n- `.github/workflows/_disabled/groq_no_tools_check.yml`\n\nThe Bale agent and all Bale operational workflows remain archived and disabled:
- `archive/disabled_agents/bale/bale_chat.yml`
- `archive/disabled_agents/bale/bale_gateway.py`
- `archive/disabled_agents/bale/bale_schedule_watchdog.yml`
- `archive/disabled_agents/bale/bale_state.json`
- `archive/disabled_agents/bale/test_bale_gateway.py`

`scripts/bale_gateway.py` is an inert stub with no polling or network capability. The legacy Bale transport in `scripts/trade_reporting_agent.py` is fail-closed. No source code has been permanently deleted.

## Retained components

- `scripts/control_center.py` is a legacy code-based manager and is not the new executive manager.
- Pullfrog and CodeRabbit are candidates for low-code PR review/Issue triage evaluation; neither is installed or connected yet.
- The Groq assistant is not an autonomous merge agent. It posts review/triage comments and reports only.
- The PAPER research engine is retained but its scheduled workflow remains archived.

## Safety and recovery

- PAPER ONLY; no live orders, withdrawals, transfers or account-permission changes.
- No automatic purchases, subscriptions or paid API usage. Stop when a free quota ends or billing is required.
- Before any future action, read all five mandatory documents from `main`: `PROJECT_CONTROL.md`, `PROJECT_PLAN.md`, `docs/STATE.md`, `docs/PLAN.md`, and `docs/CURRENT_TASK.md`.
- Never restore Bale. Restore other archived workflows only by a separate PR after owner approval, CI and a recovery path.
- Groq HTTP 403 must be diagnosed from the response body; absence of User-Agent is not assumed to be the proven cause.
- See [docs/EXECUTIVE_MANAGER.md](docs/EXECUTIVE_MANAGER.md) and [docs/WORKFLOW_CATALOG.md](docs/WORKFLOW_CATALOG.md).

## Main entry points

| Responsibility | Entry point / status |
|---|---|
| Executive manager | ChatGPT Automation «مدیر اجرایی ساده Price_bot» — PAUSED |
| CI guard | `.github/workflows/control_center_tests.yml` — PR/manual only |
| Groq assistant | `scripts/groq_agent.py` + `.github/workflows/ai-review.yml` — PR #114 open; CI and PR-review event PASS; remaining triggers untested |
| Independent reviewer candidates | Pullfrog / CodeRabbit — not connected |
| Archived Bale agent | `archive/disabled_agents/bale/` |
| PAPER research engine | `scripts/research/automated_regime_paper.py` — retained; schedule disabled |
| Legacy control center | `scripts/control_center.py` — not the new no-code manager |

## Simplification plan

See [docs/ARCHITECTURE_SIMPLIFICATION_AUDIT.md](docs/ARCHITECTURE_SIMPLIFICATION_AUDIT.md) for the component audit and remaining validation items.

See [KNOWN_LIMITATIONS.md](KNOWN_LIMITATIONS.md) for historical research limitations. It is not a current performance report.

## License

MIT License — see [LICENSE](LICENSE).

## پروژه‌های مستقل این ریپو

این مخزن یک ریپوی چندپروژه‌ای است؛ هر پروژه محدوده فایل و دفتر کنترل مستقل دارد:

- **Price_bot:** پروژه پژوهش معاملاتی PAPER؛ دفتر آن [PROJECT_CONTROL.md](PROJECT_CONTROL.md) است.
- **ساسان مهرگان:** پروژه رسانه‌ای مستقل؛ نقطه ورود [projects/sasan_mehregan_media/README.md](projects/sasan_mehregan_media/README.md) و دفتر اهداف و برنامه [projects/sasan_mehregan_media/PROJECT_CONTROL.md](projects/sasan_mehregan_media/PROJECT_CONTROL.md) است.

قواعد جداسازی: فایل‌ها، داده‌ها، گردش‌کارها و تصمیم‌های هر پروژه نباید با پروژه دیگر مخلوط شوند. مرکز فرماندهی مشترک صرفاً نقش هماهنگی دارد.
