#!/usr/bin/env python3
"""Multi-asset, multi-timeframe candle strategy discovery.

Every exact strategy/parameter variant is evaluated in every rolling OOS fold.
The untouched final 10% is used only after rolling-OOS ensemble selection.
This stage discovers candidates; it does not activate a paper or live config.
"""
import argparse
import csv
import importlib
import json
import re
import sys
import types
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

ROOT = Path(".")
RAW = ROOT / "recovered_data"
NORMAL = ROOT / "recovered_data_normalized"
OUT = ROOT / "multi-asset-discovery-report"
FOLDS = ((0.50, 0.65), (0.65, 0.80), (0.80, 0.90))
FINAL_SPLIT = 0.90
REGIMES = ("TREND_UP", "TREND_DOWN", "RANGE_LOW", "RANGE_HIGH")
MIN_BARS = 180
MIN_TRAIN_TRADES = 8
MIN_TRAIN_PASSES = 2
MIN_ROLLING_TRADES = 8
MIN_FINAL_TRADES = 3
MAX_CANDIDATES_PER_SERIES_REGIME = 3
MAX_TRADE_OVERLAP = 0.50
MAX_DD_TRAIN = 0.35
MAX_DD_FINAL = 0.20
COST_STRESS = 3.0


def load_engine_modules():
    sys.path.insert(0, str(ROOT / "scripts" / "research"))
    import exclusive_regime_portfolio as base
    from candidate_validation import evaluate_candidate_folds, select_diverse_regime_candidates
    return base, evaluate_candidate_folds, select_diverse_regime_candidates


def venue_of(path):
    for venue in ("aster", "hyperliquid", "kucoin", "wallex"):
        if venue in [x.lower() for x in path.parts]:
            return venue
    return None


def timeframe_of(path):
    for part in reversed(path.parts[:-1]):
        if re.fullmatch(r"\d+(?:m|h|d|w)", part, re.I):
            return part.lower()
    match = re.search(r"(?:^|[_-])(\d+)(m|h|d|w)$", path.stem, re.I)
    return (match.group(1) + match.group(2).lower()) if match else None


def symbol_of(path):
    stem = path.stem
    stem = re.sub(r"[_-]\d+(?:m|h|d|w)$", "", stem, flags=re.I)
    return stem


def canonical_base(symbol):
    s = symbol.upper()
    s = re.sub(r"(?:USDTM|USDCM|USDTP|USDT|USDC|TMN|USD)$", "", s)
    return "BTC" if s == "XBT" else s


def series_key(venue, symbol, timeframe):
    base = canonical_base(symbol)
    # BTC/XBT aliases in these venues refer to the same underlying contract
    # when the normalized refresh file and recovered file use different names.
    if venue in ("aster", "hyperliquid", "kucoin") and base == "BTC":
        return f"{venue}:BTC:{timeframe}"
    return f"{venue}:{symbol.upper()}:{timeframe}"


def read_candles(path):
    raw = json.loads(path.read_text(encoding="utf-8"))
    rows = raw if isinstance(raw, list) else raw.get("candles", raw.get("data", []))
    dedup = {}
    invalid = 0
    units = set()
    for row in rows:
        try:
            t = int(row.get("t", row.get("time")))
            units.add("seconds" if t < 100000000000 else "milliseconds")
            if t < 100000000000:
                t *= 1000
            candle = {k: float(row[k]) for k in ("o", "h", "l", "c")}
            candle["v"] = float(row.get("v", 0.0))
            candle["t"] = t
            if (t <= 0 or min(candle["o"], candle["h"], candle["l"], candle["c"]) <= 0
                    or candle["v"] < 0 or candle["h"] < max(candle["o"], candle["l"], candle["c"])
                    or candle["l"] > min(candle["o"], candle["h"], candle["c"])):
                invalid += 1
                continue
            dedup[t] = candle
        except Exception:
            invalid += 1
    data = [dedup[t] for t in sorted(dedup)]
    return data, {"invalid_rows": invalid, "timestamp_units": sorted(units)}


def discover_series():
    # Normalized copies take precedence over their raw source counterpart.
    chosen = {}
    for priority, root in ((0, NORMAL), (1, RAW)):
        if not root.exists():
            continue
        for path in sorted(root.rglob("*.json")):
            if "funding" in path.name.lower():
                continue
            venue = venue_of(path)
            timeframe = timeframe_of(path)
            if not venue or not timeframe:
                continue
            symbol = symbol_of(path)
            key = series_key(venue, symbol, timeframe)
            if key not in chosen or priority < chosen[key][0]:
                chosen[key] = (priority, path, venue, symbol, timeframe, key)
    result = []
    for _, path, venue, symbol, timeframe, key in chosen.values():
        try:
            data, quality = read_candles(path)
            if len(data) >= MIN_BARS:
                result.append({"path": path, "venue": venue, "symbol": symbol,
                               "timeframe": timeframe, "key": key,
                               "data": data, "quality": quality})
            else:
                print("SERIES_SKIPPED_SHORT", key, len(data), flush=True)
        except Exception as exc:
            print("SERIES_LOAD_ERROR", str(path), repr(exc)[:180], flush=True)
    return sorted(result, key=lambda x: (x["venue"], x["timeframe"], x["symbol"]))


