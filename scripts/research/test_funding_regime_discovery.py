import unittest

from funding_regime_discovery import convert_events, metrics, leverage_for, rebase_segment


class FundingDiscoveryTests(unittest.TestCase):
    def test_funding_and_price_pnl_are_combined(self):
        candles = [
            {"t": 0, "o": 100, "h": 101, "l": 99, "c": 100, "v": 1},
            {"t": 14400000, "o": 101, "h": 102, "l": 100, "c": 101, "v": 1},
            {"t": 28800000, "o": 102, "h": 103, "l": 101, "c": 102, "v": 1},
            {"t": 43200000, "o": 103, "h": 104, "l": 102, "c": 103, "v": 1},
        ]
        labels = {x["t"]: "TREND_UP" for x in candles}
        rates = [{"t": 14400000, "rate": 0.001}, {"t": 28800000, "rate": 0.001}]
        raw = [{"entry_t": 1, "exit_t": 28800000, "side": "SHORT"}]
        events = convert_events(raw, rates, candles, labels, "aster", 3.0, 0, 4)
        self.assertEqual(len(events), 1)
        self.assertAlmostEqual(events[0]["gross"], -0.054)
        self.assertAlmostEqual(events[0]["cost"], 0.0051)

    def test_open_funding_position_pays_entry_cost_only(self):
        candles = [
            {"t": 0, "o": 100, "h": 101, "l": 99, "c": 100, "v": 1},
            {"t": 14400000, "o": 101, "h": 102, "l": 100, "c": 101, "v": 1},
        ]
        labels = {0: "TREND_UP", 14400000: "TREND_UP"}
        raw = [{"entry_t": 1, "exit_t": 14400000, "side": "SHORT", "open": True}]
        events = convert_events(raw, [], candles, labels, "aster", 3.0, 0, 2)
        self.assertEqual(len(events), 1)
        self.assertTrue(events[0]["open"])
        self.assertAlmostEqual(events[0]["cost"], 0.00255)

    def test_carry_segment_rebases_price_and_funding(self):
        candles = [
            {"t": 0, "o": 100, "h": 101, "l": 99, "c": 100, "v": 1},
            {"t": 14400000, "o": 101, "h": 102, "l": 100, "c": 101, "v": 1},
            {"t": 28800000, "o": 102, "h": 103, "l": 101, "c": 102, "v": 1},
        ]
        rates = [{"t": 28800000, "rate": 0.001}]
        event = {"entry_i": 0, "exit_i": 2, "side": "SHORT", "gross": 0.0, "cost": 0.0}
        segment = rebase_segment(event, rates, candles, 1, 2, 3.0, "aster", "exit")
        self.assertAlmostEqual(segment["entry_price"], 101.0)
        self.assertAlmostEqual(segment["gross"], -0.0267029702970297)
        self.assertAlmostEqual(segment["cost"], 0.00255)

    def test_cost_stress_reduces_net_return(self):
        event = {"gross": 0.10, "cost": 0.01}
        self.assertGreater(metrics([event], 1.0)["return"],
                           metrics([event], 3.0)["return"])

    def test_leverage_uses_strategy_default(self):
        def sample(records, leverage=3):
            return None
        self.assertEqual(leverage_for(sample, {}), 3.0)
        self.assertEqual(leverage_for(sample, {"leverage": 2}), 2.0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
