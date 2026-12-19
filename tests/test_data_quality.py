import unittest

import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "research" / "automated_regime_paper.py"
spec = importlib.util.spec_from_file_location("p2_automated_regime_paper", SCRIPT)
engine = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = engine
spec.loader.exec_module(engine)

from scripts.research.data_quality import (
    FOUR_HOURS_MS,
    HOUR_MS,
    aggregate_hourly_to_4h,
    aggregate_minute_to_4h,
    aggregate_five_minute_to_4h,
    aggregate_fifteen_minute_to_4h,
    extract_taker_fee,
    latest_contiguous_segment,
    normalize_ohlcv,
    parse_wallex_udf,
    validate_candles,
)


class DataQualityTests(unittest.TestCase):
    def hourly(self, stamps):
        return [
            {"t": t, "o": 100+i, "h": 102+i, "l": 99+i,
             "c": 101+i, "v": 2.5}
            for i, t in enumerate(stamps)
        ]

    def test_normalizer_reports_invalid_and_duplicate_rows(self):
        base = 1_700_000_000_000
        rows = [
            [base, 100, 102, 99, 101, 2],
            [base, 100, 103, 99, 102, 3],
            [base + HOUR_MS, 101, 103, 100, 102, 2],
            [base + 2 * HOUR_MS, 101, 100, 99, 102, 2],  # invalid high/low
        ]
        candles, report = normalize_ohlcv(rows)
        self.assertEqual(len(candles), 2)
        self.assertEqual(report["duplicate_rows"], 1)
        self.assertEqual(report["invalid_rows"], 1)

    def test_validator_passes_aligned_contiguous_fresh_4h_candles(self):
        now = 2 * FOUR_HOURS_MS + 1
        candles = [
            {"t": i * FOUR_HOURS_MS, "o": 100, "h": 102,
             "l": 99, "c": 101, "v": 5}
            for i in range(2)
        ]
        report = validate_candles(candles, now_ms=now)
        self.assertEqual(report["status"], "PASS")
        self.assertEqual(report["gap_count"], 0)
        self.assertEqual(report["misaligned_count"], 0)

    def test_latest_contiguous_segment_discards_older_history_without_filling_gap(self):
        candles = [
            {"t": i * FOUR_HOURS_MS, "o": 100, "h": 102,
             "l": 99, "c": 101, "v": 5}
            for i in (0, 1, 2, 4, 5, 6)
        ]
        latest, report = latest_contiguous_segment(candles, FOUR_HOURS_MS)
        self.assertEqual([row["t"] for row in latest],
                         [4*FOUR_HOURS_MS, 5*FOUR_HOURS_MS, 6*FOUR_HOURS_MS])
        self.assertEqual(report["discarded_before_latest_gap"], 3)
        self.assertEqual(report["gap_count_before_trim"], 1)
        quality = validate_candles(latest, FOUR_HOURS_MS, now_ms=8*FOUR_HOURS_MS+1)
        self.assertEqual(quality["status"], "PASS")

    def test_validator_fails_on_missing_intervals(self):
        now = 8 * FOUR_HOURS_MS + 1
        candles = [
            {"t": 0, "o": 100, "h": 102, "l": 99, "c": 101, "v": 5},
            {"t": 2 * FOUR_HOURS_MS, "o": 100, "h": 102, "l": 99, "c": 101, "v": 5},
        ]
        report = validate_candles(candles, now_ms=now)
        self.assertEqual(report["status"], "FAIL")
        self.assertIn("missing_candle_intervals", report["issues"])

    def test_validator_fails_on_misaligned_timestamps_and_stale_data(self):
        now = 20 * FOUR_HOURS_MS + 1
        candles = [
            {"t": 1, "o": 100, "h": 102, "l": 99, "c": 101, "v": 5},
        ]
        report = validate_candles(candles, now_ms=now)
        self.assertEqual(report["status"], "FAIL")
        self.assertIn("timestamps_not_utc_timeframe_aligned", report["issues"])
        self.assertIn("stale_latest_candle", report["issues"])

    def test_wallex_udf_requires_complete_arrays_and_volume(self):
        payload = {
            "s": "ok",
            "t": [0, HOUR_MS // 1000],
            "o": ["100", "101"], "h": ["102", "103"],
            "l": ["99", "100"], "c": ["101", "102"],
            "v": ["2", "3"],
        }
        candles, report = parse_wallex_udf(payload)
        self.assertEqual(len(candles), 2)
        self.assertEqual(report["invalid_rows"], 0)
        del payload["v"]
        with self.assertRaises(ValueError):
            parse_wallex_udf(payload)

    def test_hourly_resampler_uses_only_complete_utc_4h_buckets(self):
        rows = self.hourly([0, HOUR_MS, 2*HOUR_MS, 3*HOUR_MS,
                            4*HOUR_MS, 5*HOUR_MS, 7*HOUR_MS])
        candles, report = aggregate_hourly_to_4h(rows, now_ms=8*HOUR_MS)
        self.assertEqual(len(candles), 1)
        self.assertEqual(candles[0]["t"], 0)
        self.assertEqual(candles[0]["o"], 100)
        self.assertEqual(candles[0]["c"], 104)
        self.assertEqual(candles[0]["v"], 10.0)
        self.assertEqual(report["incomplete_groups_dropped"], 1)

    def test_minute_recovery_requires_all_240_bars(self):
        base = (1_700_000_000_000 // FOUR_HOURS_MS) * FOUR_HOURS_MS
        rows = [
            {"t": base + i * 60_000, "o": 100+i/100, "h": 102+i/100,
             "l": 99+i/100, "c": 101+i/100, "v": 1.0}
            for i in range(240)
        ]
        candle, report = aggregate_minute_to_4h(rows, base)
        self.assertEqual(candle["t"], base)
        self.assertEqual(candle["o"], 100)
        self.assertEqual(candle["v"], 240.0)
        self.assertEqual(report["status"], "RECOVERED_FROM_COMPLETE_1M")
        with self.assertRaises(ValueError):
            aggregate_minute_to_4h(rows[:-1], base)

    def test_five_and_fifteen_minute_recovery_require_complete_windows(self):
        base = (1_700_000_000_000 // FOUR_HOURS_MS) * FOUR_HOURS_MS
        five = [
            {"t": base + i * 5 * 60_000, "o": 100+i, "h": 102+i,
             "l": 99+i, "c": 101+i, "v": 2.0}
            for i in range(48)
        ]
        fifteen = [
            {"t": base + i * 15 * 60_000, "o": 100+i, "h": 102+i,
             "l": 99+i, "c": 101+i, "v": 3.0}
            for i in range(16)
        ]
        c5, r5 = aggregate_five_minute_to_4h(five, base)
        c15, r15 = aggregate_fifteen_minute_to_4h(fifteen, base)
        self.assertEqual(c5["v"], 96.0)
        self.assertEqual(c15["v"], 48.0)
        self.assertEqual(r5["status"], "RECOVERED_FROM_COMPLETE_5M")
        self.assertEqual(r15["status"], "RECOVERED_FROM_COMPLETE_15M")
        with self.assertRaises(ValueError):
            aggregate_five_minute_to_4h(five[:-1], base)

    def test_hourly_resampler_excludes_open_4h_bucket(self):
        rows = self.hourly([0, HOUR_MS, 2*HOUR_MS, 3*HOUR_MS,
                            4*HOUR_MS, 5*HOUR_MS, 6*HOUR_MS, 7*HOUR_MS])
        candles, _ = aggregate_hourly_to_4h(rows, now_ms=7*HOUR_MS)
        self.assertEqual([row["t"] for row in candles], [0])

    def test_kucoin_futures_market_selection_is_separate_from_spot(self):
        markets = {
            "BTC/USDT": {"active": True, "base": "BTC", "quote": "USDT",
                         "spot": True, "swap": False},
            "BTC/USDT:USDT": {"active": True, "base": "BTC", "quote": "USDT",
                              "spot": False, "swap": True, "linear": True},
        }
        tickers = {
            "BTC/USDT": {"quoteVolume": 1000},
            "BTC/USDT:USDT": {"quoteVolume": 2000},
        }
        spot = engine.select_market_candidates(markets, tickers, "kucoin", max_assets=1)
        futures = engine.select_market_candidates(markets, tickers, "kucoinfutures", max_assets=1)
        self.assertEqual(spot[0]["symbol"], "BTC/USDT")
        self.assertEqual(futures[0]["symbol"], "BTC/USDT:USDT")

    def test_paper_normalizer_fails_closed_on_duplicate_or_invalid_rows(self):
        base = 1_700_000_000_000
        valid = [base, 100, 102, 99, 101, 2]
        with self.assertRaises(ValueError):
            engine.normalize_candles([valid, valid])
        with self.assertRaises(ValueError):
            engine.normalize_candles([[base, 100, 99, 101, 98, 2]])

    def test_fee_extraction_never_guesses(self):
        self.assertEqual(extract_taker_fee({"takerFeeRate": "0.001"}),
                         (0.001, "market_metadata:takerFeeRate"))
        self.assertEqual(extract_taker_fee({}),
                         (None, "unverified_fee_not_exposed"))
        self.assertEqual(extract_taker_fee({"taker": "unknown"})[0], None)


if __name__ == "__main__":
    unittest.main()