def read_funding_file(path):
    raw = json.loads(path.read_text(encoding="utf-8"))
    rows = raw if isinstance(raw, list) else raw.get("funding", raw.get("data", []))
    out = {}
    for row in rows:
        try:
            t = int(row.get("t", row.get("timepoint", row.get("time"))))
            if t < 100000000000:
                t *= 1000
            rate = float(row.get("rate", row.get("fundingRate")))
            if t > 0 and np.isfinite(rate) and abs(rate) <= 0.02:
                out[t] = rate
        except Exception:
            continue
    return [{"t": t, "rate": out[t]} for t in sorted(out)]


def funding_for_series(series):
    venue = series["venue"]
    if venue == "wallex":
        return []
    target = canonical_base(series["symbol"])
    candidates = []
    for priority, root in ((0, NORMAL / venue), (1, RAW / venue)):
        if not root.exists():
            continue
        for path in root.glob("*funding*.json"):
            name = path.stem.replace("_funding", "").replace("-funding", "")
            if canonical_base(name) == target:
                candidates.append((priority, path))
    if not candidates:
        return []
    candidates.sort(key=lambda x: x[0])
    try:
        return read_funding_file(candidates[0][1])
    except Exception as exc:
        print("FUNDING_LOAD_ERROR", str(candidates[0][1]), repr(exc)[:160], flush=True)
        return []


