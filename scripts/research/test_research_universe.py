import importlib.util
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path("scripts/research/build_research_universe.py")
SPEC = importlib.util.spec_from_file_location("research_universe", SCRIPT)
MOD = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MOD)


class ResearchUniverseCatalogTests(unittest.TestCase):
    def test_detects_ohlcv_records(self):
        rows = [{"t": 1, "o": 10, "h": 12, "l": 9, "c": 11, "v": 4}]
        kind, parsed = MOD.infer_kind(Path("ETHUSDT_4h.json"), rows)
        self.assertEqual(kind, "ohlcv")
        self.assertEqual(parsed, rows)

    def test_detects_kucoin_funding_schema(self):
        rows = [{"timepoint": 1729713600, "fundingRate": 0.0001}]
        kind, parsed = MOD.infer_kind(Path("XBTUSDTM_funding.json"), rows)
        self.assertEqual(kind, "funding")
        stats = MOD.inspect_records(kind, parsed)
        self.assertEqual(stats["timestamp_unit"], "seconds")
        self.assertEqual(stats["start"], 1729713600000)

    def test_timeframe_folder_overrides_misleading_filename(self):
        self.assertEqual(
            MOD.timeframe(Path("recovered_data/wallex/TMN/1h/USDTTMN_4h.json")),
            "1h",
        )

    def test_detects_funding_records(self):
        rows = [{"t": 1, "rate": 0.0001}]
        kind, parsed = MOD.infer_kind(Path("BTC_funding.json"), rows)
        self.assertEqual(kind, "funding")
        self.assertEqual(parsed, rows)

    def test_rejects_invalid_ohlcv_and_counts_duplicates(self):
        rows = [
            {"t": 1, "o": 10, "h": 12, "l": 9, "c": 11, "v": 4},
            {"t": 1, "o": 10, "h": 12, "l": 9, "c": 11, "v": 4},
            {"t": 2, "o": 10, "h": 8, "l": 9, "c": 11, "v": 4},
        ]
        stats = MOD.inspect_records("ohlcv", rows)
        self.assertEqual(stats["valid_rows"], 2)
        self.assertEqual(stats["invalid_rows"], 1)
        self.assertEqual(stats["duplicates"], 1)

    def test_detects_daily_timeframe(self):
        self.assertEqual(MOD.timeframe(Path("BTCUSDT_1d.json")), "1d")

    def test_wallex_daily_close_is_catalogued_without_fake_ohlcv(self):
        stats = MOD.inspect_daily_close({
            "2026-01-01": 100.0,
            "2026-01-02": 100.0,
            "bad-date": -1.0,
        })
        self.assertEqual(stats["valid_rows"], 2)
        self.assertEqual(stats["invalid_rows"], 1)
        self.assertEqual(stats["flat_close_steps"], 1)

    def test_unknown_aggregate_is_not_mislabeled_as_candles(self):
        kind, _ = MOD.infer_kind(Path("wallex_tmn_all.json"), {"BTC": [1, 2, 3]})
        self.assertEqual(kind, "aggregate_or_unknown")


if __name__ == "__main__":
    unittest.main(verbosity=2)
