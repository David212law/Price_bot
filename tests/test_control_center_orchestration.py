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
             mock.patch.object(control_center, "read_repo_file", side_effect=lambda p: calls.append("read") or {"path": p, "content": "line1\nline2", "truncated": False}), \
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


if __name__ == "__main__":
    unittest.main()
