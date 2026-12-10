import unittest
from unittest import mock

from scripts import control_center
from scripts import bale_gateway


class DeterministicSequenceTests(unittest.TestCase):
    def test_explicit_paper_request_dispatches_without_groq(self):
        calls = []
        with mock.patch.object(control_center, "dispatch_approved_test",
                               side_effect=lambda workflow: calls.append(("dispatch", workflow)) or {"dispatch": "accepted"}), \
             mock.patch.object(control_center, "get_workflow_status",
                               side_effect=lambda workflow: calls.append(("status", workflow)) or {"workflow": workflow, "status": "no_runs"}):
            result = control_center.run_explicit_sequence(
                "چرخه کامل پژوهش و شبیه‌سازی PAPER را روی main اجرا کن"
            )
        self.assertIsNotNone(result)
        answer, results = result
        self.assertIn("PAPER", answer)
        self.assertEqual(calls[0], ("dispatch", "automated_regime_paper.yml"))
        self.assertEqual(calls[1:], [
            ("status", "automated_regime_paper.yml"),
            ("status", "trade_reporting_agent.yml"),
            ("status", "control_center_watchdog.yml"),
        ])
        self.assertEqual(results[0]["status"], "accepted")

    def test_non_explicit_request_does_not_dispatch(self):
        self.assertIsNone(control_center.run_explicit_sequence("وضعیت کلی پروژه را بگو"))

    def test_only_core_workflows_are_dispatchable(self):
        self.assertEqual(control_center.APPROVED_WORKFLOWS,
                         {"control_center_tests.yml", "automated_regime_paper.yml"})
        for protected in ("bale_chat.yml", "trade_reporting_agent.yml",
                          "control_center_watchdog.yml", "control_center.yml",
                          "toolchain_check.yml", "groq_model_shadow_benchmark.yml"):
            self.assertNotIn(protected, control_center.APPROVED_WORKFLOWS)

    def test_status_monitor_rejects_unlisted_workflow(self):
        with self.assertRaises(ValueError):
            control_center.get_workflow_status("unknown.yml")

    def test_report_chunks_preserve_content_and_respect_limit(self):
        report = ("بخش اول\n" + "الف" * 2800 + "\nبخش دوم\n" + "ب" * 2800)
        chunks = bale_gateway.split_report(report, 3000)
        self.assertGreater(len(chunks), 1)
        self.assertTrue(all(len(chunk) <= 3000 for chunk in chunks))
        self.assertEqual("".join(chunks).replace("\n", ""), report.replace("\n", ""))


if __name__ == "__main__":
    unittest.main()
