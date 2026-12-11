#!/usr/bin/env python3
"""Automated, walk-forward, regime-exclusive research and PAPER replay.

No exchange orders are submitted. Candle strategies emit closed-trade records;
the library helpers also preserve entry/exit metadata so regime changes can
force-close a paper position without look-ahead.
"""
from __future__ import annotations

import bisect
import csv
import importlib
import itertools
import json
import math
import os
import sys
import time
import types
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "recovered_strategies"))

from scripts.research.data_quality import (
    FOUR_HOURS_MS, aggregate_hourly_to_4h, aggregate_fifteen_minute_to_4h, aggregate_five_minute_to_4h, aggregate_minute_to_4h, extract_taker_fee, latest_contiguous_segment,
    normalize_ohlcv, parse_wallex_udf, validate_candles,
)


TIMEFRAME = "4h"
CANDLE_LIMIT = 1500
try:
    MAX_ASSETS_PER_EXCHANGE = max(1, min(10, int(os.getenv("PAPER_MAX_ASSETS_PER_EXCHANGE", "3"))))
except ValueError:
    MAX_ASSETS_PER_EXCHANGE = 3
TRAIN_FRACTION = 0.70
MIN_TRAIN_TRADES = 20
MIN_TEST_TRADES = 10
MAX_TRAIN_DRAWDOWN = 0.30
MAX_TEST_DRAWDOWN = 0.25
SLIPPAGE_BPS_PER_SIDE = float(os.getenv("PAPER_SLIPPAGE_BPS_PER_SIDE", "2.0"))
PAPER_EXPOSURE = float(os.getenv("PAPER_EXPOSURE", "0.10"))
STARTING_EQUITY = float(os.getenv("PAPER_STARTING_EQUITY", "10000"))
EXCHANGES = ("aster", "hyperliquid", "kucoin", "kucoinfutures", "wallex")
REGIMES = ("bullish", "bearish", "ranging")
MIN_ENSEMBLE_MEMBERS = 2
MAX_ENSEMBLE_MEMBERS = 3
MAX_ENTRY_OVERLAP_RATIO = 0.70


def utc_now():
    return datetime.now(timezone.utc)


def to_ms(value):
    value = int(float(value))
    return value * 1000 if value < 10**12 else value


def normalize_candles(rows):
    candles, diagnostics = normalize_ohlcv(rows)
    if diagnostics["invalid_rows"]:
        raise ValueError(f"Invalid OHLCV rows rejected: {diagnostics}")
    if diagnostics["duplicate_rows"]:
        raise ValueError(f"Duplicate OHLCV timestamps rejected: {diagnostics}")
    return candles[-CANDLE_LIMIT:]


def select_market_candidates(markets, tickers, exchange_id, max_assets=MAX_ASSETS_PER_EXCHANGE):
    """Choose BTC plus the most liquid eligible USDT/USDC market(s)."""
    stable_bases = {"USDT", "USDC", "BUSD", "FDUSD", "TUSD", "DAI", "USDE", "USDD"}
    candidates = []
    for symbol, market in markets.items():
        if market.get("active") is False:
            continue
        if market.get("quote") not in ("USDT", "USDC"):
            continue
        base = str(market.get("base") or "").upper()
        if not base or base in stable_bases:
            continue
        if exchange_id == "kucoin":
            if not market.get("spot"):
                continue
        else:
            if market.get("spot") or market.get("inverse") is True or not market.get("swap"):
                continue
            if market.get("linear") is False:
                continue
        ticker = tickers.get(symbol) or {}
        last = ticker.get("last") or ticker.get("close")
        quote_volume = ticker.get("quoteVolume")
        if quote_volume is None and ticker.get("baseVolume") is not None and last:
            try:
                quote_volume = float(ticker["baseVolume"]) * float(last)
            except (TypeError, ValueError):
                quote_volume = 0
        try:
            quote_volume = max(0.0, float(quote_volume or 0))
        except (TypeError, ValueError):
            quote_volume = 0.0
        if base not in ("BTC", "XBT") and quote_volume <= 0:
            continue
        candidates.append({
            "symbol": symbol, "market": market, "base": base,
            "quote_volume_24h": quote_volume,
        })
    preferred_quote = {"aster": "USDT", "hyperliquid": "USDC", "kucoin": "USDT", "kucoinfutures": "USDT"}.get(exchange_id, "USDT")
    btc = sorted(
        [row for row in candidates if row["base"] in ("BTC", "XBT")],
        key=lambda row: (row["market"].get("quote") == preferred_quote,
                         row["quote_volume_24h"]), reverse=True
    )
    if not btc:
        raise RuntimeError(f"No active BTC USDT/USDC market found for {exchange_id}")
    others = sorted(
        [row for row in candidates if row["base"] not in ("BTC", "XBT")],
        key=lambda row: row["quote_volume_24h"], reverse=True
    )
    selected = btc[:1] + others[:max(0, max_assets - 1)]
    return selected


