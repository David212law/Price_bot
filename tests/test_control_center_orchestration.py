import datetime as dt
import unittest
from unittest import mock

from scripts import control_center
from scripts import bale_gateway


class DeterministicSequenceTests(unittest.TestCase):
    def test_explicit_sequence_runs_search_read_then_dispatch_and_checks_run(self):
        calls = []
        now = dt.datetime.now(dt.timezone.utc)
        run = {
            "created_at": now.isoformat(),
            "status": "completed",
            "conclusion": "success",
            "html_url": "https://github.com/David212law/Price_bot/actions/runs/123",
        }
        with mock.patch.object(control_center, "search_repository", side_effect=lambda q: calls.append("search") or [{"path": "scripts/control_center.py"}]), \
             mock.patch.object(control_center, "read_repo_file", side_effect=lambda p, start_line=1: calls.append("read") or {"path": p, "content": "line1\nline2", "truncated": False, "total_lines": 2, "total_characters": 11, "next_start_line": None}), \
             mock.patch.object(control_center, "dispatch_approved_test", side_effect=lambda w: calls.append("dispatch") or {"workflow": w, "dispatch": "accepted"}), \
             mock.patch.object(control_center, "github_request", side_effect=lambda p: calls.append("poll") or {"workflow_runs": [run]}):
            result = control_center.run_explicit_sequence(
                "ابتدا مخزن را جست‌وجو کن، فایل scripts/control_center.py را بخوان و workflow تشخیصی toolchain_check.yml را اجرا کن"
            )
        self.assertIsNotNone(result)
        self.assertEqual(calls, ["search", "read", "dispatch", "poll"])
        answer, results = result
        self.assertIn("اجرای workflow — موفق", answer)
        self.assertEqual([x["status"] for x in results], ["success", "success", "success"])

    def test_non_explicit_request_does_not_dispatch(self):
        self.assertIsNone(control_center.run_explicit_sequence("وضعیت کلی پروژه را بگو"))

    def test_report_chunks_preserve_content_and_respect_limit(self):
        report = ("بخش اول\n" + "الف" * 2800 + "\nبخش دوم\n" + "ب" * 2800)
        chunks = bale_gateway.split_report(report, 3000)
        self.assertGreater(len(chunks), 1)
        self.assertTrue(all(len(chunk) <= 3000 for chunk in chunks))
        self.assertEqual("".join(chunks).replace("\n", ""), report.replace("\n", ""))


    def test_explicit_groq_benchmark_request_dispatches_shadow_workflow(self):
        calls = []
        now = dt.datetime.now(dt.timezone.utc)
        run = {
            "created_at": now.isoformat(),
            "status": "completed",
            "conclusion": "success",
            "html_url": "https://github.com/David212law/Price_bot/actions/runs/456",
        }
        with mock.patch.object(control_center, "dispatch_approved_test",
                               side_effect=lambda workflow: calls.append(workflow) or {"dispatch": "accepted"}), \
             mock.patch.object(control_center, "github_request",
                               side_effect=lambda path: {"workflow_runs": [run]}):
            result = control_center.run_explicit_sequence("بنچمارک مدل‌های Groq را اجرا کن")
        self.assertIsNotNone(result)
        self.assertEqual(calls, ["groq_model_shadow_benchmark.yml"])
        self.assertEqual(result[1][0]["status"], "success")

    def test_shadow_benchmark_is_approved_but_live_workflows_are_not(self):
        self.assertIn("groq_model_shadow_benchmark.yml", control_center.APPROVED_WORKFLOWS)
        self.assertIn("automated_regime_paper.yml", control_center.APPROVED_WORKFLOWS)
        self.assertNotIn("trade_reporting_agent.yml", control_center.APPROVED_WORKFLOWS)
        self.assertNotIn("bale_chat.yml", control_center.APPROVED_WORKFLOWS)



