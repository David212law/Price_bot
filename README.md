# Price_bot

**Current purpose:** automated, regime-aware cryptocurrency research and **paper-only** portfolio replay.

**Project control and action ledger:** [PROJECT_CONTROL.md](PROJECT_CONTROL.md) — mandatory project rules, execution plan, decisions, and the append-only action history. Read it before any project action.

The current architecture uses one central Bale control-center workflow. It receives Bale commands, invokes the central AI manager, monitors approved GitHub workflows, and sends PAPER completion and daily reports. No separate reporting or watchdog workflow remains active.

## Current architecture

```text
Bale commands + scheduled polling
  -> bale_chat.yml (only active Bale workflow)
  -> bale_gateway.py
  -> control_center.py (central AI commander)
  -> repository search/read + approved test/PAPER dispatch + workflow monitoring

automated_regime_paper.yml (scheduled every 4 hours)
  -> automated_regime_paper.py
  -> regime-aware walk-forward selection
  -> fee/slippage/funding-aware PAPER replay
  -> research artifacts
  -> workflow_run event to bale_chat.yml
  -> PAPER trade notifications and daily digest sent by the same central Bale workflow

control_center_tests.yml
  -> core regression and provider-diagnostic tests
```

## Operating and safety rules

- **Paper only.** The automated research engine does not submit exchange orders.
- No live trading, withdrawals, or account-permission changes are authorized by this repository workflow.
- `bale_chat.yml` is the only active workflow that polls Bale and the only active workflow that sends Bale reports.
- The PAPER reporting code is a helper invoked by the central Bale workflow; it has no independent schedule or workflow.
- No separate watchdog workflow is active. The central manager can inspect workflow status when requested.
- Research/benchmark workflows and standalone provider smoke workflows are archived under `.github/workflows/_disabled/`; they are not prerequisites for the routine paper cycle.
- Historical code, provider smoke scripts, and retired reporting/watchdog helpers are retained under `archive/` or `.github/workflows/_disabled/` where useful.
- Results must be evaluated separately by exchange and market. Historical backtest figures do not guarantee future results.

## Main entry points

| Responsibility | Entry point |
|---|---|
| Bale command ingress and reports | `.github/workflows/bale_chat.yml` |
| AI control center | `scripts/bale_gateway.py`, `scripts/control_center.py` |
| Scheduled research and paper replay | `.github/workflows/automated_regime_paper.yml`, `scripts/research/automated_regime_paper.py` |
| Core PAPER dependencies | `requirements-paper.txt` |
| Strategy registry | `recovered_strategies/library/registry.py` |
| PAPER report helper (central workflow only) | `scripts/trade_reporting_agent.py` |
| Core regression tests | `.github/workflows/control_center_tests.yml`, `tests/` |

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