def fetch_closed_candles(exchange, symbol, return_diagnostics=False):
    interval_ms = FOUR_HOURS_MS
    latest = exchange.fetch_ohlcv(symbol, TIMEFRAME, limit=2)
    if not latest:
        raise RuntimeError("Exchange returned no recent candles")
    end_ms = int(latest[-1][0])
    since = max(0, end_ms - (CANDLE_LIMIT + 5) * interval_ms)
    raw, cursor = [], since
    for _ in range(30):
        remaining = CANDLE_LIMIT + 5 - len(raw)
        if remaining <= 0 or cursor > end_ms:
            break
        batch = exchange.fetch_ohlcv(
            symbol, TIMEFRAME, since=cursor, limit=min(1000, remaining)
        )
        if not batch:
            break
        raw.extend(batch)
        newest = max(int(row[0]) for row in batch)
        next_cursor = newest + interval_ms
        if next_cursor <= cursor:
            break
        cursor = next_cursor
        if newest >= end_ms:
            break
    if len(raw) < 300:
        raw = latest if not raw else raw
    candles = normalize_candles(raw)
    closed_before = int(time.time() * 1000) - interval_ms
    candles = [row for row in candles if row["t"] <= closed_before]
    candles, history_trim = latest_contiguous_segment(candles, FOUR_HOURS_MS)
    if len(candles) < 300:
        raise RuntimeError(
            f"Only {len(candles)} candles remain in latest contiguous segment "
            f"after trimming {history_trim['discarded_before_latest_gap']} older bars"
        )
    quality = validate_candles(candles, FOUR_HOURS_MS)
    if quality["status"] != "PASS":
        raise RuntimeError(f"Invalid {TIMEFRAME} cadence: {quality['issues']}")
    if return_diagnostics:
        return candles, {"quality": quality, "history_trim": history_trim}
    return candles


def resolve_taker_fee(exchange, market):
    fee = market.get("taker")
    source = "ccxt_market_taker"
    if fee is None:
        fee = ((getattr(exchange, "fees", {}) or {}).get("trading") or {}).get("taker")
        source = "ccxt_exchange_taker"
    try:
        fee = float(fee)
        if 0 <= fee <= 0.05:
            return fee, source
    except (TypeError, ValueError):
        pass
    return 0.0006, "proxy_6bps_per_side"


def load_ccxt_markets(exchange_id, max_assets=MAX_ASSETS_PER_EXCHANGE):
    import ccxt

    klass = getattr(ccxt, exchange_id)
    exchange = klass({"enableRateLimit": True, "timeout": 30000})
    markets = exchange.load_markets()
    tickers = exchange.fetch_tickers()
    candidates = select_market_candidates(markets, tickers, exchange_id, max_assets)
    jobs, errors = [], []
    for candidate in candidates:
        symbol = candidate["symbol"]
        try:
            candles, data_quality = fetch_closed_candles(exchange, symbol, return_diagnostics=True)
            fee_rate, fee_source = resolve_taker_fee(exchange, candidate["market"])
            jobs.append({
                "symbol": symbol, "candles": candles,
                "is_spot": exchange_id == "kucoin",
                "quote_volume_24h": candidate["quote_volume_24h"],
                "fee_rate_per_side": fee_rate, "fee_source": fee_source,
                "fee_verified": not (fee_source.startswith("proxy") or fee_source.startswith("unverified")),
                "data_quality": data_quality,
            })
        except Exception as exc:
            errors.append({
                "exchange": exchange_id, "symbol": symbol,
                "error": f"{type(exc).__name__}: {exc}"[:400],
            })
    if not jobs:
        raise RuntimeError("No selected market returned enough valid closed candles")
    return exchange, jobs, errors


def load_ccxt_market(exchange_id):
    """Backward-compatible BTC-only loader for existing callers."""
    exchange, jobs, errors = load_ccxt_markets(exchange_id, max_assets=1)
    btc_jobs = [job for job in jobs if job["symbol"].split("/")[0].split(":")[0] in ("BTC", "XBT")]
    if not btc_jobs:
        raise RuntimeError("BTC market candles unavailable")
    job = btc_jobs[0]
    return exchange, job["symbol"], job["candles"], job["is_spot"]


def fetch_wallex_hourly(symbol, days=None):
    """Fetch Wallex 1h UDF bars in bounded chunks; resolution=240 is not trusted."""
    import requests

    if days is None:
        days = math.ceil((CANDLE_LIMIT * 4 + 48) / 24)
    end_s = int(time.time())
    cursor = end_s - days * 86400
    by_time = {}
    while cursor < end_s:
        chunk_end = min(cursor + 14 * 86400, end_s)
        response = requests.get(
            "https://api.wallex.ir/v1/udf/history",
            params={"symbol": symbol, "resolution": "60", "from": cursor, "to": chunk_end},
            timeout=30,
        )
        response.raise_for_status()
        hourly, _ = parse_wallex_udf(response.json())
        for candle in hourly:
            by_time[candle["t"]] = candle
        cursor = chunk_end
        time.sleep(0.20)
    hourly = [by_time[t] for t in sorted(by_time)]
    if not hourly:
        raise RuntimeError(f"No valid Wallex 1h candles for {symbol}")
    return hourly


