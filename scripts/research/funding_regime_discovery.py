#!/usr/bin/env python3
"""Funding-strategy discovery using funding settlements plus matched perp prices.

Funding strategies are not passed through candle adapters. Their funding
cashflows and directional mark-to-market are evaluated on matched OHLCV data.
"""
import csv
import inspect
import json
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

ROOT = Path(".")
OUT = ROOT / "funding-regime-discovery-report"
FOLDS = ((0.50, 0.65), (0.65, 0.80), (0.80, 0.90))
FINAL_SPLIT = 0.90
REGIMES = ("TREND_UP", "TREND_DOWN", "RANGE_LOW", "RANGE_HIGH")
MIN_TRAIN_TRADES = 4
MIN_TRAIN_PASSES = 2
MIN_ROLLING_TRADES = 6
MIN_FINAL_TRADES = 2
MAX_DD_TRAIN = 0.35
MAX_DD_FINAL = 0.20
MAX_CANDIDATES = 2
MAX_OVERLAP = 0.50
SPREAD_BPS = 2.0
SLIPPAGE_BPS = 3.0
COST_STRESS = 3.0
FEE = {"aster": 0.0006, "hyperliquid": 0.0006, "kucoin": 0.0006, "wallex": 0.0026}


def modules():
    sys.path.insert(0, str(ROOT / "scripts" / "research"))
    import exclusive_regime_portfolio as base
    import multi_asset_regime_discovery as candle_universe
    from candidate_validation import select_diverse_regime_candidates
    return base, candle_universe, select_diverse_regime_candidates


def result_events(result, records):
    events = list(getattr(result, "events", []) or [])
    pos = getattr(result, "open_position", None)
    if pos and pos.get("entry_t") is not None and records:
        events.append({
            "entry_t": int(pos["entry_t"]),
            "exit_t": int(records[-1]["t"]),
            "side": pos.get("side", "SHORT"),
            "open": True,
        })
    return events


def leverage_for(func, params):
    if "leverage" in params:
        return float(params["leverage"])
    parameter = inspect.signature(func).parameters.get("leverage")
    return float(parameter.default) if parameter and parameter.default is not inspect.Parameter.empty else 1.0


def convert_events(events, rates, candles, labels, venue, leverage, start_i, end_i):
    times = np.asarray([int(x["t"]) for x in candles], dtype=np.int64)
    out = []
    end_i = min(end_i, len(candles))
    for raw in events:
        try:
            entry_t = int(raw["entry_t"])
            # dict.get evaluates its default eagerly; avoid indexing an empty funding list.
            fallback_exit_t = rates[-1]["t"] if rates else candles[-1]["t"]
            exit_t = int(raw["exit_t"] if raw.get("exit_t") is not None else fallback_exit_t)
            side = raw.get("side", "SHORT")
            if side not in ("LONG", "SHORT"):
                continue
            a = int(np.searchsorted(times, entry_t, side="right") - 1)
            b = int(np.searchsorted(times, exit_t, side="right") - 1)
            if a < start_i or a >= end_i or a < 0:
                continue
            b = min(max(a, b), end_i - 1)
            regime = labels.get(int(times[a]), "TRANSITION")
            if regime not in REGIMES:
                continue
            regime_closed = False
            for j in range(a + 1, b + 1):
                if labels.get(int(times[j]), "TRANSITION") != regime:
                    b = j - 1
                    regime_closed = True
                    break
            if b <= a:
                continue
            entry_price = float(candles[a]["c"])
            exit_price = float(candles[b]["c"])
            side_sign = 1.0 if side == "LONG" else -1.0
            price_pnl = side_sign * (exit_price - entry_price) / entry_price * leverage
            funding_sum = sum(
                float(row["rate"]) for row in rates
                if entry_t < int(row["t"]) <= int(times[b])
            )
            funding_pnl = -side_sign * funding_sum * leverage
            still_open = bool(raw.get("open", False)) and not regime_closed and b == end_i - 1
            one_side_cost = (FEE[venue] + (SPREAD_BPS + SLIPPAGE_BPS) / 20000.0) * leverage
            round_trip_cost = (2.0 * FEE[venue] + (SPREAD_BPS + SLIPPAGE_BPS) / 10000.0) * leverage
            out.append({
                "entry_i": a, "exit_i": b, "entry_t": entry_t, "exit_t": int(times[b]),
                "side": side, "regime": regime, "gross": price_pnl + funding_pnl,
                "entry_price": entry_price, "exit_price": exit_price, "leverage": leverage,
                "cost": one_side_cost if still_open else round_trip_cost,
                "open": still_open, "strategy_event": raw,
            })
        except Exception:
            continue
    return out



