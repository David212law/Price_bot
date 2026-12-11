import pathlib
import tempfile
import unittest

from scripts.project_control import begin_action, finish_action, read_control_document

VALID = """## 1) مأموریت
## 2) قوانین غیرقابل‌مذاکره
## 6) برنامه بازگشت به ابزارمحوری
## 7) قالب اجباری دفتر اقدامات
"""

class ProjectControlTests(unittest.TestCase):
    def test_missing_or_incomplete_charter_blocks_actions(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = pathlib.Path(tmp) / "PROJECT_CONTROL.md"
            with self.assertRaisesRegex(RuntimeError, "missing"):
                begin_action("test", "read", "reason", "none", "repo", path)
            path.write_text("# incomplete", encoding="utf-8")
            with self.assertRaisesRegex(RuntimeError, "incomplete"):
                read_control_document(path)

    def test_action_is_logged_before_and_after_without_overwriting(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = pathlib.Path(tmp) / "PROJECT_CONTROL.md"
            path.write_text(VALID, encoding="utf-8")
            action_id = begin_action("test-agent", "inspect", "need evidence", "owner request", "README.md", path)
            before = path.read_text(encoding="utf-8")
            self.assertIn(action_id, before)
            self.assertIn("RUNNING", before)
            self.assertIn("ریسک/اثر", before)
            finish_action(action_id, "PASSED_WITH_EVIDENCE", "read completed", "test evidence", path)
            after = path.read_text(encoding="utf-8")
            self.assertIn("پیش از اقدام", after)
            self.assertIn("تکمیل " + action_id, after)
            self.assertIn("PASSED_WITH_EVIDENCE", after)
            self.assertGreater(len(after), len(before))

if __name__ == "__main__":
    unittest.main()
