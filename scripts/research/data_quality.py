"""Strict OHLCV quality checks and safe 1h -> 4h aggregation.

No exchange connectivity lives in this module. Timestamps are candle-open UTC
milliseconds; volume is preserved in the source venue's base-volume units.
"""
from __future__ import annotations

import math
from collections import defaultdict

HOUR_MS = 60 * 60 * 1000
FOUR_HOURS_MS = 4 * HOUR_MS


def to_ms(value):
    """Normalize seconds or milliseconds to Unix milliseconds."""
    value = int(float(value))
    return value * 1000 if value < 10**12 else value


def normalize_ohlcv(rows):
    """Return (sorted candles, diagnostics); never silently invent missing bars."""
    by_time = {}
    invalid = 0
    duplicates = 0
    for row in rows:
        try:
            if isinstance(row, dict):
                stamp = row.get("t", row.get("timestamp"))
                values = [row[k] for k in ("o", "h", "l", "c")]
                volume = row.get("v")
            else:
                stamp = row[0]
                values = list(row[1:5])
                volume = row[5] if len(row) > 5 else None
            if stamp is None or volume is None:
                raise ValueError("timestamp and volume are required")
            t = to_ms(stamp)
            o, h, low, close = (float(x) for x in values)
            v = float(volume)
            if not all(math.isfinite(x) for x in (o, h, low, close, v)):
                raise ValueError("non-finite OHLCV")
            if min(o, h, low, close) <= 0 or v < 0:
                raise ValueError("non-positive price or negative volume")
            if h < max(o, low, close) or low > min(o, h, close):
                raise ValueError("invalid high/low bounds")
            if t in by_time:
                duplicates += 1
            by_time[t] = {"t": t, "o": o, "h": h, "l": low, "c": close, "v": v}
        except (TypeError, ValueError, KeyError, IndexError, OverflowError):
            invalid += 1
    candles = [by_time[t] for t in sorted(by_time)]
    return candles, {
        "input_rows": len(rows),
        "valid_rows": len(candles),
        "invalid_rows": invalid,
        "duplicate_rows": duplicates,
    }


