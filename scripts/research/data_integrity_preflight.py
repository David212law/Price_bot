#!/usr/bin/env python3
"""Read-only public market-data preflight for P2. Never calls private/order APIs."""
from __future__ import annotations

import json
import math
import os
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from scripts.research.data_quality import (  # noqa: E402
    FOUR_HOURS_MS,
    aggregate_hourly_to_4h,
    extract_taker_fee,
    latest_contiguous_segment,
    parse_wallex_udf,
    validate_candles,
)
from scripts.research.automated_regime_paper import fetch_closed_candles, recover_wallex_gap_1m

CANDLE_LIMIT = 1500
MIN_CANDLES = 300
WALLEX_SYMBOLS = ("BTCTMN", "BTCUSDT")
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


def wallex_symbols():
    import requests

    response = requests.get("https://api.wallex.ir/v1/markets", timeout=25)
    response.raise_for_status()
    payload = response.json()
    symbols = (payload.get("result") or {}).get("symbols") or {}
    if isinstance(symbols, dict):
        return symbols
    if isinstance(symbols, list):
        return {str(item.get("symbol") or item.get("name")): item for item in symbols}
    raise RuntimeError("Unrecognized Wallex markets response")


def fetch_wallex_hourly(symbol, days=None):
    import requests

    if days is None:
        days = math.ceil((CANDLE_LIMIT * 4 + 48) / 24)
    now_s = int(time.time())
    start_s = now_s - days * 86400
    chunk_s = 14 * 86400
    by_time = {}
    diagnostics = {"requests": 0, "source_resolution": "60", "raw_rows": 0}
    cursor = start_s
    while cursor < now_s:
        end = min(cursor + chunk_s, now_s)
        response = requests.get(
            "https://api.wallex.ir/v1/udf/history",
            params={"symbol": symbol, "resolution": "60", "from": cursor, "to": end},
            timeout=30,
        )
        response.raise_for_status()
        candles, parsed = parse_wallex_udf(response.json())
        diagnostics["requests"] += 1
        diagnostics["raw_rows"] += parsed["input_rows"]
        for candle in candles:
            by_time[candle["t"]] = candle
        cursor = end
        time.sleep(0.20)
    hourly = [by_time[t] for t in sorted(by_time)]
    if not hourly:
        raise RuntimeError("Wallex returned no hourly candles")
    return hourly, diagnostics


def check_wallex_symbol(symbol, market_metadata):
    now_ms = int(time.time() * 1000)
    hourly, fetch_diagnostics = fetch_wallex_hourly(symbol)
    four_hour, aggregation = aggregate_hourly_to_4h(hourly, now_ms=now_ms)
    four_hour = four_hour[-CANDLE_LIMIT:]
    initial_quality = validate_candles(four_hour, FOUR_HOURS_MS, now_ms=now_ms)
    gap_recovery = []
    for gap in initial_quality.get("gap_details", []):
        for offset in range(gap["missing_intervals"]):
            missing_open = gap["previous_timestamp_ms"] + (offset + 1) * FOUR_HOURS_MS
            try:
                recovered, recovery_report = recover_wallex_gap_1m(symbol, missing_open)
                four_hour.append(recovered)
                gap_recovery.append({"timestamp_ms": missing_open, **recovery_report})
            except Exception as recovery_error:
                gap_recovery.append({
                    "timestamp_ms": missing_open, "status": "RECOVERY_FAILED",
                    "error": f"{type(recovery_error).__name__}: {recovery_error}"[:250],
                })
    four_hour = sorted(four_hour, key=lambda row: row["t"])
    four_hour, history_trim = latest_contiguous_segment(four_hour, FOUR_HOURS_MS)
    quality = validate_candles(four_hour, FOUR_HOURS_MS, now_ms=now_ms)
    if len(four_hour) < MIN_CANDLES:
        quality["status"] = "FAIL"
        quality["issues"].append("insufficient_complete_4h_candles")
    recovered_count = sum(1 for row in gap_recovery if row.get("status") == "RECOVERED_FROM_COMPLETE_1M")
    data_status = ("PASS_WITH_HISTORY_TRIM"
                   if quality["status"] == "PASS" and history_trim["discarded_before_latest_gap"]
                   else "PASS_WITH_GAP_RECOVERY" if quality["status"] == "PASS" and recovered_count
                   else quality["status"])
    stats = market_metadata.get("stats") or {}
    base_volume_24h = safe_float(stats.get("24h_volume"))
    quote_volume_24h = safe_float(stats.get("24h_quoteVolume"))
    fee, fee_source = extract_taker_fee(market_metadata)
    override = os.getenv("WALLEX_TAKER_FEE_RATE")
    if fee is None and override:
        try:
            candidate = float(override)
            if 0 <= candidate <= 0.05:
                fee, fee_source = candidate, "explicit_environment_override"
        except ValueError:
            pass
    return {
        "venue": "wallex",
        "market_type": "spot",
        "symbol": symbol,
        "timeframe": "4h",
        "data_status": data_status,
        "quality": quality,
        "history_trim": history_trim,
        "gap_recovery": gap_recovery,
        "fetch": fetch_diagnostics,
        "aggregation": aggregation,
        "fee_rate_per_side": fee,
        "fee_status": "VERIFIED" if fee is not None else "UNVERIFIED",
        "fee_source": fee_source,
        "volume_unit": "wallex_udf_native_volume_sum_unverified_unit",
        "base_volume_24h": base_volume_24h,
        "quote_volume_24h": quote_volume_24h,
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
        available = wallex_symbols()
        for symbol in WALLEX_SYMBOLS:
            metadata = available.get(symbol)
            if metadata is None:
                errors.append({"venue": "wallex", "symbol": symbol,
                               "error": "market_not_listed"})
                continue
            try:
                result = check_wallex_symbol(symbol, metadata)
                checks.append(result)
                print("DATA_CHECK", json.dumps({
                    "venue": "wallex", "symbol": symbol,
                    "data_status": result["data_status"],
                    "fee_status": result["fee_status"],
                    "issues": result["quality"]["issues"],
                }))
            except Exception as exc:
                errors.append({"venue": "wallex", "symbol": symbol,
                               "error": f"{type(exc).__name__}: {exc}"[:300]})
                print("DATA_CHECK_FAILED", json.dumps(errors[-1]))
    except Exception as exc:
        errors.append({"venue": "wallex", "error": f"{type(exc).__name__}: {exc}"[:300]})

    data_failures = [row for row in checks if row["data_status"] == "FAIL"]
    history_trims = [row for row in checks if row.get("history_trim", {}).get("discarded_before_latest_gap", 0) > 0]
    gap_recoveries = [row for row in checks if any(item.get("status") == "RECOVERED_FROM_COMPLETE_1M" for item in row.get("gap_recovery", []))]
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
        "gap_recoveries": gap_recoveries,
        "unverified_fees": unverified_fees,
        "status": ("PASS" if not errors and not data_failures and not unverified_fees and not history_trims and not gap_recoveries else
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
            f"recovered={sum(1 for item in row.get('gap_recovery', []) if item.get('status') == 'RECOVERED_FROM_COMPLETE_1M')}; "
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
        "gap_recoveries": len(gap_recoveries),
    }))
    return 0 if not errors and not data_failures else 2


if __name__ == "__main__":
    raise SystemExit(main())
