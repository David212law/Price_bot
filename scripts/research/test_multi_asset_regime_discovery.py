import json
import tempfile
import unittest
from pathlib import Path

import multi_asset_regime_discovery as engine


class MultiAssetDiscoveryTests(unittest.TestCase):
    def test_seconds_are_normalized_to_milliseconds(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "BTCTMN_4h.json"
            path.write_text(json.dumps([
                {"t": 1729713600, "o": 100, "h": 102, "l": 99, "c": 101, "v": 2}
            ]))
            rows, quality = engine.read_candles(path)
        self.assertEqual(rows[0]["t"], 1729713600000)
        self.assertEqual(quality["timestamp_units"], ["seconds"])

    def test_normalized_and_recovered_btc_aliases_share_series_key(self):
        self.assertEqual(
            engine.series_key("hyperliquid", "BTC", "4h"),
            engine.series_key("hyperliquid", "BTCUSDT", "4h"),
        )
        self.assertEqual(
            engine.series_key("kucoin", "XBTUSDTM", "4h"),
            engine.series_key("kucoin", "BTCUSDT", "4h"),
        )

    def test_wallex_quote_markets_remain_separate(self):
        self.assertNotEqual(
            engine.series_key("wallex", "BTCUSDT", "4h"),
            engine.series_key("wallex", "BTCTMN", "4h"),
        )

    def test_folder_timeframe_overrides_file_suffix(self):
        path = Path("recovered_data/wallex/TMN/1h/USDTTMN_4h.json")
        self.assertEqual(engine.timeframe_of(path), "1h")


if __name__ == "__main__":
    unittest.main(verbosity=2)