def recover_wallex_gap(symbol, group_start_ms):
    """Recover one missing 4h bar from two complete 2h windows of 1m data."""
    import requests

    minute_candles = []
    chunk_ms = 2 * 60 * 60 * 1000
    minute_ms = 60 * 1000
    request_count = 0
    for offset in range(0, FOUR_HOURS_MS, chunk_ms):
        chunk_start = group_start_ms + offset
        chunk_end = min(chunk_start + chunk_ms, group_start_ms + FOUR_HOURS_MS)
        response = requests.get(
            "https://api.wallex.ir/v1/udf/history",
            params={
                "symbol": symbol, "resolution": "1",
                "from": chunk_start // 1000, "to": chunk_end // 1000,
            },
            timeout=20,
        )
        response.raise_for_status()
        source_candles, _ = parse_wallex_udf(response.json())
        source_candles = [
            row for row in source_candles if chunk_start <= row["t"] < chunk_end
        ]
        expected = [chunk_start + i * minute_ms for i in range((chunk_end - chunk_start) // minute_ms)]
        actual = [int(row["t"]) for row in source_candles]
        if actual != expected:
            missing = len(set(expected) - set(actual))
            raise ValueError(
                f"Incomplete 1m recovery chunk for {symbol}: "
                f"expected {len(expected)}, got {len(actual)}, missing={missing}"
            )
        minute_candles.extend(source_candles)
        request_count += 1
    candle, recovery = aggregate_minute_to_4h(minute_candles, group_start_ms)
    recovery["resolution"] = "1m_in_two_2h_chunks"
    recovery["requests"] = request_count
    return candle, recovery


def load_wallex_markets():
    """Load configured Wallex spot symbols from complete 1h bars."""
    import requests

    response = requests.get("https://api.wallex.ir/v1/markets", timeout=30)
    response.raise_for_status()
    payload = response.json()
    available = (payload.get("result") or {}).get("symbols") or {}
    if not isinstance(available, dict):
        raise RuntimeError("Unrecognized Wallex market metadata response")

    configured = os.getenv("WALLEX_SYMBOLS")
    legacy = os.getenv("WALLEX_SYMBOL")
    symbols = ([item.strip().upper() for item in configured.split(",") if item.strip()]
               if configured else ([legacy.strip().upper()] if legacy else ["BTCTMN", "BTCUSDT"]))
    jobs, errors = [], []
    days = math.ceil((CANDLE_LIMIT * 4 + 48) / 24)
    for symbol in symbols:
        metadata = available.get(symbol)
        if metadata is None:
            errors.append({"exchange": "wallex", "symbol": symbol, "error": "market_not_listed"})
            continue
        try:
            hourly = fetch_wallex_hourly(symbol, days=days)
            candles, aggregation = aggregate_hourly_to_4h(hourly, now_ms=int(time.time() * 1000))
            candles = candles[-CANDLE_LIMIT:]
            initial_quality = validate_candles(candles, FOUR_HOURS_MS)
            gap_recovery = []
            for gap in initial_quality.get("gap_details", []):
                for offset in range(gap["missing_intervals"]):
                    missing_open = gap["previous_timestamp_ms"] + (offset + 1) * FOUR_HOURS_MS
                    try:
                        recovered, recovery_report = recover_wallex_gap(symbol, missing_open)
                        candles.append(recovered)
                        gap_recovery.append({"timestamp_ms": missing_open, **recovery_report})
                    except Exception as recovery_error:
                        gap_recovery.append({
                            "timestamp_ms": missing_open, "status": "RECOVERY_FAILED",
                            "error": f"{type(recovery_error).__name__}: {recovery_error}"[:250],
                        })
            candles = sorted(candles, key=lambda row: row["t"])
            candles, history_trim = latest_contiguous_segment(candles, FOUR_HOURS_MS)
            if len(candles) < 300:
                raise RuntimeError(
                    f"Only {len(candles)} Wallex candles remain in latest contiguous segment "
                    f"after trimming {history_trim['discarded_before_latest_gap']} older bars"
                )
            quality = validate_candles(candles, FOUR_HOURS_MS)
            if quality["status"] != "PASS":
                raise RuntimeError(f"Wallex {symbol} 4h cadence failed: {quality['issues']}")
            data_quality = {"quality": quality, "history_trim": history_trim, "aggregation": aggregation, "gap_recovery": gap_recovery}
            fee, fee_source = extract_taker_fee(metadata)
            fee_verified = fee is not None
            if fee is None:
                override = os.getenv("WALLEX_TAKER_FEE_RATE")
                if override:
                    candidate = float(override)
                    if not 0 <= candidate <= 0.05:
                        raise ValueError("WALLEX_TAKER_FEE_RATE must be between 0 and 0.05")
                    fee, fee_source, fee_verified = candidate, "wallex_explicit_environment_override", True
                else:
                    fee, fee_source = 0.0006, "unverified_proxy_6bps_per_side"
            stats = metadata.get("stats") or {}
            try:
                base_volume_24h = float(stats["24h_volume"]) if stats.get("24h_volume") is not None else None
            except (TypeError, ValueError):
                base_volume_24h = None
            try:
                quote_volume_24h = float(stats["24h_quoteVolume"]) if stats.get("24h_quoteVolume") is not None else None
            except (TypeError, ValueError):
                quote_volume_24h = None
            jobs.append({
                "symbol": symbol, "candles": candles, "is_spot": True,
                "quote_volume_24h": quote_volume_24h,
                "base_volume_24h": base_volume_24h,
                "fee_rate_per_side": fee, "fee_source": fee_source,
                "fee_verified": fee_verified,
                "data_quality": data_quality,
            })
        except Exception as exc:
            errors.append({"exchange": "wallex", "symbol": symbol,
                           "error": f"{type(exc).__name__}: {exc}"[:400]})
    if not jobs:
        detail = "; ".join(row["error"] for row in errors)
        raise RuntimeError(f"No Wallex market passed data checks: {detail}")
    return jobs, errors


def load_wallex():
    """Backward-compatible single-market loader."""
    jobs, _ = load_wallex_markets()
    job = jobs[0]
    return None, job["symbol"], job["candles"], True

def load_funding(exchange_id, exchange, symbol, candles, is_spot=False):
    """Merge recent public funding history with recovered historical coverage."""
    if is_spot:
        return [], "not_applicable_spot"
    since = candles[0]["t"]
    records_by_time = {}
    source_parts = []
    if exchange is not None and exchange.has.get("fetchFundingRateHistory"):
        try:
            cursor = since
            until = candles[-1]["t"]
            for _ in range(20):
                rows = exchange.fetch_funding_rate_history(
                    symbol, since=cursor, limit=1000
                )
                if not rows:
                    break
                page_times = []
                for row in rows:
                    ts = row.get("timestamp")
                    rate = row.get("fundingRate")
                    if ts is not None and rate is not None:
                        timestamp = to_ms(ts)
                        records_by_time[timestamp] = {
                            "t": timestamp, "rate": float(rate)
                        }
                        page_times.append(timestamp)
                if not page_times:
                    break
                newest = max(page_times)
                if newest <= cursor or newest >= until - 8 * 60 * 60 * 1000:
                    break
                cursor = newest + 1
            if records_by_time:
                source_parts.append("live_public_paginated")
        except Exception as exc:
            print(f"FUNDING_PUBLIC_FETCH_WARNING {exchange_id}: {type(exc).__name__}: {exc}")

    funding_exchange_id = "kucoin" if exchange_id == "kucoinfutures" else exchange_id
    names = {
        "aster": "recovered_data/aster/BTCUSDT_funding.json",
        "hyperliquid": "recovered_data/hyperliquid/BTC_funding.json",
        "kucoin": "recovered_data/kucoin/XBTUSDTM_funding.json",
    }
    market_base = symbol.split("/")[0].split(":")[0].upper()
    market_quote = symbol.split("/")[1].split(":")[0].upper() if "/" in symbol else ""
    recovered_quotes = {"aster": "USDT", "hyperliquid": "USDC", "kucoin": "USDT"}
    expected_quote = recovered_quotes.get(funding_exchange_id, "USDT")
    path = ROOT / names[funding_exchange_id] if market_base in ("BTC", "XBT") and market_quote == expected_quote else None
    if path is not None and path.exists():
        raw = json.loads(path.read_text(encoding="utf-8"))
        recovered_count = 0
        for row in raw:
            ts = row.get("t", row.get("timepoint"))
            rate = row.get("rate", row.get("fundingRate"))
            if ts is not None and rate is not None:
                timestamp = to_ms(ts)
                records_by_time.setdefault(timestamp, {"t": timestamp, "rate": float(rate)})
                recovered_count += 1
        if recovered_count:
            source_parts.append("recovered_history")
    records = sorted(records_by_time.values(), key=lambda x: x["t"])
    if records:
        start_gap = records[0]["t"] - candles[0]["t"]
        end_gap = candles[-1]["t"] - records[-1]["t"]
        if start_gap > 24 * 60 * 60 * 1000 or end_gap > 24 * 60 * 60 * 1000:
            return [], "incomplete_coverage"
        in_window = [r["t"] for r in records
                     if candles[0]["t"] <= r["t"] <= candles[-1]["t"]]
        if len(in_window) < 2:
            return [], "incomplete_coverage"
        if max(b - a for a, b in zip(in_window, in_window[1:])) > 24 * 60 * 60 * 1000:
            return [], "funding_history_has_gaps"
        return records, "+".join(source_parts)
    return [], "missing"


def ema(values, period):
    out = [None] * len(values)
    if len(values) < period:
        return out
    current = sum(values[:period]) / period
    out[period - 1] = current
    alpha = 2.0 / (period + 1)
    for i in range(period, len(values)):
        current = values[i] * alpha + current * (1 - alpha)
        out[i] = current
    return out


def classify_regimes(candles):
    closes = [c["c"] for c in candles]
    fast, slow = ema(closes, 20), ema(closes, 50)
    result = ["ranging"] * len(candles)
    for i in range(len(candles)):
        if i < 60 or fast[i] is None or slow[i] is None or slow[i - 10] is None:
            continue
        slope = slow[i] / slow[i - 10] - 1.0 if slow[i - 10] else 0.0
        spread = fast[i] / slow[i] - 1.0 if slow[i] else 0.0
        if spread > 0.001 and slope > 0.001:
            result[i] = "bullish"
        elif spread < -0.001 and slope < -0.001:
            result[i] = "bearish"
    return result


def metrics(trades):
    returns = [float(t["net_ret"]) for t in trades]
    equity, peak, max_dd = 1.0, 1.0, 0.0
    wins, gross_profit, gross_loss = 0, 0.0, 0.0
    for value in returns:
        equity *= max(0.000001, 1.0 + value)
        peak = max(peak, equity)
        max_dd = min(max_dd, equity / peak - 1.0)
        if value > 0:
            wins += 1
            gross_profit += value
        elif value < 0:
            gross_loss += abs(value)
    return {
        "trades": len(returns),
        "total_return": equity - 1.0,
        "max_drawdown": max_dd,
        "win_rate": wins / len(returns) if returns else 0.0,
        "profit_factor": gross_profit / gross_loss if gross_loss else (99.0 if gross_profit else 0.0),
        "expectancy": sum(returns) / len(returns) if returns else 0.0,
    }


def funding_cost(records, entry_t, exit_t, side):
    sign = 1.0 if side == "LONG" else -1.0
    return sum(r["rate"] * sign for r in records if entry_t < r["t"] <= exit_t)


def enrich_trade(raw, candles, regimes, funding, fee_fallback=0.0006, fee_rate_override=None):
    if not isinstance(raw, dict):
        return None
    required = ("entry_t", "exit_t", "side", "entry_price", "exit_price")
    if any(raw.get(k) is None for k in required):
        return None
    entry_t, exit_t = to_ms(raw["entry_t"]), to_ms(raw["exit_t"])
    times = [c["t"] for c in candles]
    entry_i = bisect.bisect_left(times, entry_t)
    exit_i = bisect.bisect_left(times, exit_t)
    if entry_i >= len(times) or exit_i >= len(times) or entry_i > exit_i:
        return None
    if times[entry_i] != entry_t or times[exit_i] != exit_t:
        return None
    side = str(raw["side"]).upper()
    if side not in ("LONG", "SHORT"):
        return None
    entry_price = float(raw["entry_price"])
    exit_price = float(raw["exit_price"])
    if entry_price <= 0 or exit_price <= 0:
        return None
    entry_regime = regimes[entry_i]
    forced = False
    for i in range(entry_i + 1, exit_i + 1):
        if regimes[i] != entry_regime:
            exit_i = i
            exit_t = times[i]
            exit_price = candles[i]["c"]
            forced = True
            break
    gross = ((exit_price - entry_price) / entry_price if side == "LONG"
             else (entry_price - exit_price) / entry_price)
    fee_rate = float(fee_rate_override if fee_rate_override is not None else raw.get("fee_rate_per_side", fee_fallback))
    slip = SLIPPAGE_BPS_PER_SIDE / 10000.0
    funding = funding_cost(funding, entry_t, exit_t, side)
    net = gross - (2.0 * fee_rate) - (2.0 * slip) - funding
    return {
        "entry_t": entry_t, "exit_t": exit_t,
        "entry_index": entry_i, "exit_index": exit_i,
        "entry_regime": entry_regime, "side": side,
        "entry_price": entry_price, "exit_price": exit_price,
        "gross_ret": gross, "fee_rate_per_side": fee_rate,
        "slippage_round_trip": 2.0 * slip,
        "funding_cost": funding, "net_ret": net,
        "forced_regime_exit": forced,
    }


def load_strategy_registry():
    # Match the repository's existing recovered-strategy import contract.
    strategies = types.ModuleType("strategies")
    strategies.__path__ = []
    library = types.ModuleType("strategies.library")
    library.__path__ = [str(ROOT / "recovered_strategies" / "library")]
    sys.modules["strategies"] = strategies
    sys.modules["strategies.library"] = library
    return importlib.import_module("strategies.library.registry")


def evaluate_strategies(candles, regimes, funding, allow_short=True, fee_rate_override=None):
    registry = load_strategy_registry()

    evaluated, errors, incomplete = [], [], 0
    for name, (func, grid) in registry.CANDLE_STRATEGIES.items():
        try:
            combos = registry.expand_param_grid(grid)
        except Exception as exc:
            errors.append({"strategy": name, "stage": "parameter_grid", "error": str(exc)})
            continue
        for params in combos:
            try:
                raw_trades = func(candles, **params)
                if not isinstance(raw_trades, (list, tuple)):
                    continue
                trades = []
                for raw in raw_trades:
                    if not allow_short and isinstance(raw, dict) and str(raw.get("side", "")).upper() == "SHORT":
                        continue
                    item = enrich_trade(raw, candles, regimes, funding, fee_rate_override=fee_rate_override)
                    if item is None:
                        incomplete += 1
                    else:
                        item.update({"strategy": name, "params": params})
                        trades.append(item)
                if trades:
                    evaluated.append({"strategy": name, "params": params, "trades": trades})
            except Exception as exc:
                errors.append({
                    "strategy": name, "params": params,
                    "stage": "execution", "error": f"{type(exc).__name__}: {exc}"[:300],
                })
    return evaluated, errors, incomplete


def strategy_family(strategy_name, registry):
    families = (
        ("TREND_STRATEGIES", "trend"),
        ("MR_STRATEGIES", "mean_reversion"),
        ("MOMENTUM_STRATEGIES", "momentum"),
        ("VOL_STRATEGIES", "volatility"),
        ("VOLUME_STRATEGIES", "volume"),
        ("EXOTIC_STRATEGIES", "exotic"),
    )
    for attribute, family in families:
        if strategy_name in getattr(registry, attribute, {}):
            return family
    prefixes = (
        ("T_", "trend"), ("MR_", "mean_reversion"),
        ("MOM_", "momentum"), ("VOL_", "volatility"),
        ("VC_", "volume"), ("F_", "funding"),
    )
    for prefix, family in prefixes:
        if strategy_name.startswith(prefix):
            return family
    return "other"


def _entry_overlap_ratio(left, right):
    left_entries = {t["entry_index"] for t in left}
    right_entries = {t["entry_index"] for t in right}
    if not left_entries or not right_entries:
        return 0.0
    return len(left_entries & right_entries) / max(1, min(len(left_entries), len(right_entries)))


def _ensemble_portfolio_trades(candidates, training):
    rows = []
    for candidate in candidates:
        selected = candidate["train_trades"] if training else candidate["test_trades"]
        for trade in selected:
            row = dict(trade)
            row["strategy"] = candidate["run"]["strategy"]
            row["params"] = candidate["run"]["params"]
            row["ensemble_family"] = candidate["family"]
            row["ensemble_score"] = candidate["score"]
            rows.append(row)
    rows.sort(key=lambda t: (
        t["entry_index"], -float(t.get("ensemble_score", 0.0)),
        t["exit_index"], t.get("strategy", "")
    ))
    accepted, last_exit = [], -1
    for trade in rows:
        if trade["entry_index"] <= last_exit:
            continue
        accepted.append(trade)
        last_exit = trade["exit_index"]
    return accepted


def select_regime_strategies(evaluated, cutoff):
    """Select a diversified, multi-strategy portfolio per regime.

    Each member must pass its own train and untouched holdout gates. The
    combined, non-overlapping portfolio must pass the gates again. Strategy
    names and families are not duplicated within a regime, and a strategy
    name cannot be allocated to more than one regime.
    """
    registry = load_strategy_registry()
    selections, diagnostics = {}, {}
    used_strategy_names = set()

    for regime in REGIMES:
        best_by_name = {}
        rejection_counts = Counter()
        evaluated_runs = 0
        regime_trade_runs = 0
        for run in evaluated:
            name = run["strategy"]
            evaluated_runs += 1
            if name in used_strategy_names:
                rejection_counts["strategy_already_assigned_to_another_regime"] += 1
                continue
            regime_trades = [t for t in run["trades"] if t["entry_regime"] == regime]
            if not regime_trades:
                rejection_counts["no_trades_in_regime"] += 1
                continue
            regime_trade_runs += 1
            train = [
                t for t in regime_trades
                if t["entry_index"] < cutoff and t["exit_index"] < cutoff
            ]
            train_stats = metrics(train)
            if train_stats["trades"] < MIN_TRAIN_TRADES:
                rejection_counts["insufficient_training_trades"] += 1
                continue
            if train_stats["total_return"] <= 0:
                rejection_counts["training_net_return_not_positive"] += 1
                continue
            if train_stats["profit_factor"] <= 1.0:
                rejection_counts["training_profit_factor_not_above_one"] += 1
                continue
            if train_stats["max_drawdown"] < -MAX_TRAIN_DRAWDOWN:
                rejection_counts["training_drawdown_limit_exceeded"] += 1
                continue

            test = [
                t for t in regime_trades if t["entry_index"] >= cutoff
            ]
            test_stats = metrics(test)
            if test_stats["trades"] < MIN_TEST_TRADES:
                rejection_counts["insufficient_holdout_trades"] += 1
                continue
            if test_stats["total_return"] <= 0:
                rejection_counts["holdout_net_return_not_positive"] += 1
                continue
            if test_stats["profit_factor"] <= 1.0:
                rejection_counts["holdout_profit_factor_not_above_one"] += 1
                continue
            if test_stats["max_drawdown"] < -MAX_TEST_DRAWDOWN:
                rejection_counts["holdout_drawdown_limit_exceeded"] += 1
                continue

            score = (
                train_stats["expectancy"] * math.sqrt(train_stats["trades"])
                / max(abs(train_stats["max_drawdown"]), 0.01)
            )
            candidate = {
                "run": run, "family": strategy_family(name, registry),
                "score": score, "train_stats": train_stats,
                "test_stats": test_stats, "train_trades": train,
                "test_trades": test,
            }
            current = best_by_name.get(name)
            if current is None or score > current["score"]:
                best_by_name[name] = candidate

        candidates = sorted(best_by_name.values(), key=lambda c: c["score"], reverse=True)
        selected, selected_families = [], set()
        for candidate in candidates:
            if candidate["family"] in selected_families:
                continue
            candidate_entries = candidate["train_trades"] + candidate["test_trades"]
            if any(
                _entry_overlap_ratio(
                    candidate_entries,
                    chosen["train_trades"] + chosen["test_trades"]
                ) > MAX_ENTRY_OVERLAP_RATIO
                for chosen in selected
            ):
                continue
            selected.append(candidate)
            selected_families.add(candidate["family"])
            if len(selected) >= MAX_ENSEMBLE_MEMBERS:
                break

        if len(selected) < MIN_ENSEMBLE_MEMBERS:
            rejection_counts["insufficient_independent_families"] += (
                MIN_ENSEMBLE_MEMBERS - len(selected)
            )
            diagnostics[regime] = {
                "status": "inactive",
                "reason": "not_enough_independent_holdout_validated_members",
                "evaluated_parameter_runs": evaluated_runs,
                "parameter_runs_with_regime_trades": regime_trade_runs,
                "candidate_count": len(candidates),
                "selected_member_count": len(selected),
                "candidate_families": sorted({c["family"] for c in candidates}),
                "rejection_counts": dict(sorted(rejection_counts.items())),
            }
            continue

        train_portfolio = _ensemble_portfolio_trades(selected, training=True)
        test_portfolio = _ensemble_portfolio_trades(selected, training=False)
        train_stats = metrics(train_portfolio)
        test_stats = metrics(test_portfolio)
        accepted = (
            train_stats["trades"] >= MIN_TRAIN_TRADES
            and train_stats["total_return"] > 0
            and train_stats["profit_factor"] > 1.0
            and train_stats["max_drawdown"] >= -MAX_TRAIN_DRAWDOWN
            and test_stats["trades"] >= MIN_TEST_TRADES
            and test_stats["total_return"] > 0
            and test_stats["profit_factor"] > 1.0
            and test_stats["max_drawdown"] >= -MAX_TEST_DRAWDOWN
        )
        names = [c["run"]["strategy"] for c in selected]
        families = [c["family"] for c in selected]
        diagnostics[regime] = {
            "status": "active" if accepted else "inactive",
            "evaluated_parameter_runs": evaluated_runs,
            "parameter_runs_with_regime_trades": regime_trade_runs,
            "rejection_counts": dict(sorted(rejection_counts.items())),
            "strategies": names,
            "families": families,
            "member_scores": {c["run"]["strategy"]: c["score"] for c in selected},
            "training": train_stats,
            "holdout": test_stats,
            "holdout_gate_passed": accepted,
            "reason": "diversified_ensemble_passed_combined_gates"
                      if accepted else "combined_ensemble_gate_failed",
        }
        if accepted:
            members = []
            for candidate in selected:
                member = dict(candidate["run"])
                member["ensemble_family"] = candidate["family"]
                member["ensemble_score"] = candidate["score"]
                members.append(member)
                used_strategy_names.add(candidate["run"]["strategy"])
            selections[regime] = {
                "members": members,
                "strategies": names,
                "families": families,
            }

    return selections, diagnostics


def paper_replay(selections, cutoff):
    trades = []
    for regime, selection in selections.items():
        members = selection.get("members", [selection]) if isinstance(selection, dict) else [selection]
        for run in members:
            for trade in run["trades"]:
                if trade["entry_regime"] == regime and trade["entry_index"] >= cutoff:
                    row = dict(trade)
                    row["regime"] = regime
                    row["strategy"] = run["strategy"]
                    row["params"] = run["params"]
                    row["ensemble_family"] = run.get("ensemble_family", "legacy")
                    row["ensemble_score"] = run.get("ensemble_score", 0.0)
                    trades.append(row)
    trades.sort(key=lambda x: (
        x["entry_index"], -float(x.get("ensemble_score", 0.0)),
        x["exit_index"], x.get("strategy", "")
    ))
    equity = STARTING_EQUITY
    peak = equity
    max_dd = 0.0
    last_exit = -1
    accepted, skipped_overlap = [], 0
    for trade in trades:
        if trade["entry_index"] <= last_exit:
            skipped_overlap += 1
            continue
        exposure_return = trade["net_ret"] * PAPER_EXPOSURE
        pnl = equity * exposure_return
        equity += pnl
        peak = max(peak, equity)
        max_dd = min(max_dd, equity / peak - 1.0)
        last_exit = trade["exit_index"]
        row = dict(trade)
        row.update({"equity_before": equity - pnl, "pnl": pnl, "equity_after": equity})
        accepted.append(row)
    return {
        "mode": "paper_only",
        "starting_equity": STARTING_EQUITY,
        "ending_equity": equity,
        "net_return": equity / STARTING_EQUITY - 1.0,
        "max_drawdown": max_dd,
        "exposure_fraction": PAPER_EXPOSURE,
        "executed_trades": len(accepted),
        "skipped_overlaps": skipped_overlap,
        "selected_strategies": sorted({t["strategy"] for t in accepted}),
        "forced_regime_exits": sum(1 for t in accepted if t.get("forced_regime_exit")),
        "trades": accepted,
    }


def save_reports(exchange_id, symbol, candles, funding_source, is_spot, evaluated,
                 errors, incomplete, selections, diagnostics, paper,
                 fee_rate_per_side=0.0006, fee_source="proxy_6bps_per_side",
                 data_quality=None):
    stamp = utc_now().strftime("%Y%m%dT%H%M%SZ")
    symbol_slug = "".join(ch if ch.isalnum() or ch in "._-" else "_" for ch in symbol).strip("_")
    out = ROOT / "reports" / "automated_regime_paper" / stamp / exchange_id / symbol_slug
    out.mkdir(parents=True, exist_ok=True)
    summary = {
        "created_utc": utc_now().isoformat(),
        "exchange": exchange_id, "symbol": symbol, "timeframe": TIMEFRAME,
        "market_type": "spot" if is_spot else "perpetual",
        "short_selling_allowed": not is_spot,
        "candles": len(candles), "first_candle_utc": datetime.fromtimestamp(candles[0]["t"]/1000, timezone.utc).isoformat(),
        "last_candle_utc": datetime.fromtimestamp(candles[-1]["t"]/1000, timezone.utc).isoformat(),
        "data_quality": data_quality or {"quality": validate_candles(candles, FOUR_HOURS_MS)},
        "volume_unit": ("wallex_udf_native_volume_sum_unverified_unit" if exchange_id == "wallex"
                        else "ccxt_unified_ohlcv_native; not cross-venue normalized"),
        "funding_source": funding_source,
        "strategy_runs_with_trades": len(evaluated),
        "strategy_errors": len(errors), "incomplete_trade_records": incomplete,
        "training_fraction": TRAIN_FRACTION,
        "fee_model": {
            "source": fee_source, "taker_fee_per_side": fee_rate_per_side,
            "verified": not (fee_source.startswith("proxy") or fee_source.startswith("unverified")),
        },
        "slippage_bps_per_side": SLIPPAGE_BPS_PER_SIDE,
        "funding_costs": "historical funding applied by side for perpetual venues; spot venues have no funding charge",
        "regime_distribution": dict(Counter(classify_regimes(candles))),
        "regime_transition_count": sum(
            1 for left, right in zip(classify_regimes(candles), classify_regimes(candles)[1:])
            if left != right
        ),
        "selections": diagnostics, "paper": {k:v for k,v in paper.items() if k != "trades"},
        "safety": "No exchange order endpoints or live trading credentials are used.",
    }
    (out / "summary.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False, default=str), encoding="utf-8")
    (out / "strategy_errors.json").write_text(json.dumps(errors, indent=2, ensure_ascii=False), encoding="utf-8")
    with (out / "paper_trades.csv").open("w", newline="", encoding="utf-8") as f:
        rows = paper["trades"]
        fields = ["strategy","ensemble_family","ensemble_score","regime","side","entry_t","exit_t","entry_price","exit_price",
                  "gross_ret","fee_rate_per_side","slippage_round_trip","funding_cost",
                  "net_ret","pnl","equity_before","equity_after","forced_regime_exit"]
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for row in rows:
            w.writerow({k: row.get(k) for k in fields})
    return out, summary



def main():
    all_summaries, failures, markets_requested = [], [], []
    for exchange_id in EXCHANGES:
        if exchange_id == "wallex":
            exchange = None
            try:
                market_jobs, market_errors = load_wallex_markets()
                failures.extend(market_errors)
                for error in market_errors:
                    print("MARKET_FAILED", json.dumps(error, ensure_ascii=False))
            except Exception as exc:
                failures.append({"exchange": exchange_id, "symbol": None,
                                 "error": f"{type(exc).__name__}: {exc}"[:400]})
                print("EXCHANGE_FAILED", json.dumps(failures[-1], ensure_ascii=False))
                continue
        else:
            try:
                exchange, market_jobs, market_errors = load_ccxt_markets(exchange_id)
                failures.extend(market_errors)
                for error in market_errors:
                    print("MARKET_FAILED", json.dumps(error, ensure_ascii=False))
            except Exception as exc:
                failures.append({"exchange": exchange_id, "symbol": None,
                                 "error": f"{type(exc).__name__}: {exc}"[:400]})
                print("EXCHANGE_FAILED", json.dumps(failures[-1], ensure_ascii=False))
                continue

        for job in market_jobs:
            symbol, candles, is_spot = job["symbol"], job["candles"], job["is_spot"]
            fee_rate, fee_source = job["fee_rate_per_side"], job["fee_source"]
            markets_requested.append({"exchange": exchange_id, "symbol": symbol})
            try:
                funding, funding_source = load_funding(exchange_id, exchange, symbol, candles, is_spot)
                if not is_spot and not funding:
                    raise RuntimeError("Funding history unavailable; refusing to score perpetual trades without funding costs")
                regimes = classify_regimes(candles)
                cutoff = int(len(candles) * TRAIN_FRACTION)
                evaluated, errors, incomplete = evaluate_strategies(
                    candles, regimes, funding, allow_short=not is_spot,
                    fee_rate_override=fee_rate,
                )
                if incomplete:
                    selections = {}
                    diagnostics = {
                        regime: {"status": "inactive", "reason": "trade_metadata_audit_failed",
                                 "incomplete_records": incomplete}
                        for regime in REGIMES
                    }
                else:
                    selections, diagnostics = select_regime_strategies(evaluated, cutoff)
                paper = paper_replay(selections, cutoff)
                out, summary = save_reports(
                    exchange_id, symbol, candles, funding_source, is_spot, evaluated,
                    errors, incomplete, selections, diagnostics, paper,
                    fee_rate_per_side=fee_rate, fee_source=fee_source,
                    data_quality=job.get("data_quality"),
                )
                all_summaries.append({
                    "exchange": exchange_id, "symbol": symbol,
                    "market_type": "spot" if is_spot else "perpetual",
                    "candles": len(candles), "selected_regimes": list(selections),
                    "selected_strategies": paper.get("selected_strategies", []),
                    "paper_trades": paper["executed_trades"],
                    "paper_return": paper["net_return"],
                    "quote_volume_24h": job.get("quote_volume_24h"),
                    "base_volume_24h": job.get("base_volume_24h"),
                    "fee_rate_per_side": fee_rate, "fee_source": fee_source,
                    "fee_verified": job.get("fee_verified", not (fee_source.startswith("proxy") or fee_source.startswith("unverified"))),
                    "data_quality": job.get("data_quality"),
                    "report": str(out.relative_to(ROOT)),
                    "funding_source": funding_source,
                })
                print("MARKET_RESULT", json.dumps(all_summaries[-1], ensure_ascii=False))
            except Exception as exc:
                failure = {"exchange": exchange_id, "symbol": symbol,
                           "error": f"{type(exc).__name__}: {exc}"[:400]}
                failures.append(failure)
                print("MARKET_FAILED", json.dumps(failure, ensure_ascii=False))

    root_out = ROOT / "reports" / "automated_regime_paper"
    root_out.mkdir(parents=True, exist_ok=True)
    completed_venues = sorted({row["exchange"] for row in all_summaries})
    run_summary = {
        "created_utc": utc_now().isoformat(),
        "mode": "paper_only",
        "exchanges_requested": list(EXCHANGES),
        "exchanges_completed": all_summaries,
        "venues_completed": completed_venues,
        "markets_requested": markets_requested,
        "market_selection_policy": (
            f"BTC plus up to {MAX_ASSETS_PER_EXCHANGE - 1} highest-24h-quote-volume "
            "USDT/USDC markets per CCXT product venue (KuCoin spot and futures separate); "
            "Wallex BTCTMN/BTCUSDT use 1h UDF bars aggregated to complete 4h candles."
        ),
        "failures": failures,
        "safety": "Research and paper simulation only; no live orders, withdrawals or secret readback.",
    }
    (root_out / "latest_summary.json").write_text(
        json.dumps(run_summary, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    lines = ["Automated Price_bot regime research — PAPER ONLY"]
    for row in all_summaries:
        lines.append(
            f'{row["exchange"]} {row["symbol"]} ({row["market_type"]}): candles={row["candles"]}, '
            f'active_regimes={",".join(row["selected_regimes"]) or "none"}, '
            f'strategies={",".join(row.get("selected_strategies", [])) or "none"}, '
            f'fee={row["fee_rate_per_side"]:.4%}/{row["fee_source"]}, '
            f'paper_trades={row["paper_trades"]}, return={row["paper_return"]:.2%}'
        )
    for row in failures:
        lines.append(f'{row["exchange"]} {row.get("symbol") or ""}: FAILED — {row["error"]}')
    lines.append("No live exchange orders were sent.")
    message = "\n".join(lines)
    print(message)
    summary_path = os.getenv("GITHUB_STEP_SUMMARY")
    if summary_path:
        with open(summary_path, "a", encoding="utf-8") as handle:
            handle.write("\n".join(lines) + "\n")
    if not all_summaries:
        print("PAPER_RUN_FAILED: no market completed")
        return 1
    if len(completed_venues) < len(EXCHANGES):
        print("PAPER_RUN_PARTIAL: at least one configured venue has no completed market")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