class CentralCommanderTests(unittest.TestCase):
    def test_only_safe_paper_and_diagnostic_workflows_are_dispatchable(self):
        self.assertIn("automated_regime_paper.yml", control_center.APPROVED_WORKFLOWS)
        self.assertIn("control_center_tests.yml", control_center.APPROVED_WORKFLOWS)
        for protected in ("bale_chat.yml", "trade_reporting_agent.yml",
                          "control_center_watchdog.yml", "control_center.yml"):
            self.assertNotIn(protected, control_center.APPROVED_WORKFLOWS)

    def test_status_monitor_returns_latest_run_and_job_outcomes(self):
        run = {
            "id": 123, "event": "workflow_dispatch", "status": "completed",
            "conclusion": "success", "created_at": "2026-12-10T00:00:00Z",
            "run_attempt": 1, "html_url": "https://github.com/example/run/123"
        }
        jobs = {"jobs": [{"name": "unit-tests", "status": "completed",
                          "conclusion": "success"}]}
        with mock.patch.object(control_center, "github_request",
                               side_effect=[{"workflow_runs": [run]}, jobs]) as request:
            result = control_center.get_workflow_status("control_center_tests.yml")
        self.assertEqual(result["status"], "completed")
        self.assertEqual(result["conclusion"], "success")
        self.assertEqual(result["jobs"][0]["name"], "unit-tests")
        self.assertFalse(result["workflow_level_failure_or_no_jobs"])
        self.assertEqual(request.call_count, 2)

    def test_status_monitor_rejects_unlisted_workflow(self):
        with self.assertRaises(ValueError):
            control_center.get_workflow_status("unknown.yml")


if __name__ == "__main__":
    unittest.main()


class GitHubResilienceTests(unittest.TestCase):
    def test_read_repo_file_returns_bounded_line_pages(self):
        import base64
        raw = "one\ntwo\nthree\nfour"
        payload = {"type": "file", "content": base64.b64encode(raw.encode()).decode()}
        with mock.patch.object(control_center, "github_request", return_value=payload):
            first = control_center.read_repo_file("README.md", start_line=1, end_line=2)
            second = control_center.read_repo_file("README.md", start_line=3, end_line=4)
        self.assertEqual(first["content"], "one\ntwo")
        self.assertTrue(first["has_more"])
        self.assertEqual(first["next_start_line"], 3)
        self.assertEqual(second["content"], "three\nfour")
        self.assertFalse(second["has_more"])
        self.assertEqual(second["total_lines"], 4)

    def test_search_uses_repository_tree_when_code_search_is_rate_limited(self):
        error = __import__("urllib.error", fromlist=["HTTPError"]).HTTPError(
            "https://api.github.com/search/code", 429, "rate limited", {}, __import__("io").BytesIO(b"rate limited"))
        tree = {"tree": [
            {"type": "blob", "path": "scripts/control_center.py"},
            {"type": "blob", "path": "README.md"},
        ], "truncated": False}
        with mock.patch("urllib.request.urlopen", side_effect=error), \
             mock.patch.object(control_center, "github_request", return_value=tree) as request:
            result = control_center.search_repository("control_center.py")
        self.assertEqual(result["fallback"], "repository_tree")
        self.assertEqual(result["matches"][0]["path"], "scripts/control_center.py")
        request.assert_called_once_with("git/trees/main?recursive=1")

    def test_github_get_retries_rate_limit_but_post_does_not(self):
        import io
        import urllib.error
        from unittest.mock import MagicMock
        rate_error = urllib.error.HTTPError(
            "https://api.github.com/test", 429, "rate limited",
            {"Retry-After": "1"}, io.BytesIO(b"rate limited"))
        response = MagicMock()
        response.__enter__.return_value = response
        response.read.return_value = b'{"ok": true}'
        response.status = 200
        with mock.patch.dict("os.environ", {"GITHUB_TOKEN": "unit-test-token"}), mock.patch("urllib.request.urlopen", side_effect=[rate_error, response]) as urlopen, \
             mock.patch.object(control_center.time, "sleep"):
            self.assertEqual(control_center.github_request("test"), {"ok": True})
        self.assertEqual(urlopen.call_count, 2)
        with mock.patch.dict("os.environ", {"GITHUB_TOKEN": "unit-test-token"}), mock.patch("urllib.request.urlopen", side_effect=rate_error) as urlopen:
            with self.assertRaises(urllib.error.HTTPError):
                control_center.github_request("test", method="POST", body={})
        self.assertEqual(urlopen.call_count, 1)
