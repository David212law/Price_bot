"""Exact-candidate walk-forward validation and regime ensemble selection.

This module deliberately does not choose only the winner from each training fold.
Every candidate is evaluated independently in every rolling OOS window.
"""
from collections import defaultdict

REGIMES = ("TREND_UP", "TREND_DOWN", "RANGE_LOW", "RANGE_HIGH")


def evaluate_candidate_folds(
    data, labels, func, params, venue, rates, folds,
    extract_events, regime_events, apply_protection, metrics, one_side_cost=0.0,
):
    """Return train and OOS metrics for this exact variant in every fold.

    The strategy is evaluated on a prefix ending at the fold's test endpoint.
    Events are then clipped into the train and OOS windows. This preserves
    indicator warm-up while preventing any later fold from being used.
    """
    results = []
    n = len(data)
    for fold_no, (train_fraction, test_fraction) in enumerate(folds, 1):
        train_end = int(n * train_fraction)
        test_end = int(n * test_fraction)
        if train_end < 2 or test_end <= train_end:
            continue
        prefix = data[:test_end]
        raw = extract_events(func, prefix, params)
        ts = {int(row["t"]): i for i, row in enumerate(prefix)}
        by_regime = {}
        for regime in REGIMES:
            # Build the trade path once across the whole fold, then split PnL
            # at the train/OOS boundary. This carries an already-open position
            # into OOS instead of silently dropping it from rolling evidence.
            whole_events = regime_events(
                raw, prefix, labels, regime, 0, test_end, ts=ts
            )
            whole_events = apply_protection(whole_events, prefix)
            train_events = []
            oos_events = []
            for event in whole_events:
                if int(event["entry_i"]) < train_end:
                    train_event = dict(event)
                    if int(train_event["exit_i"]) >= train_end:
                        train_event.update({
                            "exit_i": train_end - 1,
                            "exit_t": int(prefix[train_end - 1]["t"]),
                            "exit_price": float(prefix[train_end - 1]["c"]),
                            "exit_reason": "FOLD_MARK_TO_MARKET",
                            "open": True,
                            "cost_override": float(one_side_cost),
                        })
                    train_events.append(train_event)
                    if int(event["exit_i"]) >= train_end:
                        carry = dict(event)
                        carry.update({
                            "entry_i": train_end - 1,
                            "entry_t": int(prefix[train_end - 1]["t"]),
                            "entry_price": float(prefix[train_end - 1]["c"]),
                            "carry_from_training": True,
                            "cost_override": 0.0 if bool(event.get("open", False)) else float(one_side_cost),
                        })
                        oos_events.append(carry)
                else:
                    if int(event["entry_i"]) < test_end:
                        oos_events.append(dict(event))
            by_regime[regime] = {
                "train": metrics(train_events, venue, rates, 1.0),
                "train_3x": metrics(train_events, venue, rates, 3.0),
                "oos": metrics(oos_events, venue, rates, 1.0),
                "oos_3x": metrics(oos_events, venue, rates, 3.0),
                "oos_events": oos_events,
            }
        results.append({
            "fold": fold_no,
            "train_end": train_end,
            "test_end": test_end,
            "regimes": by_regime,
        })
    return results


def _occupied(event):
    start = int(event.get("entry_i", 0))
    end = int(event.get("exit_i", start))
    if end < start:
        return set()
    return set(range(start, end + 1))


def trade_overlap(left_events, right_events):
    """Jaccard overlap of occupied bars for candidates on the same series."""
    left = set()
    right = set()
    for event in left_events:
        left.update(_occupied(event))
    for event in right_events:
        right.update(_occupied(event))
    union = left | right
    return len(left & right) / len(union) if union else 0.0


def select_diverse_regime_candidates(
    candidates, max_candidates=3, max_trade_overlap=0.50,
    min_trades=8, min_return=0.0, min_profit_factor=1.05,
):
    """Greedily retain complementary candidates using rolling OOS only.

    Each candidate must provide:
      series_key, strategy, variant, regime, rolling_1x, rolling_3x,
      rolling_events.
    Candidate selection never reads final-holdout metrics.
    """
    eligible = []
    for item in candidates:
        m1 = item.get("rolling_1x", {})
        m3 = item.get("rolling_3x", {})
        if int(m1.get("trades", 0)) < min_trades:
            continue
        if float(m1.get("return", 0.0)) <= min_return:
            continue
        if float(m3.get("return", 0.0)) <= min_return:
            continue
        if float(m1.get("profit_factor", 0.0)) <= min_profit_factor:
            continue
        dd = float(m1.get("max_drawdown", 1.0))
        score = float(m3.get("expectancy", 0.0)) / (1.0 + dd)
        eligible.append((score, item))

    eligible.sort(
        key=lambda pair: (
            pair[0],
            float(pair[1].get("rolling_3x", {}).get("profit_factor", 0.0)),
            int(pair[1].get("rolling_1x", {}).get("trades", 0)),
        ),
        reverse=True,
    )

    selected = []
    for score, candidate in eligible:
        if len(selected) >= max_candidates:
            break
        same_series = [
            chosen for chosen in selected
            if chosen.get("series_key") == candidate.get("series_key")
        ]
        if any(
            trade_overlap(
                chosen.get("rolling_events", []),
                candidate.get("rolling_events", []),
            ) > max_trade_overlap
            for chosen in same_series
        ):
            continue
        selected.append({**candidate, "selection_score": score})
    return selected
