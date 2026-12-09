import unittest

from combined_portfolio_validation import (
    asset_identity, merge_carry_segments, simulate_portfolio, _funding_gross, _event_return,
)


class FakeBase:
    FEE = {"aster": 0.001, "hyperliquid": 0.001, "kucoin": 0.001, "wallex": 0.002}
    SPREAD_BPS = 0.0
    SLIPPAGE_BPS = 0.0

    @staticmethod
    def trade_return(event, venue, rates, mult=1.0):
        move = (event["exit_price"] - event["entry_price"]) / event["entry_price"]
        if event["side"] == "SHORT":
            move = -move
        if "cost_override" in event:
            cost = float(event["cost_override"])
        elif event.get("open"):
            cost = FakeBase.FEE[venue]
        else:
            cost = 2 * FakeBase.FEE[venue]
        return move - cost * mult


class CombinedPortfolioTests(unittest.TestCase):
    def test_asset_identity_normalizes_common_venue_symbols(self):
        self.assertEqual(asset_identity("BTCUSDT"), "BTC")
        self.assertEqual(asset_identity("XBTUSDTM"), "BTC")
        self.assertEqual(asset_identity("BTCUSDCM"), "BTC")
        self.assertEqual(asset_identity("ETHUSDTP"), "ETH")
        self.assertEqual(asset_identity("ETH"), "ETH")

    def test_carry_segments_merge_without_double_counting_entry(self):
        first = {
            "entry_t": 100, "exit_t": 200, "entry_price": 100.0,
            "exit_price": 105.0, "side": "LONG", "open": True,
        }
        second = {
            "entry_t": 200, "exit_t": 300, "entry_price": 105.0,
            "exit_price": 110.0, "side": "LONG", "open": False,
            "carry_from_training": True, "cost_override": 0.001,
        }
        merged = merge_carry_segments([first, second])
        self.assertEqual(len(merged), 1)
        self.assertEqual(merged[0]["entry_t"], 100)
        self.assertEqual(merged[0]["exit_t"], 300)
        self.assertEqual(merged[0]["entry_price"], 100.0)
        self.assertFalse(merged[0]["open"])
        self.assertNotIn("cost_override", merged[0])

    def test_shared_cash_and_one_position_per_underlying_asset(self):
        rows = [
            {"t": 100, "c": 100.0}, {"t": 200, "c": 110.0},
        ]
        events = [{
            "entry_t": 100, "exit_t": 200, "entry_price": 100.0,
            "exit_price": 110.0, "side": "LONG", "open": False,
        }]
        candidates = [
            {"series_key": "aster:BTC:4h", "venue": "aster", "symbol": "BTCUSDT",
             "strategy": "A", "variant": "A#1", "regime": "TREND_UP",
             "selection_score": 0.02, "events": events},
            {"series_key": "hyperliquid:BTC:4h", "venue": "hyperliquid", "symbol": "BTC",
             "strategy": "B", "variant": "B#1", "regime": "TREND_UP",
             "selection_score": 0.01, "events": events},
        ]
        result = simulate_portfolio(
            candidates,
            {"aster:BTC:4h": rows, "hyperliquid:BTC:4h": rows},
            {"aster:BTC:4h": [], "hyperliquid:BTC:4h": []},
            FakeBase(), 1.0, 1000.0,
        )
        self.assertEqual(result["trades"], 1)
        self.assertEqual(result["max_concurrent_positions"], 1)
        self.assertEqual(result["skipped"]["same_asset_position_open"], 1)
        self.assertGreater(result["return"], 0)

    def test_funding_sleeve_recomputes_price_and_settlement_pnl(self):
        event = {
            "entry_t": 100, "exit_t": 200, "entry_price": 100.0,
            "exit_price": 110.0, "side": "LONG", "leverage": 2.0,
            "cost": 0.001,
        }
        rates = [{"t": 150, "rate": 0.001}]
        gross = _funding_gross(event, rates, 200, 110.0)
        self.assertAlmostEqual(gross, 0.198)
        position = {"event": event, "rates": rates, "venue": "aster", "sleeve": "funding"}
        self.assertAlmostEqual(_event_return(position, FakeBase, 3.0), 0.195)

    def test_funding_carry_merge_sums_entry_and_exit_costs(self):
        first = {
            "entry_t": 100, "exit_t": 200, "entry_price": 100.0,
            "exit_price": 105.0, "side": "LONG", "open": True,
            "gross": 0.1, "cost": 0.002, "leverage": 2.0,
        }
        second = {
            "entry_t": 200, "exit_t": 300, "entry_price": 105.0,
            "exit_price": 110.0, "side": "LONG", "open": False,
            "carry_from_training": True, "gross": 0.1, "cost": 0.002,
            "leverage": 2.0,
        }
        merged = merge_carry_segments([first, second])
        self.assertEqual(len(merged), 1)
        self.assertAlmostEqual(merged[0]["cost"], 0.004)
        self.assertEqual(merged[0]["entry_t"], 100)
        self.assertEqual(merged[0]["exit_t"], 300)

    def test_funding_leverage_is_included_in_gross_exposure_cap(self):
        rows = [{"t": 100, "c": 100.0}, {"t": 200, "c": 110.0}]
        event = {
            "entry_t": 100, "exit_t": 200, "entry_price": 100.0,
            "exit_price": 110.0, "side": "LONG", "open": False,
            "leverage": 3.0, "cost": 0.006,
        }
        candidates = [
            {"series_key": "aster:BTC:4h", "venue": "aster", "symbol": "BTCUSDT",
             "strategy": "FUND_A", "variant": "FUND_A#1", "regime": "TREND_UP",
             "sleeve": "funding", "leverage": 3.0, "selection_score": 0.02,
             "events": [event]},
            {"series_key": "aster:ETH:4h", "venue": "aster", "symbol": "ETHUSDT",
             "strategy": "FUND_B", "variant": "FUND_B#1", "regime": "TREND_UP",
             "sleeve": "funding", "leverage": 3.0, "selection_score": 0.01,
             "events": [event]},
        ]
        result = simulate_portfolio(
            candidates,
            {"aster:BTC:4h": rows, "aster:ETH:4h": rows},
            {"aster:BTC:4h": [], "aster:ETH:4h": []},
            FakeBase(), 1.0, 1000.0,
        )
        self.assertEqual(result["trades"], 2)
        self.assertLessEqual(result["max_gross_exposure"], 0.50)
        self.assertLessEqual(result["max_concurrent_positions"], 5)

    def test_wallex_short_positions_are_never_admitted(self):
        rows = [{"t": 100, "c": 100.0}, {"t": 200, "c": 90.0}]
        candidate = {
            "series_key": "wallex:BTCUSDT:4h", "venue": "wallex",
            "symbol": "BTCUSDT", "strategy": "Short", "variant": "S#1",
            "regime": "TREND_DOWN", "selection_score": 0.1,
            "events": [{
                "entry_t": 100, "exit_t": 200, "entry_price": 100.0,
                "exit_price": 90.0, "side": "SHORT", "open": False,
            }],
        }
        result = simulate_portfolio(
            [candidate], {"wallex:BTCUSDT:4h": rows},
            {"wallex:BTCUSDT:4h": []}, FakeBase(), 1.0, 1000.0,
        )
        self.assertEqual(result["trades"], 0)
        self.assertEqual(result["return"], 0.0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
