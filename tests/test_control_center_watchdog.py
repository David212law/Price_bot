import unittest
from unittest import mock

from scripts import control_center_watchdog as watchdog


class WatchdogTests(unittest.TestCase):
    def test_watchdog_only_targets_current_core_workflows(self):
        self.assertEqual(watchdog.DIAGNOSTIC_WORKFLOWS, ("control_center_tests.yml",))
        self.assertEqual(
            watchdog.OBSERVED_WORKFLOWS,
            (
                "control_center_tests.yml",
                "automated_regime_paper.yml",
                "bale_chat.yml",
                "trade_reporting_agent.yml",
            ),
        )
        for archived in (
            "toolchain_check.yml",
            "engine_compatibility.yml",
            "data_connectivity_check.yml",
        ):
            self.assertNotIn(archived, watchdog.OBSERVED_WORKFLOWS)

    def test_failed_core_test_is_retried_only_once(self):
        run = {"workflow_runs": [{
            "id": 123, "run_attempt": 1, "status": "completed",
            "conclusion": "failure", "html_url": "https://example.test/run/123"
        }]}
        with mock.patch.object(watchdog, "github_request", side_effect=[run, {}]) as request:
            result = watchdog.inspect_workflow("control_center_tests.yml")
        self.assertEqual(result["retry"], "requested_once")
        self.assertEqual(request.call_count, 2)
        self.assertIn("rerun-failed-jobs", request.call_args.args[0])

    def test_diagnostic_retry_limit_is_enforced(self):
        run = {"workflow_runs": [{
            "id": 123, "run_attempt": 2, "status": "completed",
            "conclusion": "failure"
        }]}
        with mock.patch.object(watchdog, "github_request", return_value=run) as request:
            result = watchdog.inspect_workflow("control_center_tests.yml")
        self.assertEqual(result["retry"], "retry_limit_reached")
        request.assert_called_once()

    def test_paper_workflow_is_never_retried_automatically(self):
        run = {"workflow_runs": [{
            "id": 456, "run_attempt": 1, "status": "completed",
            "conclusion": "failure"
        }]}
        with mock.patch.object(watchdog, "github_request", return_value=run) as request:
            result = watchdog.inspect_workflow("automated_regime_paper.yml")
        self.assertEqual(result["retry"], "manual_review_only")
        request.assert_called_once()

    def test_bale_ingress_and_reporter_are_never_retried(self):
        run = {"workflow_runs": [{
            "id": 789, "run_attempt": 1, "status": "completed",
            "conclusion": "failure"
        }]}
        for workflow in ("bale_chat.yml", "trade_reporting_agent.yml"):
            with self.subTest(workflow=workflow):
                with mock.patch.object(watchdog, "github_request", return_value=run) as request:
                    result = watchdog.inspect_workflow(workflow)
                self.assertEqual(result["retry"], "manual_review_only")
                request.assert_called_once()

    def test_report_states_safety_boundary(self):
        report = watchdog.format_report([{
            "workflow": "automated_regime_paper.yml", "status": "completed",
            "conclusion": "failure", "retry": "manual_review_only"
        }])
        self.assertIn("فقط پایش می‌شوند", report)
        self.assertIn("هیچ سفارش واقعی", report)
        self.assertIn("\n", report)


if __name__ == "__main__":
    unittest.main()
