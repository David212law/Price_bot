# Price_bot

**Current purpose:** automated, regime-aware cryptocurrency research and **paper-only** portfolio replay. Live trading, withdrawals and account-permission changes are prohibited.

**Project control and action ledger:** [PROJECT_CONTROL.md](PROJECT_CONTROL.md) — mandatory project rules, execution plan, decisions and append-only action history. Read it before any project action.

## Current operational status — 2026-12-22

The repository is in a manager-first freeze. The ChatGPT Automation **«مدیر اجرایی ساده Price_bot»** has been configured but is **PAUSED**. No new programmer/reviewer tools have been connected or tested.

Two top-level workflow files are retained in the owner-authorized assistant/Pullfrog PR:
- `.github/workflows/control_center_tests.yml` — CI guard for pull requests/manual dispatch; no schedule and no PAPER execution.
- `.github/workflows/pullfrog.yml` — manual-only Pullfrog read-only trial; exact confirmation `RUN_READ_ONLY_TEST`; no event trigger, schedule, provider secret, shell or code-push permission. It remains inactive until the owner installs the Pullfrog GitHub App and the workflow reaches the default branch.

The Bale agent and operational workflows are archived and cannot be triggered from the top-level workflows directory:
- `.github/workflows/_disabled/ai-review.yml` — legacy Groq assistant workflow.
- `.github/workflows/_disabled/automated_regime_paper.yml` — scheduled research/PAPER workflow, paused.

- `.github/workflows/_disabled/groq_no_tools_check.yml` — provider diagnostic workflow, paused.

The legacy Groq assistant is preserved at `archive/disabled_agents/groq_agent.py`. The complete Bale components are archived: `archive/disabled_agents/bale/bale_chat.yml`, `archive/disabled_agents/bale/bale_gateway.py`, `archive/disabled_agents/bale/bale_schedule_watchdog.yml`, `archive/disabled_agents/bale/bale_state.json`, and `archive/disabled_agents/bale/test_bale_gateway.py`. `scripts/bale_gateway.py` is an inert stub with no polling or network capability. No source code has been permanently deleted.

## Retained components

- `scripts/control_center.py` is a legacy code-based manager and is not the new executive manager.
- The Bale bot implementation is fully archived and inactive; no Bale polling, notification or command execution is available. The retained PAPER report builder has its legacy Bale transport disabled and fails closed if called.
- The old Groq-based control center is not the new executive manager; role labels in `control_center/config/agents.json` do not create independent agents.

## Safety and recovery

- PAPER ONLY; no live orders, withdrawals, transfers or account-permission changes.
- No automatic purchases, subscriptions or paid API usage. Stop when a free quota ends or billing is required.
- Before any future action, read all five mandatory documents from `main`: `PROJECT_CONTROL.md`, `PROJECT_PLAN.md`, `docs/STATE.md`, `docs/PLAN.md`, and `docs/CURRENT_TASK.md`.
- Do not restore Bale. Restore any other archived workflow only by a separate PR after manager acceptance and independent review. Do not re-enable all archived workflows together.
- See [docs/EXECUTIVE_MANAGER.md](docs/EXECUTIVE_MANAGER.md) and [docs/WORKFLOW_CATALOG.md](docs/WORKFLOW_CATALOG.md).

## Main entry points

| Responsibility | Entry point / status |
|---|---|
| Executive manager | ChatGPT Automation «مدیر اجرایی Price_bot» — PAUSED |
| CI guard | `.github/workflows/control_center_tests.yml` — PR/manual only, no schedule |
| Pullfrog trial | `.github/workflows/pullfrog.yml` — manual confirmation only; not active until App installation and default-branch availability |
| Archived Groq assistant | `archive/disabled_agents/groq_agent.py` |
| Archived Bale agent | `archive/disabled_agents/bale/` |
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
