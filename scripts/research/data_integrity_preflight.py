#!/usr/bin/env python3
"""Read-only public market-data preflight for P2. Never calls private/order APIs."""
from __future__ import annotations

import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from scripts.research.data_quality import FOUR_HOURS_MS, extract_taker_fee, validate_candles  # noqa: E402
from scripts.research.automated_regime_paper import fetch_closed_candles, load_wallex_markets

CANDLE_LIMIT = 1500
MIN_CANDLES = 300
CCXT_VENUES = (
    ("aster", "perpetual"),
    ("hyperliquid", "perpetual"),
    ("kucoin", "spot"),
    ("kucoinfutures", "perpetual"),
)


def utc_iso(ms):
    return datetime.fromtimestamp(ms / 1000, timezone.utc).isoformat()


def choose_btc_market(markets, market_type):
    matches = []
    for symbol, market in markets.items():
        base = str(market.get("base") or "").upper()
        quote = str(market.get("quote") or "").upper()
        if base not in ("BTC", "XBT") or quote not in ("USDT", "USDC"):
            continue
        if market.get("active") is False:
            continue
        if market_type == "spot" and not market.get("spot"):
            continue
        if market_type == "perpetual":
            if not market.get("swap") or market.get("spot") or market.get("inverse") is True:
                continue
            if market.get("linear") is False:
                continue
        matches.append((symbol, market))
    if not matches:
        raise RuntimeError(f"No active BTC {market_type} USDT/USDC market")
    preferred = sorted(matches, key=lambda item: (
        item[1].get("quote") == "USDT",
        item[1].get("active") is True,
    ), reverse=True)
    return preferred[0]


def safe_float(value):
    try:
        result = float(value)
        return result if result >= 0 else None
    except (TypeError, ValueError):
        return None


def check_ccxt_venue(exchange_id, market_type):
    import ccxt

    klass = getattr(ccxt, exchange_id, None)
    if klass is None:
        raise RuntimeError(f"CCXT exchange class not available: {exchange_id}")
    exchange = klass({"enableRateLimit": True, "timeout": 30000})
    markets = exchange.load_markets()
    symbol, market = choose_btc_market(markets, market_type)
    if not exchange.has.get("fetchOHLCV"):
        raise RuntimeError("CCXT fetchOHLCV capability is unavailable")
    timeframe = "4h"
    if timeframe not in (exchange.timeframes or {}):
        raise RuntimeError(f"4h timeframe is not advertised by {exchange_id}")
    # Reuse the production PAPER loader, including pagination, closed-bar
    # filtering, duplicate rejection and full 4h cadence validation.
    candles, loader_diagnostics = fetch_closed_candles(exchange, symbol, return_diagnostics=True)
    now_ms = int(time.time() * 1000)
    normalization = {
        "source": "production_fetch_closed_candles",
        "valid_rows": len(candles),
    }
    quality = validate_candles(candles, FOUR_HOURS_MS, now_ms=now_ms)
    history_trim = loader_diagnostics["history_trim"]
    data_status = "PASS_WITH_HISTORY_TRIM" if history_trim["discarded_before_latest_gap"] else quality["status"]
    ticker = exchange.fetch_ticker(symbol)
    fee, fee_source = extract_taker_fee(market)
    if fee is None:
        fee, fee_source = extract_taker_fee(
            (getattr(exchange, "fees", {}) or {}).get("trading") or {}
        )
    if len(candles) < MIN_CANDLES:
        quality["status"] = "FAIL"
        quality["issues"].append("insufficient_closed_candles")
    return {
        "venue": exchange_id,
        "market_type": market_type,
        "symbol": symbol,
        "timeframe": "4h",
        "data_status": data_status,
        "quality": quality,
        "history_trim": history_trim,
        "normalization": normalization,
        "fee_rate_per_side": fee,
        "fee_status": "VERIFIED" if fee is not None else "UNVERIFIED",
        "fee_source": fee_source,
        "volume_unit": "ccxt_unified_ohlcv_native; not cross-venue normalized",
        "base_volume_24h": safe_float(ticker.get("baseVolume")),
        "quote_volume_24h": safe_float(ticker.get("quoteVolume")),
        "endpoint_class": "public_market_data_only",
    }


