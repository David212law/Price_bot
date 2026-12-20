# Price_bot

**Current purpose:** automated, regime-aware cryptocurrency research and **paper-only** portfolio replay. Live trading, withdrawals and account-permission changes are prohibited.

**Project control and action ledger:** [PROJECT_CONTROL.md](PROJECT_CONTROL.md) — mandatory project rules, execution plan, decisions and append-only action history. Read it before any project action.

## Current operational status — 2026-12-20

The repository is in a manager-first freeze. The ChatGPT Automation **«مدیر اجرایی Price_bot»** is configured but **PAUSED**. No new programmer/reviewer tools have been connected or tested.

Exactly one top-level workflow file remains:
- `.github/workflows/bale_chat.yml` — preserved for recovery, but GitHub marks it `disabled_manually`; it does not poll Bale.

**No GitHub Actions workflow is active.** The former CI guard and all operational workflows are preserved under `.github/workflows/_disabled/`:
- `.github/workflows/_disabled/ai-review.yml` — legacy Groq assistant.
- `.github/workflows/_disabled/automated_regime_paper.yml` — scheduled research/PAPER cycle.
- `.github/workflows/_disabled/bale_schedule_watchdog.yml` — Bale liveness watchdog.
- `.github/workflows/_disabled/control_center_tests.yml` — CI tests; archived until the manager is accepted.
- `.github/workflows/_disabled/groq_no_tools_check.yml` — provider diagnostic.

The legacy `scripts/groq_agent.py` is preserved at `archive/disabled_agents/groq_agent.py`. No source code or workflow has been permanently deleted.

## Retained components

- `scripts/control_center.py`, `scripts/project_control.py`, `scripts/bale_gateway.py`, the PAPER research engine, reporting helpers and test files are preserved for later review.
- The existing Bale bot is retained but inactive. It will not be rebuilt or replaced.
- The old Groq-based control center is not the new executive manager; role labels in `control_center/config/agents.json` do not create independent agents.

## Safety and recovery

- PAPER ONLY; no live orders, withdrawals, transfers or account-permission changes.
- No automatic purchases, subscriptions or paid API usage. Stop when a free quota ends or billing is required.
- Before any future action, read all five mandatory documents from `main`: `PROJECT_CONTROL.md`, `PROJECT_PLAN.md`, `docs/STATE.md`, `docs/PLAN.md`, and `docs/CURRENT_TASK.md`.
- Restore only the single workflow needed, by a separate PR, after manager acceptance and independent review. Do not re-enable all archived workflows together.
- Restore the CI test workflow before any future code-changing PR that requires automated validation.
- See [docs/EXECUTIVE_MANAGER.md](docs/EXECUTIVE_MANAGER.md) and [docs/WORKFLOW_CATALOG.md](docs/WORKFLOW_CATALOG.md).

## Main entry points

| Responsibility | Entry point / status |
|---|---|
| Bale command ingress | `.github/workflows/bale_chat.yml` — disabled_manually |
| Executive manager | ChatGPT Automation «مدیر اجرایی Price_bot» — PAUSED |
| CI guard | `.github/workflows/_disabled/control_center_tests.yml` — archived |
| Archived Groq assistant | `archive/disabled_agents/groq_agent.py` |
| PAPER research engine | `scripts/research/automated_regime_paper.py` — retained, no active schedule |
| Core control center | `scripts/control_center.py` — legacy Groq-based code, not the new manager |

## Simplification plan

See [docs/ARCHITECTURE_SIMPLIFICATION_AUDIT.md](docs/ARCHITECTURE_SIMPLIFICATION_AUDIT.md) for the component audit and remaining validation items.

See [KNOWN_LIMITATIONS.md](KNOWN_LIMITATIONS.md) for historical research limitations. It is not a current performance report.

## License

MIT License — see [LICENSE](LICENSE).

## پروژه‌های مستقل این ریپو

این مخزن یک ریپوی چندپروژه‌ای است؛ هر پروژه محدوده فایل و دفتر کنترل مستقل دارد:

- **Price_bot:** پروژه پژوهش معاملاتی PAPER؛ دفتر آن [PROJECT_CONTROL.md](PROJECT_CONTROL.md) است.
- **ساسان مهرگان:** پروژه رسانه‌ای مستقل؛ نقطه ورود [projects/sasan_mehregan_media/README.md](projects/sasan_mehregan_media/README.md) و دفتر اهداف و برنامه [projects/sasan_mehregan_media/PROJECT_CONTROL.md](projects/sasan_mehregan_media/PROJECT_CONTROL.md) است.

قواعد جداسازی: فایل‌ها، داده‌ها، گردش‌کارها و تصمیم‌های هر پروژه نباید با پروژه دیگر مخلوط شوند. مرکز فرماندهی مشترک صرفاً نقش هماهنگی دارد. اتصال اجرایی پروژه رسانه به مرکز فرماندهی هنوز جداگانه بررسی و تأیید نشده است.
