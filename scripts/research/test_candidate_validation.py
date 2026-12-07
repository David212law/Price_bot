import unittest

from candidate_validation import (
    evaluate_candidate_folds,
    select_diverse_regime_candidates,
)


class CandidateValidationTests(unittest.TestCase):
    def test_exact_candidate_is_evaluated_in_every_oos_fold(self):
        calls = []
        data = [{"t": i, "c": 100.0} for i in range(100)]
        labels = {}

        def extract(func, prefix, params):
            calls.append(len(prefix))
            return []

        def regime_events(events, prefix, labels, regime, start, end, ts=None):
            return []

        def protection(events, prefix):
            return events

        def metrics(events, venue, rates, multiplier):
            return {"trades": 0, "return": 0.0, "max_drawdown": 0.0,
                    "profit_factor": 0.0, "expectancy": 0.0}

        result = evaluate_candidate_folds(
            data, labels, object(), {}, "aster", [], ((0.5, 0.65), (0.65, 0.8), (0.8, 0.9)),
            extract, regime_events, protection, metrics,
        )
        self.assertEqual(len(result), 3)
        self.assertEqual(calls, [65, 80, 90])

    def test_open_position_is_carried_into_oos_at_boundary_mark(self):
        data = [{"t": i, "c": 100.0 + i} for i in range(100)]
        labels = {}

        def extract(func, prefix, params):
            return [{"raw": True}]

        def regime_events(events, prefix, labels, regime, start, end, ts=None):
            if regime != "TREND_UP":
                return []
            return [{
                "entry_i": 10, "exit_i": 60, "entry_t": 10, "exit_t": 60,
                "entry_price": 110.0, "exit_price": 160.0, "side": "LONG",
                "regime": "TREND_UP",
            }]

        def protection(events, prefix):
            return events

        def metrics(events, venue, rates, multiplier):
            return {"trades": len(events), "return": 0.1, "max_drawdown": 0.0,
                    "profit_factor": 2.0, "win_rate": 1.0, "expectancy": 0.1}

        result = evaluate_candidate_folds(
            data, labels, object(), {}, "aster", [], ((0.5, 0.65),),
            extract, regime_events, protection, metrics,
        )
        oos = result[0]["regimes"]["TREND_UP"]["oos_events"]
        self.assertEqual(len(oos), 1)
        self.assertTrue(oos[0]["carry_from_training"])
        self.assertEqual(oos[0]["entry_i"], 49)
        self.assertEqual(oos[0]["entry_t"], 49)
        self.assertEqual(oos[0]["entry_price"], 149.0)

    def test_ensemble_keeps_complementary_candidates_not_duplicate_trades(self):
        base_metrics = {
            "trades": 12, "return": 0.10, "max_drawdown": 0.08,
            "profit_factor": 1.6, "expectancy": 0.01,
        }
        stressed = {
            "trades": 12, "return": 0.04, "max_drawdown": 0.10,
            "profit_factor": 1.2, "expectancy": 0.004,
        }
        candidates = [
            {"series_key": "aster:BTC:4h", "strategy": "A", "variant": "A#1",
             "regime": "TREND_UP", "rolling_1x": base_metrics, "rolling_3x": stressed,
             "rolling_events": [{"entry_i": 1, "exit_i": 4}]},
            {"series_key": "aster:BTC:4h", "strategy": "B", "variant": "B#1",
             "regime": "TREND_UP", "rolling_1x": base_metrics, "rolling_3x": stressed,
             "rolling_events": [{"entry_i": 2, "exit_i": 5}]},
            {"series_key": "aster:BTC:4h", "strategy": "C", "variant": "C#1",
             "regime": "TREND_UP", "rolling_1x": base_metrics, "rolling_3x": stressed,
             "rolling_events": [{"entry_i": 20, "exit_i": 23}]},
        ]
        selected = select_diverse_regime_candidates(
            candidates, max_candidates=3, max_trade_overlap=0.50,
        )
        self.assertEqual({x["strategy"] for x in selected}, {"A", "C"})
        self.assertTrue(all("selection_score" in x for x in selected))


if __name__ == "__main__":
    unittest.main(verbosity=2)
