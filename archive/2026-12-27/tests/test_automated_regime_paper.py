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
    def test_missing_project_documents_block_before_market_access(self):
        from unittest.mock import patch
        with patch.object(engine, "read_required_project_documents",
                          side_effect=RuntimeError("Required project document is missing")), \
             patch.object(engine, "load_ccxt_markets") as load_markets:
            with self.assertRaisesRegex(RuntimeError, "missing"):
                engine.main()
        load_markets.assert_not_called()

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

    def test_regime_selection_builds_a_diversified_two_strategy_ensemble(self):
        from unittest.mock import patch

        def make_run(name, entries):
            trades = []
            for entry in entries:
                trades.append({
                    "strategy": name, "params": {}, "entry_regime": "bullish",
                    "entry_index": entry, "exit_index": entry + 1,
                    "entry_t": entry, "exit_t": entry + 1,
                    "side": "LONG", "entry_price": 100.0, "exit_price": 102.0,
                    "net_ret": 0.02,
                })
            return {"strategy": name, "params": {}, "trades": trades}

        fake_registry = type("Registry", (), {
            "TREND_STRATEGIES": {"trend_a": object()},
            "MR_STRATEGIES": {"mr_a": object()},
        })()
        evaluated = [
            make_run("trend_a", [0, 4, 8, 10, 14, 18]),
            make_run("mr_a", [2, 6, 9, 12, 16, 20]),
        ]
        with patch.object(engine, "load_strategy_registry", return_value=fake_registry), \
             patch.object(engine, "MIN_TRAIN_TRADES", 2), \
             patch.object(engine, "MIN_TEST_TRADES", 2):
            selections, diagnostics = engine.select_regime_strategies(evaluated, cutoff=10)

        self.assertIn("bullish", selections)
        self.assertEqual(set(selections["bullish"]["strategies"]), {"trend_a", "mr_a"})
        self.assertEqual(set(selections["bullish"]["families"]), {"trend", "mean_reversion"})
        self.assertEqual(diagnostics["bullish"]["status"], "active")
        replay = engine.paper_replay(selections, cutoff=10)
        self.assertGreaterEqual(replay["executed_trades"], 2)
        self.assertEqual(set(replay["selected_strategies"]), {"trend_a", "mr_a"})

    def test_regime_remains_inactive_when_only_one_independent_strategy_passes(self):
        from unittest.mock import patch

        trades = []
        for entry in [0, 4, 8, 10, 14, 18]:
            trades.append({
                "strategy": "trend_a", "params": {}, "entry_regime": "bullish",
                "entry_index": entry, "exit_index": entry + 1,
                "entry_t": entry, "exit_t": entry + 1,
                "side": "LONG", "entry_price": 100.0, "exit_price": 102.0,
                "net_ret": 0.02,
            })
        fake_registry = type("Registry", (), {"TREND_STRATEGIES": {"trend_a": object()}})()
        evaluated = [{"strategy": "trend_a", "params": {}, "trades": trades}]
        with patch.object(engine, "load_strategy_registry", return_value=fake_registry), \
             patch.object(engine, "MIN_TRAIN_TRADES", 2), \
             patch.object(engine, "MIN_TEST_TRADES", 2):
            selections, diagnostics = engine.select_regime_strategies(evaluated, cutoff=10)
        self.assertNotIn("bullish", selections)
        self.assertEqual(diagnostics["bullish"]["reason"],
                         "not_enough_independent_holdout_validated_members")
        self.assertGreater(diagnostics["bullish"]["parameter_runs_with_regime_trades"], 0)
        self.assertGreater(
            diagnostics["bullish"]["rejection_counts"].get("insufficient_training_trades", 0)
            + diagnostics["bullish"]["rejection_counts"].get("insufficient_holdout_trades", 0)
            + diagnostics["bullish"]["rejection_counts"].get("training_net_return_not_positive", 0)
            + diagnostics["bullish"]["rejection_counts"].get("holdout_net_return_not_positive", 0)
            + diagnostics["bullish"]["rejection_counts"].get("insufficient_independent_families", 0),
            0,
        )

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


    def test_market_universe_keeps_btc_and_ranks_liquid_assets(self):
        markets = {
            "BTC/USDT:USDT": {"active": True, "base": "BTC", "quote": "USDT", "swap": True, "spot": False},
            "ETH/USDT:USDT": {"active": True, "base": "ETH", "quote": "USDT", "swap": True, "spot": False},
            "SOL/USDT:USDT": {"active": True, "base": "SOL", "quote": "USDT", "swap": True, "spot": False},
            "XRP/USDT:USDT": {"active": True, "base": "XRP", "quote": "USDT", "swap": True, "spot": False},
            "USDT/USDC:USDC": {"active": True, "base": "USDT", "quote": "USDC", "swap": True, "spot": False},
        }
        tickers = {
            "BTC/USDT:USDT": {"quoteVolume": 1000},
            "ETH/USDT:USDT": {"quoteVolume": 900},
            "SOL/USDT:USDT": {"quoteVolume": 800},
            "XRP/USDT:USDT": {"quoteVolume": 700},
            "USDT/USDC:USDC": {"quoteVolume": 5000},
        }
        selected = engine.select_market_candidates(markets, tickers, "aster", max_assets=3)
        self.assertEqual([row["symbol"] for row in selected],
                         ["BTC/USDT:USDT", "ETH/USDT:USDT", "SOL/USDT:USDT"])

    def test_btc_market_prefers_quote_matching_recovered_venue_funding(self):
        markets = {
            "BTC/USDT:USDT": {"active": True, "base": "BTC", "quote": "USDT", "swap": True, "spot": False},
            "BTC/USDC:USDC": {"active": True, "base": "BTC", "quote": "USDC", "swap": True, "spot": False},
        }
        tickers = {
            "BTC/USDT:USDT": {"quoteVolume": 1000},
            "BTC/USDC:USDC": {"quoteVolume": 9000},
        }
        aster = engine.select_market_candidates(markets, tickers, "aster", max_assets=1)
        hyperliquid = engine.select_market_candidates(markets, tickers, "hyperliquid", max_assets=1)
        self.assertEqual(aster[0]["symbol"], "BTC/USDT:USDT")
        self.assertEqual(hyperliquid[0]["symbol"], "BTC/USDC:USDC")

    def test_market_universe_respects_spot_only_kucoin_markets(self):
        markets = {
            "BTC/USDT": {"active": True, "base": "BTC", "quote": "USDT", "spot": True, "swap": False},
            "ETH/USDT": {"active": True, "base": "ETH", "quote": "USDT", "spot": True, "swap": False},
            "SOL/USDT:USDT": {"active": True, "base": "SOL", "quote": "USDT", "spot": False, "swap": True},
        }
        tickers = {"BTC/USDT": {"quoteVolume": 1000}, "ETH/USDT": {"quoteVolume": 900},
                   "SOL/USDT:USDT": {"quoteVolume": 5000}}
        selected = engine.select_market_candidates(markets, tickers, "kucoin", max_assets=3)
        self.assertEqual({row["symbol"] for row in selected}, {"BTC/USDT", "ETH/USDT"})

    def test_ccxt_taker_fee_metadata_overrides_library_fee_proxy(self):
        exchange = type("Exchange", (), {"fees": {"trading": {"taker": 0.0007}}})()
        self.assertEqual(engine.resolve_taker_fee(exchange, {"taker": 0.0004}),
                         (0.0004, "ccxt_market_taker"))
        self.assertEqual(engine.resolve_taker_fee(exchange, {"taker": None}),
                         (0.0007, "ccxt_exchange_taker"))
        fallback_exchange = type("Exchange", (), {"fees": {}})()
        self.assertEqual(engine.resolve_taker_fee(fallback_exchange, {}),
                         (0.0006, "proxy_6bps_per_side"))

    def test_asset_reports_use_distinct_directories(self):
        import tempfile
        from unittest.mock import patch

        candle = {"t": 1_700_000_000_000, "o": 100, "h": 101, "l": 99, "c": 100, "v": 1}
        paper = {"trades": [], "executed_trades": 0, "net_return": 0.0}
        with tempfile.TemporaryDirectory() as tmp, patch.object(engine, "ROOT", Path(tmp)):
            first, _ = engine.save_reports("aster", "BTC/USDT:USDT", [candle], "live", False,
                                           [], [], 0, {}, {}, paper)
            second, _ = engine.save_reports("aster", "ETH/USDT:USDT", [candle], "live", False,
                                            [], [], 0, {}, {}, paper)
            self.assertNotEqual(first, second)
            self.assertTrue((first / "summary.json").exists())
            self.assertTrue((second / "summary.json").exists())

    def test_enrich_trade_uses_venue_fee_override(self):
        start = 1_700_000_000_000
        candles = [
            {"t": start, "o": 100, "h": 101, "l": 99, "c": 100, "v": 1},
            {"t": start + 14_400_000, "o": 109, "h": 111, "l": 108, "c": 110, "v": 1},
        ]
        raw = {
            "entry_t": start, "exit_t": start + 14_400_000,
            "side": "LONG", "entry_price": 100, "exit_price": 110,
            "fee_rate_per_side": 0.0006,
        }
        result = engine.enrich_trade(raw, candles, ["bullish", "bullish"], [],
                                     fee_rate_override=0.0004)
        self.assertEqual(result["fee_rate_per_side"], 0.0004)
        self.assertAlmostEqual(result["net_ret"], 0.0988, places=8)

if __name__ == "__main__":
    unittest.main()