def train_pass(metrics_1x, metrics_3x):
    return (
        metrics_1x["trades"] >= MIN_TRAIN_TRADES
        and metrics_1x["return"] > 0
        and metrics_3x["return"] > 0
        and metrics_1x["profit_factor"] > 1.05
        and metrics_1x["max_drawdown"] < MAX_DD_TRAIN
    )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--venue", choices=("aster", "hyperliquid", "kucoin", "wallex"))
    args = parser.parse_args()
    base, evaluate_candidate_folds, select_diverse = load_engine_modules()
    registry = base.load_registry()
    series_list = [x for x in discover_series() if not args.venue or x["venue"] == args.venue]
    if not series_list:
        raise SystemExit("No eligible OHLCV series discovered")

    OUT.mkdir(parents=True, exist_ok=True)
    diagnostics = []
    promoted = []
    rolling_oos_selected = []
    series_reports = []
    total_variants = sum(len(registry.expand_param_grid(grid)) for _, (_, grid) in registry.CANDLE_STRATEGIES.items())
    print("SERIES_COUNT", len(series_list), "CANDLE_STRATEGIES", len(registry.CANDLE_STRATEGIES),
          "PARAMETER_VARIANTS", total_variants, flush=True)

    for series_no, series in enumerate(series_list, 1):
        data = series["data"]
        venue, rates = series["venue"], funding_for_series(series)
        labels = base.classify_regimes(data)
        ts = base.idx_map(data)
        diag_start = len(diagnostics)
        promoted_start = len(promoted)
        selected_start = len(rolling_oos_selected)
        print("SERIES_START", series_no, "/", len(series_list), series["key"],
              "bars", len(data), "funding", len(rates), flush=True)
        candidates_by_regime = defaultdict(list)
        series_errors = 0

        for strategy_no, (name, (func, grid)) in enumerate(registry.CANDLE_STRATEGIES.items(), 1):
            try:
                combos = registry.expand_param_grid(grid)
            except Exception as exc:
                diagnostics.append({"series_key": series["key"], "venue": venue,
                    "symbol": series["symbol"], "timeframe": series["timeframe"],
                    "strategy": name, "status": "GRID_ERROR", "reason": repr(exc)})
                continue

            for variant_no, params in enumerate(combos, 1):
                variant = f"{name}#{variant_no}"
                try:
                    folds = evaluate_candidate_folds(
                        data, labels, func, params, venue, rates, FOLDS,
                        base.extract_events, base.regime_events, base.apply_protection, base.metrics,
                        base.FEE[venue] + (base.SPREAD_BPS + base.SLIPPAGE_BPS) / 20000,
                    )
                    for regime in REGIMES:
                        rolling_events = []
                        train_passes = 0
                        fold_train = []
                        for fold in folds:
                            item = fold["regimes"][regime]
                            fold_train.append({"fold": fold["fold"], "train": item["train"],
                                               "train_3x": item["train_3x"]})
                            if train_pass(item["train"], item["train_3x"]):
                                train_passes += 1
                            rolling_events.extend(item["oos_events"])
                        m1 = base.metrics(rolling_events, venue, rates, 1.0)
                        m3 = base.metrics(rolling_events, venue, rates, COST_STRESS)
                        row = {
                            "series_key": series["key"], "venue": venue, "symbol": series["symbol"],
                            "timeframe": series["timeframe"], "regime": regime, "strategy": name,
                            "variant": variant, "params": params, "train_pass_folds": train_passes,
                            "rolling_1x": m1, "rolling_3x": m3, "rolling_events": rolling_events,
                            "fold_train": fold_train,
                        }
                        diagnostics.append({
                            "series_key": series["key"], "venue": venue, "symbol": series["symbol"],
                            "timeframe": series["timeframe"], "regime": regime, "strategy": name,
                            "variant": variant, "params": json.dumps(params, sort_keys=True),
                            "train_pass_folds": train_passes, "rolling_trades": m1["trades"],
                            "rolling_return_1x": m1["return"], "rolling_return_3x": m3["return"],
                            "rolling_profit_factor": m1["profit_factor"],
                            "rolling_drawdown": m1["max_drawdown"], "status": "SCREENED",
                            "reason": "",
                        })
                        if train_passes >= MIN_TRAIN_PASSES:
                            candidates_by_regime[regime].append(row)
                except Exception as exc:
                    series_errors += 1
                    diagnostics.append({
                        "series_key": series["key"], "venue": venue, "symbol": series["symbol"],
                        "timeframe": series["timeframe"], "strategy": name, "variant": variant,
                        "params": json.dumps(params, sort_keys=True), "status": "EXECUTION_ERROR",
                        "reason": repr(exc)[:220],
                    })

            if strategy_no == 1 or strategy_no % 25 == 0 or strategy_no == len(registry.CANDLE_STRATEGIES):
                print("STRATEGY_PROGRESS", series["key"], strategy_no, "/", len(registry.CANDLE_STRATEGIES),
                      "errors", series_errors, flush=True)

        series_promoted = 0
        cut = int(len(data) * FINAL_SPLIT)
        final_data = data[:]
        for regime, pool in candidates_by_regime.items():
            selected = select_diverse(
                pool, max_candidates=MAX_CANDIDATES_PER_SERIES_REGIME,
                max_trade_overlap=MAX_TRADE_OVERLAP,
                min_trades=MIN_ROLLING_TRADES, min_return=0.0, min_profit_factor=1.05,
            )
            # Evaluate the exact selected records, not the unannotated source pool.
            # The selector attaches selection_score to these copies.
            for candidate in selected:
                rolling_oos_selected.append({
                    "venue": venue, "symbol": series["symbol"], "timeframe": series["timeframe"],
                    "series_key": series["key"], "regime": regime,
                    "strategy": candidate["strategy"], "variant": candidate["variant"],
                    "params": candidate["params"], "selection_score": float(candidate.get("selection_score", 0.0)),
                    "rolling_1x": candidate["rolling_1x"], "rolling_3x": candidate["rolling_3x"],
                    "rolling_events": candidate["rolling_events"],
                })
                try:
                    raw = base.extract_events(
                        registry.CANDLE_STRATEGIES[candidate["strategy"]][0],
                        final_data, candidate["params"],
                    )
                    whole_final = base.regime_events(
                        raw, final_data, labels, regime, 0, len(final_data), ts=ts
                    )
                    whole_final = base.apply_protection(whole_final, final_data)
                    final_events = []
                    for event in whole_final:
                        if int(event["entry_i"]) < cut:
                            # Carry an open position into the final holdout from
                            # the last training close; do not drop its OOS PnL.
                            if int(event["exit_i"]) >= cut:
                                carry = dict(event)
                                carry.update({
                                    "entry_i": cut - 1,
                                    "entry_t": int(final_data[cut - 1]["t"]),
                                    "entry_price": float(final_data[cut - 1]["c"]),
                                    "carry_from_training": True,
                                    "cost_override": 0.0 if bool(event.get("open", False)) else
                                        base.FEE[venue] + (base.SPREAD_BPS + base.SLIPPAGE_BPS) / 20000,
                                })
                                final_events.append(carry)
                        elif int(event["entry_i"]) < len(final_data):
                            final_events.append(dict(event))
                    f1 = base.metrics(final_events, venue, rates, 1.0)
                    f3 = base.metrics(final_events, venue, rates, COST_STRESS)
                    reasons = []
                    if f1["trades"] < MIN_FINAL_TRADES: reasons.append("INSUFFICIENT_FINAL_HOLDOUT")
                    if f1["return"] <= 0: reasons.append("FINAL_NET_1X")
                    if f3["return"] <= 0: reasons.append("FINAL_NET_3X")
                    if f1["max_drawdown"] >= MAX_DD_FINAL: reasons.append("FINAL_DRAWDOWN")
                    status = "FINAL_HOLDOUT_PASS" if not reasons else "FINAL_HOLDOUT_REJECTED"
                    if not reasons:
                        series_promoted += 1
                        promoted.append({
                            "venue": venue, "symbol": series["symbol"], "timeframe": series["timeframe"],
                            "series_key": series["key"], "regime": regime,
                            "strategy": candidate["strategy"], "variant": candidate["variant"],
                            "params": candidate["params"], "rolling_1x": candidate["rolling_1x"],
                            "rolling_3x": candidate["rolling_3x"], "final_1x": f1, "final_3x": f3,
                            "selection_score": float(candidate.get("selection_score", 0.0)),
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
                except Exception as exc:
                    diagnostics.append({
                        "series_key": series["key"], "venue": venue, "symbol": series["symbol"],
                        "timeframe": series["timeframe"], "regime": regime,
                        "strategy": candidate["strategy"], "variant": candidate["variant"],
                        "status": "FINAL_EVALUATION_ERROR", "reason": repr(exc)[:220],
                    })
        series_reports.append({
            "series_key": series["key"], "venue": venue, "symbol": series["symbol"],
            "timeframe": series["timeframe"], "bars": len(data),
            "start": data[0]["t"], "end": data[-1]["t"], "funding_records": len(rates),
            "regime_counts": {r: sum(1 for x in labels.values() if x == r) for r in REGIMES},
            "execution_errors": series_errors, "final_holdout_passes": series_promoted,
            "data_quality": series["quality"],
        })
        # Persist per-series checkpoints so a long full-universe run remains auditable
        # and recoverable even if a hosted runner reaches its time limit.
        with (OUT / "candidate_diagnostics.partial.jsonl").open("a", encoding="utf-8") as f:
            for item in diagnostics[diag_start:]:
                f.write(json.dumps(item, default=str) + "\n")
        with (OUT / "promoted_candidates.partial.jsonl").open("a", encoding="utf-8") as f:
            for item in promoted[promoted_start:]:
                f.write(json.dumps(item, default=str) + "\n")
        with (OUT / "rolling_oos_selected.partial.jsonl").open("a", encoding="utf-8") as f:
            for item in rolling_oos_selected[selected_start:]:
                f.write(json.dumps(item, default=str) + "\\n")
        (OUT / "progress.json").write_text(json.dumps({
            "completed_series": len(series_reports),
            "total_series": len(series_list),
            "last_series": series["key"],
            "diagnostic_rows": len(diagnostics),
            "final_holdout_passes": len(promoted),
            "rolling_oos_selected": len(rolling_oos_selected),
        }, indent=2), encoding="utf-8")
        print("SERIES_DONE", series["key"], "final_holdout_passes", series_promoted,
              "execution_errors", series_errors, flush=True)

    diag_path = OUT / "candidate_diagnostics.csv"
    fields = sorted({key for row in diagnostics for key in row})
    with diag_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        for row in diagnostics:
            writer.writerow({k: json.dumps(v, default=str) if isinstance(v, (dict, list)) else v
                             for k, v in row.items()})
    (OUT / "strategy_ensemble_library.json").write_text(
        json.dumps({"mode": "RESEARCH_CANDIDATES_ONLY", "rolling_oos_selected": rolling_oos_selected, "final_holdout_promoted": promoted},
                   indent=2, default=str), encoding="utf-8"
    )
    summary = {
        "mode": "MULTI_ASSET_REGIME_DISCOVERY",
        "series_tested": len(series_reports),
        "candle_strategies": len(registry.CANDLE_STRATEGIES),
        "parameter_variants": total_variants,
        "regimes": list(REGIMES),
        "rolling_folds": FOLDS,
        "final_holdout_fraction": 0.10,
        "max_candidates_per_series_regime": MAX_CANDIDATES_PER_SERIES_REGIME,
        "max_trade_overlap": MAX_TRADE_OVERLAP,
        "series": series_reports,
        "rolling_oos_selected_count": len(rolling_oos_selected),
        "final_holdout_pass_count": len(promoted),
        "limitations": [
            "Close-only Wallex daily and reference daily series are catalogued but not treated as OHLCV.",
            "Funding strategies are evaluated by a separate funding-specific workflow, not passed to candle functions.",
            "This stage discovers candidate libraries; it does not prove a combined cross-asset portfolio or enable paper execution.",
        ],
    }
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2, default=str), encoding="utf-8")
    print("DISCOVERY_COMPLETE", "series", len(series_reports), "diagnostic_rows", len(diagnostics),
          "final_holdout_passes", len(promoted), flush=True)


if __name__ == "__main__":
    main()
