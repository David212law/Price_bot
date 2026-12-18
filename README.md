# Price_bot

**Current purpose:** automated, regime-aware cryptocurrency research and **paper-only** portfolio replay.

**Project control and action ledger:** [PROJECT_CONTROL.md](PROJECT_CONTROL.md) — mandatory project rules, execution plan, decisions, and the append-only action history. Read it before any project action.

The current architecture has five active GitHub Actions workflows: the central Bale control center, its fail-closed schedule watchdog, the scheduled PAPER research cycle, core regression tests, and a Groq provider-compatibility diagnostic. The watchdog only dispatches the existing Bale poller when it is stale; it is not a second bot or a trading workflow.

## Current architecture

```text
Bale commands + scheduled polling
  -> .github/workflows/bale_chat.yml (central Bale poller; every 5 minutes)
  -> scripts/bale_gateway.py
  -> scripts/control_center.py (central AI commander)
  -> repository search/read + approved test/PAPER dispatch + workflow monitoring

.github/workflows/bale_schedule_watchdog.yml (every 5 minutes at minute 4/9/14/...)
  -> five-document fail-closed preflight
  -> inspect the latest bale_chat.yml run
  -> dispatch only the existing bale_chat.yml when stale (>12 minutes)

.github/workflows/automated_regime_paper.yml (scheduled research and PAPER replay)
  -> scripts/research/automated_regime_paper.py
  -> regime-aware walk-forward selection
  -> fee/slippage/funding-aware PAPER replay
  -> research artifacts
  -> workflow_run event to bale_chat.yml
  -> PAPER notifications and daily digest sent by the central Bale workflow

.github/workflows/control_center_tests.yml
  -> core regression tests and provider-diagnostic regression coverage

.github/workflows/groq_no_tools_check.yml
  -> gated Groq no-tools, synthetic tool-call/follow-up, and read-only Z.ai fallback compatibility probes
```

## Operating and safety rules

- **Paper only.** The automated research engine does not submit exchange orders.
- No live trading, withdrawals, or account-permission changes are authorized by this repository workflow.
- `bale_chat.yml` is the only active workflow that polls Bale and the only active workflow that sends Bale reports.
- The PAPER reporting code is a helper invoked by the central Bale workflow; it has no independent schedule or workflow.
- `bale_schedule_watchdog.yml` is active and only dispatches the existing `bale_chat.yml` when the poller is stale; it never creates a replacement bot or starts PAPER research.
- `groq_no_tools_check.yml` is an opt-in/push-scoped provider diagnostic. Its synthetic tool is validated but never executed; it does not dispatch other workflows or place orders.
- Research/benchmark workflows and standalone provider smoke workflows are archived under `.github/workflows/_disabled/`; they are not prerequisites for the routine paper cycle.
- Historical code, provider smoke scripts, and retired reporting/watchdog helpers are retained under `archive/` or `.github/workflows/_disabled/` where useful.
- Results must be evaluated separately by exchange and market. Historical backtest figures do not guarantee future results.

## Main entry points

| Responsibility | Entry point |
|---|---|
| Bale command ingress and reports | `.github/workflows/bale_chat.yml` |\n| Bale poller liveness watchdog | `.github/workflows/bale_schedule_watchdog.yml` |
| AI control center | `scripts/bale_gateway.py`, `scripts/control_center.py` |
| Scheduled research and paper replay | `.github/workflows/automated_regime_paper.yml`, `scripts/research/automated_regime_paper.py` |
| Core PAPER dependencies | `requirements-paper.txt` |
| Strategy registry | `recovered_strategies/library/registry.py` |
| PAPER report helper (central workflow only) | `scripts/trade_reporting_agent.py` |
| Core regression tests | `.github/workflows/control_center_tests.yml`, `tests/` |\n| Groq provider compatibility diagnostic | `.github/workflows/groq_no_tools_check.yml` |

## Simplification plan

See [docs/ARCHITECTURE_SIMPLIFICATION_AUDIT.md](docs/ARCHITECTURE_SIMPLIFICATION_AUDIT.md) for the component audit, implemented simplification decisions, safety constraints, and remaining validation items.

See [KNOWN_LIMITATIONS.md](KNOWN_LIMITATIONS.md) for known research limitations. That document contains historical test results and should not be read as a current performance report.

## License

MIT License — see [LICENSE](LICENSE).


## پروژه‌های مستقل این ریپو

این مخزن یک ریپوی چندپروژه‌ای است؛ هر پروژه محدوده فایل و دفتر کنترل مستقل دارد:

- **Price_bot:** پروژه پژوهش معاملاتی PAPER؛ دفتر آن [PROJECT_CONTROL.md](PROJECT_CONTROL.md) است.
- **ساسان مهرگان:** پروژه رسانه‌ای مستقل؛ نقطه ورود [projects/sasan_mehregan_media/README.md](projects/sasan_mehregan_media/README.md) و دفتر اهداف و برنامه [projects/sasan_mehregan_media/PROJECT_CONTROL.md](projects/sasan_mehregan_media/PROJECT_CONTROL.md) است.

قواعد جداسازی: فایل‌ها، داده‌ها، گردش‌کارها و تصمیم‌های هر پروژه نباید با پروژه دیگر مخلوط شوند. مرکز فرماندهی مشترک صرفاً نقش هماهنگی دارد. اتصال اجرایی پروژه رسانه به مرکز فرماندهی هنوز جداگانه بررسی و تأیید نشده است.