def rebase_segment(event, rates, candles, start_i, end_i, leverage, venue, cost_side):
    """Mark a continuing funding position from a fold boundary."""
    start_t = int(candles[start_i]["t"])
    end_t = int(candles[end_i]["t"])
    entry_price = float(candles[start_i]["c"])
    exit_price = float(candles[end_i]["c"])
    side_sign = 1.0 if event["side"] == "LONG" else -1.0
    price_pnl = side_sign * (exit_price - entry_price) / entry_price * leverage
    funding_sum = sum(float(x["rate"]) for x in rates if start_t < int(x["t"]) <= end_t)
    funding_pnl = -side_sign * funding_sum * leverage
    one_side = (FEE[venue] + (SPREAD_BPS + SLIPPAGE_BPS) / 20000.0) * leverage
    round_trip = (2.0 * FEE[venue] + (SPREAD_BPS + SLIPPAGE_BPS) / 10000.0) * leverage
    cost = {"entry": one_side, "exit": one_side, "none": 0.0, "round_trip": round_trip}[cost_side]
    return {
        **event, "entry_i": start_i, "exit_i": end_i, "entry_t": start_t,
        "exit_t": end_t, "entry_price": entry_price, "exit_price": exit_price,
        "gross": price_pnl + funding_pnl, "cost": cost,
        "open": cost_side == "none",
        "carry_from_training": cost_side in ("none", "exit"),
        "leverage": leverage,
    }

def metrics(events, cost_multiplier=1.0):
    returns = [float(x["gross"]) - float(x["cost"]) * cost_multiplier for x in events]
    if not returns:
        return {"trades": 0, "return": 0.0, "max_drawdown": 0.0,
                "profit_factor": 0.0, "win_rate": 0.0, "expectancy": 0.0}
    equity = peak = 1.0
    drawdown = 0.0
    for value in returns:
        equity *= max(1e-8, 1.0 + value)
        peak = max(peak, equity)
        drawdown = max(drawdown, (peak - equity) / peak)
    wins = sum(x for x in returns if x > 0)
    losses = abs(sum(x for x in returns if x < 0))
    return {
        "trades": len(returns), "return": equity - 1.0, "max_drawdown": drawdown,
        "profit_factor": wins / losses if losses > 1e-12 else (999.0 if wins > 0 else 0.0),
        "win_rate": sum(x > 0 for x in returns) / len(returns),
        "expectancy": float(np.mean(returns)),
    }


def run_strategy(func, params, rates):
    result = func(rates, **params)
    return result_events(result, rates)


def evaluate_candidate(func, params, candles, rates, labels, venue, leverage):
    output = []
    n = len(candles)
    for fold_no, (train_frac, test_frac) in enumerate(FOLDS, 1):
        train_end = int(n * train_frac)
        test_end = int(n * test_frac)
        end_t = int(candles[test_end - 1]["t"])
        prefix_rates = [x for x in rates if int(x["t"]) <= end_t]
        raw_events = run_strategy(func, params, prefix_rates)
        whole = convert_events(raw_events, prefix_rates, candles, labels, venue,
                               leverage, 0, test_end)
        train_by_regime = {}
        oos_by_regime = {}
        for regime in REGIMES:
            train_events = []
            oos_events = []
            for event in whole:
                if event["regime"] != regime:
                    continue
                if int(event["entry_i"]) < train_end:
                    if int(event["exit_i"]) >= train_end:
                        train_events.append(rebase_segment(
                            event, prefix_rates, candles, int(event["entry_i"]),
                            train_end - 1, leverage, venue, "entry",
                        ))
                        oos_events.append(rebase_segment(
                            event, prefix_rates, candles, train_end - 1,
                            int(event["exit_i"]), leverage, venue,
                            "none" if event.get("open", False) else "exit",
                        ))
                    else:
                        train_events.append(event)
                else:
                    oos_events.append(event)
            train_by_regime[regime] = train_events
            oos_by_regime[regime] = oos_events
        output.append({"fold": fold_no, "train": train_by_regime, "oos": oos_by_regime})
    return output


