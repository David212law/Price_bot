# Price_bot

**Current purpose:** automated, regime-aware cryptocurrency research and **paper-only** portfolio replay.

The current main branch is organized around one scheduled research/paper path, one AI command center, and separate send-only monitoring/reporting services. Older bot fleets, backtests, and performance claims in the repository are historical material and must not be interpreted as current live-trading status or verified current profitability.

## Current architecture

```text
Bale commands
  -> bale_chat.yml (the only Bale polling workflow)
  -> bale_gateway.py
  -> control_center.py (central AI commander)
  -> repository search/read + approved test/PAPER dispatch + workflow monitoring

automated_regime_paper.yml (scheduled every 4 hours)
  -> automated_regime_paper.py
  -> requirements-paper.txt (pinned direct dependencies)
  -> CCXT + Wallex market data
  -> recovered strategy registry
  -> regime-aware walk-forward selection
  -> fee/slippage/funding-aware PAPER replay
  -> research artifacts

paper artifacts
  -> trade_reporting_agent.yml (send-only Bale reporting)

control_center_watchdog.yml
  -> health monitoring and bounded diagnostic retry
```

## Operating and safety rules

- **Paper only.** The automated research engine does not submit exchange orders.
- No live trading, withdrawals, or account-permission changes are authorized by this repository workflow.
- `bale_chat.yml` is the only workflow allowed to poll Bale updates. Reporting and watchdog workflows are send-only.
- The independent repository agent is separately maintained and is not part of routine simplification work.
- Research/benchmark workflows using VectorBT, Backtrader, NautilusTrader, Freqtrade, Optuna, or ruptures are archived under `.github/workflows/_disabled/` unless explicitly re-enabled after review. They are not prerequisites for the routine paper cycle.
- Results must be evaluated separately by exchange and market. Historical backtest figures do not guarantee future results.

## Main entry points

| Responsibility | Entry point |
|---|---|
| Bale command ingress | `.github/workflows/bale_chat.yml` |
| AI control center | `scripts/bale_gateway.py`, `scripts/control_center.py` |
| Scheduled research and paper replay | `.github/workflows/automated_regime_paper.yml`, `scripts/research/automated_regime_paper.py` |
| Core PAPER dependencies | `requirements-paper.txt` |
| Strategy registry | `recovered_strategies/library/registry.py` |
| Trade notifications and daily digest | `.github/workflows/trade_reporting_agent.yml`, `scripts/trade_reporting_agent.py` |
| Health monitoring | `.github/workflows/control_center_watchdog.yml`, `scripts/control_center_watchdog.py` |
| Core regression tests | `.github/workflows/control_center_tests.yml`, `tests/` |
| Central monitoring and safe dispatch | `scripts/control_center.py` (approved workflow dispatch + run/job status) |

## Simplification plan

See [docs/ARCHITECTURE_SIMPLIFICATION_AUDIT.md](docs/ARCHITECTURE_SIMPLIFICATION_AUDIT.md) for the component audit, implemented simplification decisions, safety constraints, and remaining validation items.

See [KNOWN_LIMITATIONS.md](KNOWN_LIMITATIONS.md) for known research limitations. That document contains historical test results and should not be read as a current performance report.

## License

MIT License — see [LICENSE](LICENSE).
