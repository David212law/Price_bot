import unittest

from funding_regime_discovery import convert_events, metrics, leverage_for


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
