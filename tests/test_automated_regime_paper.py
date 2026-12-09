import importlib.util
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "research" / "automated_regime_paper.py"
spec = importlib.util.spec_from_file_location("automated_regime_paper", SCRIPT)
engine = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = engine
spec.loader.exec_module(engine)


class RegimePaperEngineTests(unittest.TestCase):
    def make_candles(self, count=80):
        return [
            {"t": 1_700_000_000_000 + i * 14_400_000, "o": 100+i, "h": 102+i,
             "l": 99+i, "c": 101+i, "v": 1.0}
            for i in range(count)
        ]

    def test_regime_classifier_returns_only_supported_states(self):
        regimes = engine.classify_regimes(self.make_candles())
        self.assertEqual(len(regimes), 80)
        self.assertTrue(set(regimes).issubset(set(engine.REGIMES)))

    def test_trade_is_forced_closed_at_first_regime_transition(self):
        candles = self.make_candles(5)
        regimes = ["bullish", "bullish", "bearish", "bearish", "ranging"]
        raw = {
            "entry_t": candles[0]["t"], "exit_t": candles[4]["t"],
            "side": "LONG", "entry_price": 100, "exit_price": 110,
            "fee_rate_per_side": 0.0006,
        }
        funding = [{"t": candles[1]["t"], "rate": 0.0001}]
        trade = engine.enrich_trade(raw, candles, regimes, funding)
        self.assertTrue(trade["forced_regime_exit"])
        self.assertEqual(trade["exit_index"], 2)
        self.assertEqual(trade["exit_price"], candles[2]["c"])
        self.assertEqual(trade["funding_cost"], 0.0001)
        self.assertAlmostEqual(
            trade["net_ret"],
            (candles[2]["c"] - 100) / 100 - 0.0012 - 0.0004 - 0.0001,
        )

    def test_metrics_and_paper_replay_are_net_and_non_overlapping(self):
        self.assertGreater(engine.metrics([{"net_ret": 0.1}])["total_return"], 0)
        first = {
            "entry_index": 10, "exit_index": 15, "entry_regime": "bullish",
            "net_ret": 0.05, "entry_t": 10, "exit_t": 15,
            "strategy": "trend_a", "params": {}, "side": "LONG",
            "entry_price": 100, "exit_price": 105,
        }
        overlap = dict(first, entry_index=12, exit_index=18, entry_t=12, exit_t=18)
        second = dict(first, entry_index=20, exit_index=24, entry_t=20, exit_t=24)
        selections = {
            "bullish": {"strategy": "trend_a", "params": {}, "trades": [first, overlap, second]}
        }
        result = engine.paper_replay(selections, cutoff=10)
        self.assertEqual(result["executed_trades"], 2)
        self.assertEqual(result["skipped_overlaps"], 1)
        self.assertGreater(result["ending_equity"], result["starting_equity"])

    def test_registry_loads_and_trade_helper_emits_execution_metadata(self):
        registry = engine.load_strategy_registry()
        self.assertGreaterEqual(len(registry.CANDLE_STRATEGIES), 200)
        from strategies.library.trend import _make_trade
        record = _make_trade(
            {"t": 200}, "LONG", 100, 101, 0.0006, entry_t=100
        )
        for field in ("entry_t", "exit_t", "side", "entry_price",
                      "exit_price", "gross_ret", "fee_rate_per_side", "ret"):
            self.assertIn(field, record)
        self.assertEqual(record["entry_t"], 100)
        self.assertEqual(record["exit_t"], 200)

    def test_strategy_trade_records_include_real_entry_and_exit_times(self):
        engine.load_strategy_registry()
        from strategies.library.trend import strat_ema_cross
        import math
        candles = []
        for i in range(500):
            close = 100 + 0.02 * i + 5 * math.sin(i / 10.0)
            candles.append({
                "t": 1_700_000_000_000 + i * 14_400_000,
                "o": close, "h": close + 1.0, "l": close - 1.0,
                "c": close, "v": 10.0,
            })
        trades = strat_ema_cross(candles, fast=5, slow=20)
        self.assertTrue(trades)
        for trade in trades:
            self.assertIsNotNone(trade.get("entry_t"))
            self.assertIsNotNone(trade.get("exit_t"))
            self.assertIn(trade.get("side"), ("LONG", "SHORT"))
            self.assertGreater(trade.get("entry_price", 0), 0)
            self.assertGreater(trade.get("exit_price", 0), 0)


if __name__ == "__main__":
    unittest.main()
