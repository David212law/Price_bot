#!/usr/bin/env python3
"""Event-driven shared-cash portfolio validation for the selected regime ensemble.

Candidate selection is frozen from rolling OOS. The final 10% is evaluated once
as a portfolio holdout. This runner never sends exchange orders.
"""
import bisect
import json
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(".")
DISCOVERY = ROOT / "multi-asset-discovery-report"
OUT = ROOT / "combined-portfolio-report"
MAX_CONCURRENT = 5
MAX_PER_VENUE = 2
POSITION_FRACTION = 0.10
MAX_GROSS_EXPOSURE = 0.50
INITIAL_CAPITAL = 10000.0
COST_STRESS = 3.0
MIN_ROLLING_TRADES = 30
MIN_FINAL_TRADES = 20
MAX_ROLLING_DD = 0.20
MAX_FINAL_DD = 0.15
MIN_FINAL_PF_3X = 1.05


def asset_identity(symbol):
    # Use the same canonical symbol rules as discovery to prevent cross-venue
    # aliases (including USDCM/USDTP contracts) from bypassing one-asset limits.
    from multi_asset_regime_discovery import canonical_base
    return canonical_base(str(symbol).upper().split(":")[0])


def merge_carry_segments(events):
    """Join OOS fold fragments of one position without double-counting costs."""
    ordered = sorted((dict(x) for x in events),
                     key=lambda x: (int(x.get("entry_t", 0)), int(x.get("exit_t", 0))))
    merged = []
    for event in ordered:
        if (merged and merged[-1].get("open") and event.get("carry_from_training")
                and int(merged[-1].get("exit_t", -1)) == int(event.get("entry_t", -2))
                and merged[-1].get("side") == event.get("side")):
            previous = merged[-1]
            previous["exit_t"] = event["exit_t"]
            previous["exit_price"] = event["exit_price"]
            previous["exit_i"] = event.get("exit_i", previous.get("exit_i"))
            previous["open"] = bool(event.get("open", False))
            previous["exit_reason"] = event.get("exit_reason", previous.get("exit_reason"))
            if "gross" in previous and "gross" in event:
                previous["cost"] = float(previous.get("cost", 0.0)) + float(event.get("cost", 0.0))
            elif previous.get("carry_from_training"):
                if "cost_override" in event:
                    previous["cost_override"] = event["cost_override"]
                else:
                    previous.pop("cost_override", None)
            else:
                previous.pop("cost_override", None)
        else:
            merged.append(event)
    return merged


def clip_final_holdout_events(events, data, cut, venue, base):
    """Return only final-holdout PnL, carrying boundary positions correctly."""
    output = []
    one_side_cost = base.FEE[venue] + (base.SPREAD_BPS + base.SLIPPAGE_BPS) / 20000.0
    for event in events:
        start_i = int(event["entry_i"])
        end_i = int(event["exit_i"])
        if start_i < cut:
            if end_i >= cut:
                carry = dict(event)
                carry.update({
                    "entry_i": cut - 1,
                    "entry_t": int(data[cut - 1]["t"]),
                    "entry_price": float(data[cut - 1]["c"]),
                    "carry_from_training": True,
                    "cost_override": 0.0 if bool(event.get("open", False)) else one_side_cost,
                })
                output.append(carry)
        elif start_i < len(data):
            output.append(dict(event))
    return output


def _funding_gross(event, rates, exit_t, exit_price):
    side_sign = 1.0 if event["side"] == "LONG" else -1.0
    leverage = float(event.get("leverage", 1.0))
    entry_price = float(event["entry_price"])
    price_pnl = side_sign * (float(exit_price) - entry_price) / entry_price * leverage
    funding_sum = sum(
        float(row["rate"]) for row in rates
        if int(event["entry_t"]) < int(row["t"]) <= int(exit_t)
    )
    return price_pnl - side_sign * funding_sum * leverage


def _event_return(position, base, cost_multiplier):
    event = position["event"]
    if position.get("sleeve") == "funding":
        return _funding_gross(
            event, position["rates"], int(event["exit_t"]), float(event["exit_price"])
        ) - float(event.get("cost", 0.0)) * cost_multiplier
    return base.trade_return(event, position["venue"], position["rates"], cost_multiplier)


