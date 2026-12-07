# Regime-aware research and paper simulation

The research-branch workflow evaluates the recovered candle strategy registry on
Aster, Hyperliquid and KuCoin BTC 4h history. It uses a chronological 70/30 split,
ranks strategy variants per regime on the first 70%, and tests selected variants
on the final 30%. Families are diversified and only positive out-of-sample
candidates are emitted as historical paper allocations.

Cost model: taker fee 0.06% per side; round-trip spread 2 bps; slippage 3 bps;
funding carry 1 bp per 8h. All can be overridden with workflow environment
variables. Cost stress scenarios are 1x, 1.5x, 2x and 3x.

Strategies exposing fee_multiplier are called with zero internal fee and receive
the configured fee explicitly. Legacy strategies retain their internal fee;
the runner adds spread, slippage and funding overlays, avoiding automatic
double-counting.

For Bale notifications, add repository Actions secrets named
BALE_BOT_TOKEN and BALE_CHAT_ID. The token and chat ID are never committed.

Safety: paper-only, no exchange order API or trading credentials. This is a
historical OOS trade-return simulation, not live order-book execution. Wallex is
excluded until known zero-volume, gap and close-mismatch anomalies are normalized.


Automation note: push-triggered runs work on this research branch. GitHub only starts scheduled workflows from the repository default branch; because the default/production branch is intentionally untouched, the 4-hour schedule will not become active until this workflow is reviewed and merged into the default branch. Manual dispatch and research-branch push runs remain available meanwhile.