def validate_candles(candles, timeframe_ms=FOUR_HOURS_MS, now_ms=None,
                     max_stale_intervals=2, require_utc_alignment=True):
    """Validate order, duplicates, timeframe cadence, gaps and freshness."""
    import time

    now_ms = int(now_ms if now_ms is not None else time.time() * 1000)
    issues = []
    if not candles:
        return {
            "status": "FAIL", "count": 0, "issues": ["no_candles"],
            "gap_count": 0, "misaligned_count": 0, "staleness_ms": None,
        }

    times = [int(c["t"]) for c in candles]
    if times != sorted(times):
        issues.append("timestamps_not_sorted")
    if len(times) != len(set(times)):
        issues.append("duplicate_timestamps")
    misaligned = sum(1 for t in times if require_utc_alignment and t % timeframe_ms != 0)
    if misaligned:
        issues.append("timestamps_not_utc_timeframe_aligned")

    deltas = [b - a for a, b in zip(times, times[1:])]
    nonpositive = sum(1 for d in deltas if d <= 0)
    if nonpositive:
        issues.append("non_increasing_timestamps")
    gaps = [d for d in deltas if d > timeframe_ms]
    irregular = [d for d in deltas if d != timeframe_ms]
    gap_details = [
        {
            "previous_timestamp_ms": times[i],
            "next_timestamp_ms": times[i + 1],
            "gap_ms": deltas[i],
            "missing_intervals": max(0, deltas[i] // timeframe_ms - 1),
        }
        for i in range(len(deltas)) if deltas[i] > timeframe_ms
    ]
    if gaps:
        issues.append("missing_candle_intervals")
    if any(0 < d < timeframe_ms for d in deltas):
        issues.append("sub_timeframe_intervals")

    expected_last_open = (now_ms // timeframe_ms) * timeframe_ms - timeframe_ms
    staleness = expected_last_open - times[-1]
    if staleness > max_stale_intervals * timeframe_ms:
        issues.append("stale_latest_candle")
    if staleness < -timeframe_ms:
        issues.append("future_candle_timestamp")

    return {
        "status": "PASS" if not issues else "FAIL",
        "count": len(candles),
        "timeframe_ms": timeframe_ms,
        "first_timestamp_ms": times[0],
        "last_timestamp_ms": times[-1],
        "gap_count": len(gaps),
        "largest_gap_ms": max(gaps) if gaps else 0,
        "gap_details": gap_details,
        "irregular_interval_count": len(irregular),
        "misaligned_count": misaligned,
        "staleness_ms": staleness,
        "issues": issues,
    }



def latest_contiguous_segment(candles, timeframe_ms=FOUR_HOURS_MS):
    """Keep only the newest gap-free segment; never synthesize missing bars."""
    ordered = sorted(candles, key=lambda row: int(row["t"]))
    last_break = 0
    gap_details = []
    for index in range(1, len(ordered)):
        delta = int(ordered[index]["t"]) - int(ordered[index - 1]["t"])
        if delta != timeframe_ms:
            gap_details.append({
                "previous_timestamp_ms": int(ordered[index - 1]["t"]),
                "next_timestamp_ms": int(ordered[index]["t"]),
                "gap_ms": delta,
                "missing_intervals": max(0, delta // timeframe_ms - 1),
            })
            last_break = index
    retained = ordered[last_break:]
    return retained, {
        "input_count": len(ordered),
        "retained_count": len(retained),
        "discarded_before_latest_gap": last_break,
        "gap_count_before_trim": len(gap_details),
        "latest_gap": gap_details[-1] if gap_details else None,
        "policy": "keep_latest_contiguous_segment_no_synthetic_candles",
    }

def parse_wallex_udf(payload):
    """Parse UDF arrays strictly; volume must be present and aligned."""
    if not isinstance(payload, dict) or payload.get("s") != "ok":
        status = payload.get("s") if isinstance(payload, dict) else None
        raise ValueError(f"Wallex UDF status is not ok: {status}")
    keys = ("t", "o", "h", "l", "c", "v")
    arrays = {key: payload.get(key) for key in keys}
    if any(not isinstance(value, list) for value in arrays.values()):
        raise ValueError("Wallex UDF response must contain t/o/h/l/c/v arrays")
    lengths = {len(value) for value in arrays.values()}
    if len(lengths) != 1 or not lengths or next(iter(lengths)) == 0:
        raise ValueError("Wallex UDF OHLCV arrays are empty or have mismatched lengths")
    rows = list(zip(*(arrays[key] for key in keys)))
    candles, diagnostics = normalize_ohlcv(rows)
    if diagnostics["invalid_rows"] or diagnostics["duplicate_rows"]:
        raise ValueError(f"Wallex UDF contains invalid/duplicate rows: {diagnostics}")
    return candles, diagnostics


def aggregate_hourly_to_4h(hourly_candles, now_ms=None):
    """Aggregate only complete, contiguous, UTC-aligned groups of four 1h bars."""
    import time

    now_ms = int(now_ms if now_ms is not None else time.time() * 1000)
    by_time = {int(row["t"]): row for row in hourly_candles}
    groups = defaultdict(list)
    for stamp, row in by_time.items():
        group_start = (stamp // FOUR_HOURS_MS) * FOUR_HOURS_MS
        groups[group_start].append(row)

    aggregated = []
    incomplete_groups = 0
    for start in sorted(groups):
        # Exclude any still-forming 4h bucket.
        if start + FOUR_HOURS_MS > now_ms:
            continue
        rows = sorted(groups[start], key=lambda row: row["t"])
        expected = [start + i * HOUR_MS for i in range(4)]
        actual = [int(row["t"]) for row in rows]
        if actual != expected:
            incomplete_groups += 1
            continue
        aggregated.append({
            "t": start,
            "o": rows[0]["o"],
            "h": max(row["h"] for row in rows),
            "l": min(row["l"] for row in rows),
            "c": rows[-1]["c"],
            "v": sum(row["v"] for row in rows),
        })
    return aggregated, {
        "hourly_rows": len(hourly_candles),
        "four_hour_rows": len(aggregated),
        "incomplete_groups_dropped": incomplete_groups,
        "volume_unit": "wallex_udf_native_volume_sum_unverified_unit",
        "source_timeframe_ms": HOUR_MS,
        "target_timeframe_ms": FOUR_HOURS_MS,
    }



def aggregate_subinterval_to_4h(source_candles, group_start_ms, source_interval_ms, label):
    """Build a 4h candle only from a complete, aligned lower-timeframe series."""
    if source_interval_ms <= 0 or FOUR_HOURS_MS % source_interval_ms:
        raise ValueError("Source interval must divide the 4h target interval exactly")
    expected_count = FOUR_HOURS_MS // source_interval_ms
    expected = [group_start_ms + i * source_interval_ms for i in range(expected_count)]
    ordered = sorted(source_candles, key=lambda row: int(row["t"]))
    actual = [int(row["t"]) for row in ordered]
    if actual != expected:
        missing = sorted(set(expected) - set(actual))
        extra = sorted(set(actual) - set(expected))
        raise ValueError(
            f"Incomplete {label} recovery window: expected {expected_count} bars, "
            f"got {len(actual)}; missing={len(missing)}, extra={len(extra)}"
        )
    return {
        "t": group_start_ms,
        "o": ordered[0]["o"],
        "h": max(row["h"] for row in ordered),
        "l": min(row["l"] for row in ordered),
        "c": ordered[-1]["c"],
        "v": sum(row["v"] for row in ordered),
    }, {
        "status": f"RECOVERED_FROM_COMPLETE_{label}",
        "source_rows": len(ordered),
        "volume_unit": "wallex_udf_native_volume_sum_unverified_unit",
    }


def aggregate_minute_to_4h(minute_candles, group_start_ms):
    return aggregate_subinterval_to_4h(minute_candles, group_start_ms, 60_000, "1M")


def aggregate_five_minute_to_4h(candles, group_start_ms):
    return aggregate_subinterval_to_4h(candles, group_start_ms, 5 * 60_000, "5M")


def aggregate_fifteen_minute_to_4h(candles, group_start_ms):
    return aggregate_subinterval_to_4h(candles, group_start_ms, 15 * 60_000, "15M")

def extract_taker_fee(market_metadata):
    """Extract only explicit fee metadata; do not silently substitute a proxy."""
    if not isinstance(market_metadata, dict):
        return None, "unverified_missing_market_metadata"
    for key in ("taker", "takerFee", "taker_fee", "takerFeeRate", "taker_fee_rate"):
        value = market_metadata.get(key)
        try:
            rate = float(value)
        except (TypeError, ValueError):
            continue
        if math.isfinite(rate) and 0 <= rate <= 0.05:
            return rate, f"market_metadata:{key}"
    return None, "unverified_fee_not_exposed"