def _mark_return(position, mark_price, timestamp, base, cost_multiplier):
    event = dict(position["event"])
    event["exit_t"] = int(timestamp)
    event["exit_price"] = float(mark_price)
    event["open"] = True
    if position.get("sleeve") == "funding":
        gross = _funding_gross(event, position["rates"], timestamp, mark_price)
        one_side = (
            base.FEE[position["venue"]]
            + (base.SPREAD_BPS + base.SLIPPAGE_BPS) / 20000.0
        ) * float(event.get("leverage", 1.0))
        cost = 0.0 if event.get("carry_from_training") else one_side
        return gross - cost * cost_multiplier
    # A carried candle position paid its entry cost before this test window.
    if event.get("carry_from_training"):
        event["cost_override"] = 0.0
    else:
        event.pop("cost_override", None)
    return base.trade_return(event, position["venue"], position["rates"], cost_multiplier)


def simulate_portfolio(candidates, series_data, rates_by_series, base,
                       cost_multiplier=1.0, initial_capital=INITIAL_CAPITAL):
    """Shared-cash, one-position-per-asset, bounded-exposure event simulation."""
    entries = defaultdict(list)
    candidate_meta = {}
    mark_data = {}
    mark_bounds = {}
    earliest = None
    latest = None

    for candidate in candidates:
        key = candidate["series_key"]
        data = series_data.get(key, [])
        events = candidate.get("events", [])
        if not data or not events:
            continue
        venue = candidate["venue"]
        symbol = candidate["symbol"]
        candidate_id = f'{key}|{candidate.get("sleeve", "candle")}|{candidate["strategy"]}|{candidate["variant"]}|{candidate["regime"]}'
        candidate_meta[candidate_id] = {
            "venue": venue, "symbol": symbol, "asset": asset_identity(symbol),
            "series_key": key, "strategy": candidate["strategy"],
            "variant": candidate["variant"], "regime": candidate["regime"],
            "score": float(candidate.get("selection_score", 0.0)),
            "sleeve": candidate.get("sleeve", "candle"),
            "leverage": max(1.0, float(candidate.get("leverage", 1.0))),
            "rates": rates_by_series.get(key, []),
        }
        for raw in events:
            event = dict(raw)
            if venue == "wallex" and event.get("side") != "LONG":
                continue
            entry_t = int(event.get("entry_t", 0))
            exit_t = int(event.get("exit_t", 0))
            if entry_t <= 0 or exit_t <= entry_t:
                continue
            entries[entry_t].append({
                "candidate_id": candidate_id, "event": event,
                "entry_t": entry_t, "exit_t": exit_t,
            })
            earliest = entry_t if earliest is None else min(earliest, entry_t)
            latest = exit_t if latest is None else max(latest, exit_t)
            bounds = mark_bounds.setdefault(key, [entry_t, exit_t])
            bounds[0] = min(bounds[0], entry_t)
            bounds[1] = max(bounds[1], exit_t)

    if not entries:
        return {
            "initial_capital": initial_capital, "final_equity": initial_capital,
            "return": 0.0, "max_drawdown": 0.0, "trades": 0,
            "profit_factor": 0.0, "win_rate": 0.0, "expectancy": 0.0,
            "max_concurrent_positions": 0, "max_gross_exposure": 0.0,
            "distinct_assets": 0, "distinct_venues": 0,
            "max_asset_profit_share": 0.0, "max_venue_profit_share": 0.0,
            "open_positions": [], "skipped": {},
        }

    # Restrict marks to the period represented by the candidate event set. In
    # particular, rolling OOS simulation must never see final-holdout candles.
    timeline = set(entries.keys())
    for key, (lo, hi) in mark_bounds.items():
        data = series_data.get(key, [])
        rows = [(int(x["t"]), float(x["c"])) for x in data if lo <= int(x["t"]) <= hi]
        if rows:
            mark_data[key] = {"times": [x[0] for x in rows], "closes": [x[1] for x in rows]}
            timeline.update(mark_data[key]["times"])

    for items in entries.values():
        items.sort(key=lambda x: candidate_meta[x["candidate_id"]]["score"], reverse=True)

    cash = float(initial_capital)
    active = {}
    closed_pnls = []
    closed_returns = []
    pnl_by_asset = defaultdict(float)
    pnl_by_venue = defaultdict(float)
    trades_by_asset = defaultdict(int)
    trades_by_venue = defaultdict(int)
    equity_curve = []
    peak = float(initial_capital)
    max_drawdown = 0.0
    max_concurrent = 0
    max_exposure_ratio = 0.0
    skipped = defaultdict(int)

    def mark_position(position, timestamp):
        md = mark_data.get(position["series_key"])
        if not md:
            return 0.0
        idx = bisect.bisect_right(md["times"], int(timestamp)) - 1
        if idx < 0:
            return 0.0
        return _mark_return(position, md["closes"][idx], timestamp, base, cost_multiplier)

    for timestamp in sorted(timeline):
        # Realize exits before admitting new entries at the same timestamp.
        for asset, position in list(active.items()):
            event = position["event"]
            if not event.get("open", False) and int(event["exit_t"]) <= timestamp:
                ret = _event_return(position, base, cost_multiplier)
                pnl = position["notional"] * ret
                cash += position["notional"] + pnl
                closed_pnls.append(pnl)
                closed_returns.append(ret)
                pnl_by_asset[position["asset"]] += pnl
                pnl_by_venue[position["venue"]] += pnl
                trades_by_asset[position["asset"]] += 1
                trades_by_venue[position["venue"]] += 1
                del active[asset]

        for item in entries.get(timestamp, []):
            meta = candidate_meta[item["candidate_id"]]
            asset = meta["asset"]
            if asset in active:
                skipped["same_asset_position_open"] += 1
                continue
            if len(active) >= MAX_CONCURRENT:
                skipped["global_position_limit"] += 1
                continue
            venue_count = sum(1 for p in active.values() if p["venue"] == meta["venue"])
            if venue_count >= MAX_PER_VENUE:
                skipped["venue_position_limit"] += 1
                continue

            equity_now = cash
            exposure = 0.0
            for pos in active.values():
                unrealized = mark_position(pos, timestamp)
                equity_now += pos["notional"] * (1.0 + unrealized)
                exposure += pos["notional"] * pos["leverage"]
            leverage = meta["leverage"]
            max_allowed = max(0.0, equity_now * MAX_GROSS_EXPOSURE - exposure)
            notional = min(cash, equity_now * POSITION_FRACTION, max_allowed / leverage * 0.99)
            if notional < initial_capital * 0.001:
                skipped["insufficient_available_cash_or_exposure"] += 1
                continue
            cash -= notional
            active[asset] = {
                "asset": asset, "series_key": meta["series_key"],
                "venue": meta["venue"], "symbol": meta["symbol"],
                "strategy": meta["strategy"], "variant": meta["variant"],
                "regime": meta["regime"], "event": item["event"],
                "rates": meta["rates"], "notional": notional,
                "sleeve": meta["sleeve"], "leverage": leverage,
            }
            max_concurrent = max(max_concurrent, len(active))

        equity = cash
        exposure = 0.0
        for pos in active.values():
            unrealized = mark_position(pos, timestamp)
            equity += pos["notional"] * (1.0 + unrealized)
            exposure += pos["notional"] * pos["leverage"]
        if equity > 0:
            max_exposure_ratio = max(max_exposure_ratio, exposure / equity)
        peak = max(peak, equity)
        if peak > 0:
            max_drawdown = max(max_drawdown, (peak - equity) / peak)
        equity_curve.append({"t": int(timestamp), "equity": equity})

    final_equity = cash
    open_positions = []
    for pos in active.values():
        event = pos["event"]
        mark = mark_position(pos, int(event["exit_t"]))
        final_equity += pos["notional"] * (1.0 + mark)
        open_positions.append({
            "asset": pos["asset"], "venue": pos["venue"], "symbol": pos["symbol"],
            "strategy": pos["strategy"], "variant": pos["variant"],
            "regime": pos["regime"], "notional": round(pos["notional"], 6),
            "leverage": pos["leverage"], "gross_exposure": round(pos["notional"] * pos["leverage"], 6),
            "unrealized_return": mark, "entry_t": event["entry_t"], "exit_t": event["exit_t"],
        })
    wins = sum(x for x in closed_pnls if x > 0)
    losses = abs(sum(x for x in closed_pnls if x < 0))
    positive_pnl = sum(max(0.0, x) for x in closed_pnls)
    max_asset_share = max((max(0.0, x) for x in pnl_by_asset.values()), default=0.0) / positive_pnl if positive_pnl > 0 else 0.0
    max_venue_share = max((max(0.0, x) for x in pnl_by_venue.values()), default=0.0) / positive_pnl if positive_pnl > 0 else 0.0
    return {
        "initial_capital": initial_capital, "final_equity": final_equity,
        "return": final_equity / initial_capital - 1.0,
        "max_drawdown": max_drawdown, "trades": len(closed_returns),
        "profit_factor": wins / losses if losses > 1e-12 else (999.0 if wins > 0 else 0.0),
        "win_rate": sum(x > 0 for x in closed_returns) / len(closed_returns) if closed_returns else 0.0,
        "expectancy": sum(closed_returns) / len(closed_returns) if closed_returns else 0.0,
        "max_concurrent_positions": max_concurrent,
        "max_gross_exposure": max_exposure_ratio,
        "distinct_assets": len(trades_by_asset), "distinct_venues": len(trades_by_venue),
        "max_asset_profit_share": max_asset_share, "max_venue_profit_share": max_venue_share,
        "open_positions": open_positions,
        "skipped": dict(skipped),
        "equity_curve": equity_curve,
    }


