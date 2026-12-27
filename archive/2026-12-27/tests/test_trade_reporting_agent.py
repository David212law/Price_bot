import csv
import json
import tempfile
import unittest
import subprocess
import sys
from types import SimpleNamespace
from unittest import mock
from pathlib import Path

from scripts import trade_reporting_agent as agent


class ReportingAgentTests(unittest.TestCase):
    def test_direct_script_entrypoint_resolves_project_control_import(self):
        repo_root = Path(__file__).resolve().parents[1]
        completed = subprocess.run(
            [sys.executable, "scripts/trade_reporting_agent.py", "--help"],
            cwd=repo_root,
            capture_output=True,
            text=True,
            timeout=15,
        )
        self.assertEqual(completed.returncode, 0, completed.stderr)
        self.assertIn("usage:", completed.stdout.lower())
        self.assertNotIn("ModuleNotFoundError", completed.stderr)

    def test_missing_project_documents_block_report_before_state_or_bale(self):
        with tempfile.TemporaryDirectory() as tmp:
            state_path = Path(tmp) / "state.json"
            args = SimpleNamespace(state_file=str(state_path), event_type="schedule")
            with mock.patch.object(agent, "read_required_project_documents",
                                   side_effect=RuntimeError("Required project document is missing")), \
                 mock.patch.object(agent, "bale_send") as send:
                with self.assertRaisesRegex(RuntimeError, "missing"):
                    agent.run(args)
            send.assert_not_called()
            self.assertFalse(state_path.exists())

    def make_artifact(self, root, last_candle, trades):
        market = root / "20261209T000000Z" / "aster"
        market.mkdir(parents=True)
        summary = {
            "exchange": "aster", "symbol": "BTC/USDT:USDT",
            "market_type": "perpetual", "last_candle_utc": last_candle,
        }
        (market / "summary.json").write_text(json.dumps(summary), encoding="utf-8")
        fields = [
            "strategy", "regime", "side", "entry_t", "exit_t", "entry_price",
            "exit_price", "gross_ret", "fee_rate_per_side", "slippage_round_trip",
            "funding_cost", "net_ret", "pnl", "equity_before", "equity_after",
            "forced_regime_exit",
        ]
        with (market / "paper_trades.csv").open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=fields)
            writer.writeheader()
            writer.writerows(trades)
        (root / "latest_summary.json").write_text(json.dumps({
            "exchanges_requested": ["aster"],
            "exchanges_completed": [{
                "exchange": "aster", "symbol": "BTC/USDT:USDT",
                "selected_regimes": ["bearish"], "paper_trades": len(trades),
                "paper_return": 0.01,
            }],
            "failures": [],
        }), encoding="utf-8")

    def sample_trade(self):
        return {
            "strategy": "PSAR", "regime": "bearish", "side": "SHORT",
            "entry_t": "1796788800000", "exit_t": "1796803200000",
            "entry_price": "90000", "exit_price": "89000",
            "gross_ret": "0.011", "fee_rate_per_side": "0.0006",
            "slippage_round_trip": "0.0004", "funding_cost": "0.0001",
            "net_ret": "0.0093", "pnl": "9.30", "equity_before": "1000",
            "equity_after": "1009.30", "forced_regime_exit": "False",
        }

    def test_initial_run_sets_baseline_without_historical_trade_spam(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            artifact = root / "artifact"
            artifact.mkdir()
            self.make_artifact(artifact, "2026-12-09T08:00:00+00:00", [self.sample_trade()])
            state_path = root / "state.json"
            state = agent.load_state(state_path)
            sent = []
            _, trades, watermarks = agent.read_artifact(artifact)
            count = agent.send_trade_reports(trades, watermarks, state, state_path, sent.append)
            self.assertEqual(count, 0)
            self.assertEqual(len(sent), 1)
            saved = json.loads(state_path.read_text(encoding="utf-8"))
            self.assertTrue(saved["initialized"])
            self.assertEqual(len(saved["processed_trade_ids"]), 1)

    def test_new_trade_is_reported_once_after_baseline_watermark(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            state_path = root / "state.json"
            state = agent.load_state(state_path)
            state["initialized"] = True
            state["market_watermarks_ms"] = {"aster|BTC/USDT:USDT": 1796790000000}
            trade = self.sample_trade()
            trade.update({"exchange": "aster", "symbol": "BTC/USDT:USDT",
                          "trade_id": "new-1", "exit_ms": 1796803200000})
            sent = []
            count = agent.send_trade_reports(
                [trade], {"aster|BTC/USDT:USDT": 1796803200000},
                state, state_path, sent.append)
            self.assertEqual(count, 1)
            self.assertEqual(len(sent), 1)
            self.assertIn("معامله PAPER", sent[0])
            self.assertEqual(agent.send_trade_reports(
                [trade], {"aster|BTC/USDT:USDT": 1796803200000},
                state, state_path, sent.append), 0)

    def test_daily_digest_includes_counts_and_latest_market_state(self):
        state = {
            "daily_trade_events": [{
                "reported_at": agent.now_utc().isoformat(), "pnl": 12.5,
                "exchange": "aster", "symbol": "BTC/USDT:USDT",
            }],
            "latest_summary": {
                "exchanges_completed": [{
                    "exchange": "aster", "symbol": "BTC/USDT:USDT",
                    "selected_regimes": ["bearish"], "paper_trades": 4,
                    "paper_return": 0.02,
                }],
                "failures": [],
            },
        }
        report = agent.daily_digest(state)
        self.assertIn("معاملات آزمایشی جدید", report)
        self.assertIn("aster", report)
        self.assertIn("+12.50", report)

    def test_timestamp_parser_handles_iso_and_milliseconds(self):
        self.assertEqual(agent.parse_ms("2026-12-09T08:00:00+00:00"), 1796803200000)
        self.assertEqual(agent.parse_ms("1796803200000"), 1796803200000)

    def test_alert_detects_missing_exchange_coverage(self):
        signature, details = agent.alert_details({
            "exchanges_requested": ["aster", "kucoin"],
            "exchanges_completed": [{"exchange": "aster"}],
            "failures": [],
        })
        self.assertTrue(signature)
        self.assertEqual(details, ["بازار بدون نتیجه: kucoin"])

    def test_strategy_change_alert_detects_regime_selection_changes(self):
        previous = {"market_regime_status": [{
            "exchange": "aster", "symbol": "BTC/USDT:USDT",
            "regimes": {"bearish": {"status": "active", "strategy": "PSAR", "params": {"step": 0.02}}},
        }]}
        current = {"market_regime_status": [{
            "exchange": "aster", "symbol": "BTC/USDT:USDT",
            "regimes": {"bearish": {"status": "inactive", "strategy": "PSAR", "params": {"step": 0.02}}},
        }]}
        changes = agent.strategy_change_alert(previous, current)
        self.assertEqual(len(changes), 1)
        self.assertIn("bearish", changes[0])
        self.assertIn("active/PSAR", changes[0])
        self.assertIn("inactive/PSAR", changes[0])

    def test_strategy_change_alert_handles_multiple_ensemble_members(self):
        previous = {"market_regime_status": [{
            "exchange": "aster", "symbol": "BTC/USDT:USDT",
            "regimes": {"bullish": {"status": "active", "strategies": ["EMA_CROSS", "MOM_10"]}},
        }]}
        current = {"market_regime_status": [{
            "exchange": "aster", "symbol": "BTC/USDT:USDT",
            "regimes": {"bullish": {"status": "active", "strategies": ["EMA_CROSS", "MFI"]}},
        }]}
        changes = agent.strategy_change_alert(previous, current)
        self.assertEqual(len(changes), 1)
        self.assertIn("EMA_CROSS,MOM_10", changes[0])
        self.assertIn("EMA_CROSS,MFI", changes[0])

    def test_bale_transport_is_disabled_without_network_or_credentials(self):
        with mock.patch("urllib.request.urlopen") as urlopen:
            with self.assertRaisesRegex(RuntimeError, "Bale transport is disabled"):
                agent.bale_send("test message")
        urlopen.assert_not_called()


if __name__ == "__main__":
    unittest.main()
