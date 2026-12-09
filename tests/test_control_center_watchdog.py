import io
import json
import os
import unittest
from unittest import mock
from urllib.error import HTTPError

from scripts import control_center_watchdog as watchdog


class WatchdogTests(unittest.TestCase):
    def test_failed_diagnostic_is_retried_only_once(self):
        run = {"workflow_runs": [{
            "id": 123, "run_attempt": 1, "status": "completed",
            "conclusion": "failure", "html_url": "https://example.test/run/123"
        }]}
        with mock.patch.object(watchdog, "github_request", side_effect=[run, {}]) as request:
            result = watchdog.inspect_workflow("toolchain_check.yml")
        self.assertEqual(result["retry"], "requested_once")
        self.assertEqual(request.call_count, 2)
        self.assertIn("rerun-failed-jobs", request.call_args.args[0])

    def test_diagnostic_retry_limit_is_enforced(self):
        run = {"workflow_runs": [{
            "id": 123, "run_attempt": 2, "status": "completed",
            "conclusion": "failure"
        }]}
        with mock.patch.object(watchdog, "github_request", return_value=run) as request:
            result = watchdog.inspect_workflow("toolchain_check.yml")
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

    def test_report_states_safety_boundary(self):
        report = watchdog.format_report([{
            "workflow": "automated_regime_paper.yml", "status": "completed",
            "conclusion": "failure", "retry": "manual_review_only"
        }])
        self.assertIn("فقط پایش می‌شود", report)
        self.assertIn("هیچ سفارش واقعی", report)
        self.assertIn("\\n", report)


if __name__ == "__main__":
    unittest.main()