def load_modules():
    sys.path.insert(0, str(ROOT / "scripts" / "research"))
    import exclusive_regime_portfolio as base
    import multi_asset_regime_discovery as universe
    import funding_regime_discovery as funding
    return base, universe, funding


def main():
    base, universe, funding = load_modules()
    library_path = DISCOVERY / "strategy_ensemble_library.json"
    if not library_path.exists():
        raise SystemExit("Missing strategy_ensemble_library.json")
    library = json.loads(library_path.read_text(encoding="utf-8"))
    selected = library.get("rolling_oos_selected", [])
    funding_library_path = ROOT / "funding-regime-discovery-report" / "funding_strategy_library.json"
    funding_library = json.loads(funding_library_path.read_text(encoding="utf-8")) if funding_library_path.exists() else {}
    funding_selected = funding_library.get("rolling_oos_selected", [])
    if not selected and not funding_selected:
        OUT.mkdir(parents=True, exist_ok=True)
        empty = {
            "initial_capital": INITIAL_CAPITAL, "final_equity": INITIAL_CAPITAL,
            "return": 0.0, "max_drawdown": 0.0, "trades": 0,
            "profit_factor": 0.0, "win_rate": 0.0, "expectancy": 0.0,
            "max_concurrent_positions": 0, "max_gross_exposure": 0.0,
            "open_positions": [], "skipped": {},
        }
        summary = {
            "mode": "SHARED_CASH_MULTI_ASSET_PORTFOLIO_VALIDATION",
            "candidate_count": 0, "candle_candidate_count": 0, "funding_candidate_count": 0,
            "rolling_candidate_count": 0, "final_candidate_count": 0,
            "rolling_oos": {"base_cost": empty, "3x_cost_stress": empty, "gate": False},
            "final_holdout": {"base_cost": empty, "3x_cost_stress": empty, "gate": False},
            "portfolio_gate": "REJECT", "paper_activation": "NOT_AUTHORIZED",
            "reason": "No candidate met the pre-registered rolling-OOS selection criteria; remain in cash.",
        }
        (OUT / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
        (OUT / "equity_curves.json").write_text(json.dumps({
            "rolling_1x": [], "rolling_3x": [], "final_1x": [], "final_3x": [],
        }, indent=2), encoding="utf-8")
        (OUT / "paper_ensemble_candidate.json").write_text(json.dumps({
            "mode": "PAPER_ONLY_CANDIDATE", "portfolio_gate": False,
            "activation_authorized": False, "strategies": [],
        }, indent=2), encoding="utf-8")
        print(json.dumps({"candidate_count": 0, "portfolio_gate": "REJECT"}, indent=2))
        return

    registry = base.load_registry()
    series_by_key = {x["key"]: x for x in universe.discover_series()}
    series_data = {}
    rates_by_series = {}
    rolling_candidates = []
    final_candidates = []
    missing_series = 0

    for candidate in selected:
        candidate = {**candidate, "sleeve": "candle"}
        key = candidate["series_key"]
        series = series_by_key.get(key)
        if series is None:
            missing_series += 1
            continue
        data = series["data"]
        venue = series["venue"]
        rates = universe.funding_for_series(series)
        series_data[key] = data
        rates_by_series[key] = rates

        rolling_events = merge_carry_segments(candidate.get("rolling_events", []))
        if rolling_events:
            rolling_candidates.append({**candidate, "events": rolling_events})

        func = registry.CANDLE_STRATEGIES[candidate["strategy"]][0]
        labels = base.classify_regimes(data)
        raw = base.extract_events(func, data, candidate["params"])
        whole = base.regime_events(
            raw, data, labels, candidate["regime"], 0, len(data), ts=base.idx_map(data)
        )
        whole = base.apply_protection(whole, data)
        cut = int(len(data) * 0.90)
        final_events = clip_final_holdout_events(whole, data, cut, venue, base)
        if final_events:
            final_candidates.append({**candidate, "events": final_events})

    for candidate in funding_selected:
        candidate = {**candidate, "sleeve": "funding"}
        key = candidate["series_key"]
        series = series_by_key.get(key)
        if series is None:
            missing_series += 1
            continue
        data = series["data"]
        venue = series["venue"]
        rates = universe.funding_for_series(series)
        if len(rates) < 80:
            continue
        series_data[key] = data
        rates_by_series[key] = rates
        rolling_events = merge_carry_segments(candidate.get("rolling_events", []))
        if rolling_events:
            rolling_candidates.append({**candidate, "events": rolling_events})
        func = registry.FUNDING_STRATS[candidate["strategy"]][0]
        raw = funding.run_strategy(func, candidate["params"], rates)
        labels = base.classify_regimes(data)
        whole = funding.convert_events(
            raw, rates, data, labels, venue, float(candidate["leverage"]), 0, len(data)
        )
        # The funding converter emits events for every regime; this candidate
        # is only authorized for the regime selected during rolling OOS.
        whole = [event for event in whole if event.get("regime") == candidate["regime"]]
        cut = int(len(data) * 0.90)
        final_events = []
        for event in whole:
            start_i, end_i = int(event["entry_i"]), int(event["exit_i"])
            if start_i < cut:
                if end_i >= cut:
                    final_events.append(funding.rebase_segment(
                        event, rates, data, cut - 1, end_i, float(candidate["leverage"]),
                        venue, "none" if event.get("open", False) else "exit",
                    ))
            elif start_i < len(data):
                final_events.append(dict(event))
        if final_events:
            final_candidates.append({**candidate, "events": final_events})

    OUT.mkdir(parents=True, exist_ok=True)
    roll_1x = simulate_portfolio(
        rolling_candidates, series_data, rates_by_series, base, cost_multiplier=1.0
    )
    roll_3x = simulate_portfolio(
        rolling_candidates, series_data, rates_by_series, base, cost_multiplier=COST_STRESS
    )
    final_1x = simulate_portfolio(
        final_candidates, series_data, rates_by_series, base, cost_multiplier=1.0
    )
    final_3x = simulate_portfolio(
        final_candidates, series_data, rates_by_series, base, cost_multiplier=COST_STRESS
    )

    rolling_pass = (
        roll_1x["trades"] >= MIN_ROLLING_TRADES
        and roll_1x["return"] > 0
        and roll_3x["return"] > 0
        and roll_1x["max_drawdown"] < MAX_ROLLING_DD
        and roll_3x["max_drawdown"] < MAX_ROLLING_DD
        and roll_1x["distinct_assets"] >= 3
        and roll_1x["distinct_venues"] >= 2
    )
    final_pass = (
        final_1x["trades"] >= MIN_FINAL_TRADES
        and final_1x["return"] > 0
        and final_3x["return"] > 0
        and final_1x["max_drawdown"] < MAX_FINAL_DD
        and final_3x["max_drawdown"] < MAX_FINAL_DD
        and final_3x["profit_factor"] >= MIN_FINAL_PF_3X
        and final_1x["max_gross_exposure"] <= MAX_GROSS_EXPOSURE + 1e-9
        and final_3x["max_gross_exposure"] <= MAX_GROSS_EXPOSURE + 1e-9
        and final_1x["distinct_assets"] >= 3
        and final_1x["distinct_venues"] >= 2
        and final_1x["max_asset_profit_share"] <= 0.60
        and final_1x["max_venue_profit_share"] <= 0.75
        and final_3x["distinct_assets"] >= 3
        and final_3x["distinct_venues"] >= 2
        and final_3x["max_asset_profit_share"] <= 0.60
        and final_3x["max_venue_profit_share"] <= 0.75
    )
    gate = bool(rolling_pass and final_pass)
    summary = {
        "mode": "SHARED_CASH_MULTI_ASSET_PORTFOLIO_VALIDATION",
        "candidate_count": len(selected) + len(funding_selected),
        "candle_candidate_count": len(selected),
        "funding_candidate_count": len(funding_selected),
        "rolling_candidate_count": len(rolling_candidates),
        "final_candidate_count": len(final_candidates),
        "missing_series": missing_series,
        "risk_limits": {
            "max_concurrent_positions": MAX_CONCURRENT,
            "max_positions_per_venue": MAX_PER_VENUE,
            "position_fraction": POSITION_FRACTION,
            "max_gross_exposure": MAX_GROSS_EXPOSURE,
            "candle_sleeve_leverage": 1.0,
            "funding_sleeve_leverage": "strategy-declared; margin scaled to gross exposure cap",
            "wallex_short_positions": "PROHIBITED",
        },
        "rolling_oos": {"base_cost": roll_1x, "3x_cost_stress": roll_3x, "gate": rolling_pass},
        "final_holdout": {"base_cost": final_1x, "3x_cost_stress": final_3x, "gate": final_pass},
        "portfolio_gate": "PASS" if gate else "REJECT",
        "paper_activation": "NOT_AUTHORIZED",
        "limitations": [
            "Candidate selection is frozen from rolling OOS; the final 10% is used only for portfolio evaluation.",
            "One open position per underlying asset across venues and timeframes.",
            "Shared cash, per-venue limits, 1x leverage, 10% position sizing and 50% gross exposure cap.",
            "Funding candidates are a separate sleeve; price PnL and settlement cashflows are recomputed from matched candles and rates.",
            "Funding cashflows use matched historical funding records where available; Wallex is spot long-only.",
            "A passing historical holdout is not proof of future profitability; forward paper and live/backtest parity are still required.",
        ],
    }
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2, default=str), encoding="utf-8")
    (OUT / "equity_curves.json").write_text(json.dumps({
        "rolling_1x": roll_1x["equity_curve"], "rolling_3x": roll_3x["equity_curve"],
        "final_1x": final_1x["equity_curve"], "final_3x": final_3x["equity_curve"],
    }, indent=2), encoding="utf-8")
    config = {
        "mode": "PAPER_ONLY_CANDIDATE",
        "portfolio_gate": gate,
        "activation_authorized": False,
        "generated_from": "rolling_oos_selected",
        "risk_limits": summary["risk_limits"],
        "strategies": [
            {k: candidate[k] for k in (
                "sleeve", "venue", "symbol", "timeframe", "series_key", "regime",
                "strategy", "variant", "params", "selection_score", "leverage"
            ) if k in candidate}
            for candidate in (
                [{**x, "sleeve": "candle"} for x in selected]
                + [{**x, "sleeve": "funding"} for x in funding_selected]
            )
        ] if gate else [],
    }
    (OUT / "paper_ensemble_candidate.json").write_text(
        json.dumps(config, indent=2, default=str), encoding="utf-8"
    )
    print(json.dumps({
        "candidate_count": len(selected), "rolling_trades": roll_1x["trades"],
        "rolling_return_1x": roll_1x["return"], "rolling_return_3x": roll_3x["return"],
        "final_trades": final_1x["trades"], "final_return_1x": final_1x["return"],
        "final_return_3x": final_3x["return"], "final_drawdown": final_1x["max_drawdown"],
        "portfolio_gate": summary["portfolio_gate"],
    }, indent=2))


if __name__ == "__main__":
    main()