def main():
    base, universe, select_diverse = modules()
    registry = base.load_registry()
    series_list = [
        x for x in universe.discover_series()
        if x["venue"] != "wallex" and x["timeframe"] == "4h"
        and universe.funding_for_series(x)
    ]
    if not series_list:
        raise SystemExit("No matched 4h funding and OHLCV series")
    OUT.mkdir(parents=True, exist_ok=True)
    diagnostics = []
    promoted = []
    rolling_oos_selected = []
    tested_series = []
    variants_total = sum(len(registry.expand_param_grid(g)) for _, (_, g) in registry.FUNDING_STRATS.items())
    print("FUNDING_SERIES", len(series_list), "STRATEGIES", len(registry.FUNDING_STRATS),
          "VARIANTS", variants_total, flush=True)

    for s_no, series in enumerate(series_list, 1):
        diag_start = len(diagnostics)
        promoted_start = len(promoted)
        selected_start = len(rolling_oos_selected)
        candles = series["data"]
        rates = universe.funding_for_series(series)
        if len(rates) < 80:
            print("FUNDING_SERIES_SKIPPED_SHORT", series["key"], len(rates), flush=True)
            continue
        venue = series["venue"]
        labels = base.classify_regimes(candles)
        candidates_by_regime = defaultdict(list)
        errors = 0
        print("FUNDING_SERIES_START", s_no, "/", len(series_list), series["key"],
              "funding_rows", len(rates), flush=True)

        for name, (func, grid) in registry.FUNDING_STRATS.items():
            combos = registry.expand_param_grid(grid)
            for variant_no, params in enumerate(combos, 1):
                variant = f"{name}#{variant_no}"
                leverage = leverage_for(func, params)
                try:
                    folds = evaluate_candidate(func, params, candles, rates, labels, venue, leverage)
                    for regime in REGIMES:
                        rolling = []
                        train_passes = 0
                        for fold in folds:
                            tr = fold["train"][regime]
                            oos = fold["oos"][regime]
                            if (len(tr) >= MIN_TRAIN_TRADES
                                and metrics(tr, 1.0)["return"] > 0
                                and metrics(tr, COST_STRESS)["return"] > 0
                                and metrics(tr, 1.0)["max_drawdown"] < MAX_DD_TRAIN):
                                train_passes += 1
                            rolling.extend(oos)
                        m1, m3 = metrics(rolling, 1.0), metrics(rolling, COST_STRESS)
                        row = {
                            "series_key": series["key"], "venue": venue, "symbol": series["symbol"],
                            "regime": regime, "strategy": name, "variant": variant,
                            "params": params, "leverage": leverage, "train_pass_folds": train_passes,
                            "rolling_1x": m1, "rolling_3x": m3, "rolling_events": rolling,
                        }
                        diagnostics.append({
                            "series_key": series["key"], "venue": venue, "symbol": series["symbol"],
                            "regime": regime, "strategy": name, "variant": variant,
                            "params": json.dumps(params, sort_keys=True), "leverage": leverage,
                            "train_pass_folds": train_passes, "rolling_trades": m1["trades"],
                            "rolling_return_1x": m1["return"], "rolling_return_3x": m3["return"],
                            "rolling_pf": m1["profit_factor"], "status": "SCREENED", "reason": "",
                        })
                        if train_passes >= MIN_TRAIN_PASSES:
                            candidates_by_regime[regime].append(row)
                except Exception as exc:
                    errors += 1
                    diagnostics.append({"series_key": series["key"], "venue": venue,
                        "symbol": series["symbol"], "strategy": name, "variant": variant,
                        "status": "EXECUTION_ERROR", "reason": repr(exc)[:220]})

        cut = int(len(candles) * FINAL_SPLIT)
        final_rates = rates
        series_passes = 0
        for regime, pool in candidates_by_regime.items():
            selected = select_diverse(
                pool, max_candidates=MAX_CANDIDATES, max_trade_overlap=MAX_OVERLAP,
                min_trades=MIN_ROLLING_TRADES, min_return=0.0, min_profit_factor=1.05,
            )
            for candidate in selected:
                rolling_oos_selected.append({
                    "series_key": series["key"], "venue": venue, "symbol": series["symbol"],
                    "regime": regime, "strategy": candidate["strategy"], "variant": candidate["variant"],
                    "params": candidate["params"], "leverage": candidate["leverage"],
                    "selection_score": float(candidate.get("selection_score", 0.0)),
                    "rolling_1x": candidate["rolling_1x"], "rolling_3x": candidate["rolling_3x"],
                    "rolling_events": candidate["rolling_events"],
                })
                func = registry.FUNDING_STRATS[candidate["strategy"]][0]
                raw = run_strategy(func, candidate["params"], final_rates)
                whole_final = convert_events(
                    raw, final_rates, candles, labels, venue, candidate["leverage"], 0, len(candles)
                )
                final_events = []
                for event in whole_final:
                    if event["regime"] != regime:
                        continue
                    if int(event["entry_i"]) < cut:
                        if int(event["exit_i"]) >= cut:
                            final_events.append(rebase_segment(
                                event, final_rates, candles, cut - 1, int(event["exit_i"]),
                                candidate["leverage"], venue,
                                "none" if event.get("open", False) else "exit",
                            ))
                    else:
                        final_events.append(event)
                f1, f3 = metrics(final_events, 1.0), metrics(final_events, COST_STRESS)
                reasons = []
                if f1["trades"] < MIN_FINAL_TRADES: reasons.append("INSUFFICIENT_FINAL_HOLDOUT")
                if f1["return"] <= 0: reasons.append("FINAL_NET_1X")
                if f3["return"] <= 0: reasons.append("FINAL_NET_3X")
                if f1["max_drawdown"] >= MAX_DD_FINAL: reasons.append("FINAL_DRAWDOWN")
                status = "FINAL_HOLDOUT_PASS" if not reasons else "FINAL_HOLDOUT_REJECTED"
                if not reasons:
                    series_passes += 1
                    promoted.append({
                        "series_key": series["key"], "venue": venue, "symbol": series["symbol"],
                        "regime": regime, "strategy": candidate["strategy"], "variant": candidate["variant"],
                        "params": candidate["params"], "leverage": candidate["leverage"],
                        "rolling_1x": candidate["rolling_1x"], "rolling_3x": candidate["rolling_3x"],
                        "final_1x": f1, "final_3x": f3,
                    })
                for d in reversed(diagnostics):
                    if (d.get("series_key") == series["key"] and d.get("regime") == regime
                            and d.get("strategy") == candidate["strategy"]
                            and d.get("variant") == candidate["variant"]):
                        d["status"] = status
                        d["reason"] = ";".join(reasons)
                        d["final_trades"] = f1["trades"]
                        d["final_return_1x"] = f1["return"]
                        d["final_return_3x"] = f3["return"]
                        break
        tested_series.append({"series_key": series["key"], "funding_rows": len(rates),
                              "execution_errors": errors, "final_holdout_passes": series_passes})
        with (OUT / "candidate_diagnostics.partial.jsonl").open("a", encoding="utf-8") as f:
            for item in diagnostics[diag_start:]:
                f.write(json.dumps(item, default=str) + "\n")
        with (OUT / "promoted_candidates.partial.jsonl").open("a", encoding="utf-8") as f:
            for item in promoted[promoted_start:]:
                f.write(json.dumps(item, default=str) + "\n")
        with (OUT / "rolling_oos_selected.partial.jsonl").open("a", encoding="utf-8") as f:
            for item in rolling_oos_selected[selected_start:]:
                f.write(json.dumps(item, default=str) + "\n")
        (OUT / "progress.json").write_text(json.dumps({
            "completed_series": len(tested_series),
            "total_series": len(series_list),
            "last_series": series["key"],
            "diagnostic_rows": len(diagnostics),
            "final_holdout_passes": len(promoted),
            "rolling_oos_selected": len(rolling_oos_selected),
        }, indent=2), encoding="utf-8")
        print("FUNDING_SERIES_DONE", series["key"], "passes", series_passes,
              "errors", errors, flush=True)

    fields = sorted({key for row in diagnostics for key in row})
    with (OUT / "candidate_diagnostics.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        for row in diagnostics:
            writer.writerow({k: json.dumps(v, default=str) if isinstance(v, (dict, list)) else v
                             for k, v in row.items()})
    (OUT / "funding_strategy_library.json").write_text(
        json.dumps({"mode": "RESEARCH_CANDIDATES_ONLY", "rolling_oos_selected": rolling_oos_selected, "final_holdout_promoted": promoted},
                   indent=2, default=str), encoding="utf-8"
    )
    summary = {
        "mode": "FUNDING_REGIME_DISCOVERY",
        "series_tested": tested_series,
        "funding_strategies": len(registry.FUNDING_STRATS),
        "parameter_variants": variants_total,
        "rolling_oos_selected_count": len(rolling_oos_selected),
        "final_holdout_pass_count": len(promoted),
        "limitations": [
            "Funding strategies are evaluated separately from candle strategies.",
            "Funding cashflows and directional price PnL are both included using matched 4h closes.",
            "Wallex is excluded because no historical funding settlement series is catalogued.",
            "This is candidate discovery, not combined portfolio approval or paper activation.",
        ],
    }
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2, default=str), encoding="utf-8")
    print("FUNDING_DISCOVERY_COMPLETE", "series", len(tested_series),
          "promoted", len(promoted), flush=True)


if __name__ == "__main__":
    main()