def main():
    checks = []
    errors = []
    for venue, market_type in CCXT_VENUES:
        try:
            result = check_ccxt_venue(venue, market_type)
            checks.append(result)
            print("DATA_CHECK", json.dumps({
                "venue": venue, "symbol": result["symbol"],
                "data_status": result["data_status"],
                "fee_status": result["fee_status"],
                "issues": result["quality"]["issues"],
            }))
        except Exception as exc:
            errors.append({"venue": venue, "error": f"{type(exc).__name__}: {exc}"[:300]})
            print("DATA_CHECK_FAILED", json.dumps(errors[-1]))

    try:
        wallex_jobs, wallex_errors = load_wallex_markets()
        errors.extend(wallex_errors)
        for job in wallex_jobs:
            dq = job["data_quality"]
            quality = dq["quality"]
            history_trim = dq["history_trim"]
            data_status = ("PASS_WITH_HISTORY_TRIM"
                           if history_trim["discarded_before_latest_gap"] else quality["status"])
            result = {
                "venue": "wallex",
                "market_type": "spot",
                "symbol": job["symbol"],
                "timeframe": "4h",
                "data_status": data_status,
                "quality": quality,
                "history_trim": history_trim,
                "gap_recovery": dq["gap_recovery"],
                "fetch": {"hourly_rows": dq["aggregation"]["hourly_rows"]},
                "aggregation": dq["aggregation"],
                "fee_rate_per_side": job["fee_rate_per_side"],
                "fee_status": "VERIFIED" if job["fee_verified"] else "UNVERIFIED",
                "fee_source": job["fee_source"],
                "volume_unit": dq["aggregation"]["volume_unit"],
                "base_volume_24h": job.get("base_volume_24h"),
                "quote_volume_24h": job.get("quote_volume_24h"),
                "endpoint_class": "public_market_data_only",
            }
            checks.append(result)
            print("DATA_CHECK", json.dumps({
                "venue": "wallex", "symbol": job["symbol"],
                "data_status": data_status,
                "fee_status": result["fee_status"],
                "issues": quality["issues"],
            }))
    except Exception as exc:
        errors.append({"venue": "wallex", "error": f"{type(exc).__name__}: {exc}"[:300]})

    data_failures = [row for row in checks if row["data_status"] == "FAIL"]
    history_trims = [row for row in checks if row.get("history_trim", {}).get("discarded_before_latest_gap", 0) > 0]
    unresolved_gap_recovery = [row for row in checks if row.get("gap_recovery", {}).get("status") == "NOT_RECOVERED"]
    unverified_fees = [row for row in checks if row["fee_status"] != "VERIFIED"]
    report = {
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "mode": "read_only_public_market_data",
        "timeframe": "4h",
        "candle_limit": CANDLE_LIMIT,
        "minimum_closed_candles": MIN_CANDLES,
        "checks": checks,
        "errors": errors,
        "data_failures": data_failures,
        "history_trims": history_trims,
        "unresolved_gap_recovery": unresolved_gap_recovery,
        "unverified_fees": unverified_fees,
        "status": ("PASS" if not errors and not data_failures and not unverified_fees and not history_trims and not unresolved_gap_recovery else
                   "PASS_WITH_WARNINGS" if not errors and not data_failures else "DATA_BLOCKED"),
        "fee_verification_note": "The official Wallex fee endpoint requires authentication; this preflight intentionally avoids private endpoints and credentials.",
        "safety": "No private endpoints, API keys, order endpoints, transfers or live orders are used.",
    }
    out = ROOT / "reports" / "p2_data_integrity"
    out.mkdir(parents=True, exist_ok=True)
    (out / "latest.json").write_text(
        json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    lines = [
        "# P2 public data integrity preflight",
        f"- Status: **{report['status']}**",
        f"- Created UTC: {report['created_utc']}",
        "- Mode: read-only public market data; no order/private endpoints.",
        "",
        "| Venue | Market | Symbol | Data | Fee | Candles | Gaps | Notes |",
        "|---|---|---|---|---|---:|---:|---|",
    ]
    for row in checks:
        q = row["quality"]
        lines.append(
            f"| {row['venue']} | {row['market_type']} | {row['symbol']} | "
            f"{row['data_status']} | {row['fee_status']} | {q['count']} | "
            f"{q['gap_count']} | "
            f"trimmed={row.get('history_trim', {}).get('discarded_before_latest_gap', 0)}; "
            f"recovery={row.get('gap_recovery', {}).get('status', 'N/A')}; "
            f"{', '.join(q['issues']) or 'none'} |"
        )
    for row in errors:
        lines.append(f"- ERROR {row['venue']} {row.get('symbol','')}: {row['error']}")
    (out / "latest.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("P2_DATA_INTEGRITY_SUMMARY", json.dumps({
        "status": report["status"],
        "markets_checked": len(checks),
        "errors": len(errors),
        "data_failures": len(data_failures),
        "unverified_fees": len(unverified_fees),
        "history_trims": len(history_trims),
        "unresolved_gap_recovery": len(unresolved_gap_recovery),
    }))
    return 0 if not errors and not data_failures else 2


if __name__ == "__main__":
    raise SystemExit(main())
