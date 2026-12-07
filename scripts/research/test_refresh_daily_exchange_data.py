import unittest

from refresh_daily_exchange_data import base_from_file, normalize_rows


class DailyRefreshTests(unittest.TestCase):
    def test_normalizes_only_valid_closed_ohlcv_rows(self):
        rows = [
            [1000, 10, 12, 9, 11, 100],
            [2000, 11, 10, 8, 9, 100],  # invalid high below open
            [3000, 9, 10, 8, 9, 0],
            [4000, 9, 10, 8, 9, -1],
            [5000, 9, 10, 8, 9, 10],  # cutoff boundary excluded
        ]
        out = normalize_rows(rows, 5000)
        self.assertEqual(list(out), [1000, 3000])
        self.assertEqual(out[1000]["c"], 11.0)

    def test_extracts_base_symbols_from_normalized_file_names(self):
        from pathlib import Path
        self.assertEqual(base_from_file(Path("BTCUSDT_1d.json"), "aster"), "BTC")
        self.assertEqual(base_from_file(Path("ADA_1d.json"), "hyperliquid"), "ADA")
        self.assertEqual(base_from_file(Path("XBT_1d.json"), "hyperliquid"), "BTC")


if __name__ == "__main__":
    unittest.main(verbosity=2)
