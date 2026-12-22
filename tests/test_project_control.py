import pathlib
import tempfile
import unittest
from unittest import mock

from scripts.project_control import (
    begin_action, finish_action, read_control_document,
    project_document_fingerprints, project_document_source,
)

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

    def test_default_action_ledger_records_all_five_document_fingerprints(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            charter = root / "PROJECT_CONTROL.md"
            ledger = root / "reports" / "control_center" / "action_ledger.md"
            charter.write_text(VALID, encoding="utf-8")
            docs = {
                "docs/STATE.md": "state source",
                "docs/PLAN.md": "plan source",
                "docs/CURRENT_TASK.md": "current task source",
                "PROJECT_CONTROL.md": VALID,
                "PROJECT_PLAN.md": "project plan source",
            }
            with mock.patch("scripts.project_control.ROOT", root), \
                 mock.patch("scripts.project_control.CONTROL_PATH", charter), \
                 mock.patch("scripts.project_control.ACTION_LEDGER_PATH", ledger), \
                 mock.patch("scripts.project_control.read_required_project_documents", return_value=docs), \
                 mock.patch("scripts.project_control.project_document_source",
                            return_value={"ref": "refs/heads/main", "commit": "abc123"}), \
                 mock.patch.dict("os.environ", {"GITHUB_REF": "refs/heads/main", "GITHUB_SHA": "abc123"}, clear=True):
                action_id = begin_action("test-agent", "inspect", "fingerprint evidence", "owner request", "tests")
            logged = ledger.read_text(encoding="utf-8")
            self.assertIn(action_id, logged)
            self.assertIn("ref=refs/heads/main; commit=abc123", logged)
            self.assertEqual(logged.count("sha256="), 5)
            for item in project_document_fingerprints(docs):
                self.assertIn(item["path"], logged)
                self.assertIn(item["sha256"], logged)

    def test_default_actions_use_separate_persistent_ledger(self):
        with tempfile.TemporaryDirectory() as tmp:
            charter = pathlib.Path(tmp) / "PROJECT_CONTROL.md"
            ledger = pathlib.Path(tmp) / "reports" / "control_center" / "action_ledger.md"
            charter.write_text(VALID, encoding="utf-8")
            with mock.patch("scripts.project_control.CONTROL_PATH", charter), \
                 mock.patch("scripts.project_control.ACTION_LEDGER_PATH", ledger):
                action_id = begin_action("test-agent", "inspect", "separate ledger", "owner approval", "tests")
                finish_action(action_id, "PASSED_WITH_EVIDENCE", "verified", "unit test")
            self.assertEqual(charter.read_text(encoding="utf-8"), VALID)
            logged = ledger.read_text(encoding="utf-8")
            self.assertIn(action_id, logged)
            self.assertIn("RUNNING", logged)
            self.assertIn("تکمیل " + action_id, logged)
            self.assertIn("PASSED_WITH_EVIDENCE", logged)


class RequiredProjectDocumentsTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = pathlib.Path(self.temp.name)
        self.docs = {
            "docs/STATE.md": """# STATE
> آخرین به‌روزرسانی: 2026-12-16
> اعتبار: اگر تاریخ جاری پس از 2026-12-18 است، وضعیت منقضی است.
مرجع نهایی: PROJECT_CONTROL.md و PROJECT_PLAN.md
هیچ معامله واقعی مجاز نیست؛ فقط PAPER.
فقط سبد رژیم جاری فعال باشد.
## فایل‌های اجباری برای مطالعه
""",
            "docs/PLAN.md": """### A2. مطالعه اجباری
اگر سند مفقود شد fail-closed.
PAPER ONLY
T1 تا T8
""",
            "docs/CURRENT_TASK.md": """## کار جاری
شرح کار جاری
## اقدام بعدی
آزمون
""",
            "PROJECT_CONTROL.md": """## 1) مأموریت
## 2) قوانین غیرقابل‌مذاکره
## 7) قالب اجباری دفتر اقدامات
PAPER ONLY
سبد چنداستراتژی در هر رژیم
""",
            "PROJECT_PLAN.md": """## 1) مأموریت پروژه
## 2) اصول طراحی و تصمیم‌های قطعی
PAPER ONLY
سبد چنداستراتژی در هر رژیم
""",
        }
        for relative, content in self.docs.items():
            path = self.root / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")

    def tearDown(self):
        self.temp.cleanup()

    def test_empty_current_task_section_blocks(self):
        from datetime import date
        from scripts.project_control import read_required_project_documents
        path = self.root / "docs/CURRENT_TASK.md"
        path.write_text(self.docs["docs/CURRENT_TASK.md"].replace("شرح کار جاری", "   "), encoding="utf-8")
        with self.assertRaisesRegex(RuntimeError, "section is empty or placeholder-only.*کار جاری"):
            read_required_project_documents(self.root, today=date(2026, 12, 16))

    def test_placeholder_current_task_and_empty_next_action_block(self):
        from datetime import date
        from scripts.project_control import read_required_project_documents
        path = self.root / "docs/CURRENT_TASK.md"
        path.write_text(self.docs["docs/CURRENT_TASK.md"].replace("شرح کار جاری", "- TODO"), encoding="utf-8")
        with self.assertRaisesRegex(RuntimeError, "section is empty or placeholder-only.*کار جاری"):
            read_required_project_documents(self.root, today=date(2026, 12, 16))
        path.write_text("## کار جاری\nشرح کار جاری\n## اقدام بعدی\n  \n", encoding="utf-8")
        with self.assertRaisesRegex(RuntimeError, "section is empty or placeholder-only.*اقدام بعدی"):
            read_required_project_documents(self.root, today=date(2026, 12, 16))

    def test_duplicate_current_task_section_blocks(self):
        from datetime import date
        from scripts.project_control import read_required_project_documents
        path = self.root / "docs/CURRENT_TASK.md"
        path.write_text(self.docs["docs/CURRENT_TASK.md"] + "\n## کار جاری\nکار دوم\n", encoding="utf-8")
        with self.assertRaisesRegex(RuntimeError, "must appear exactly once.*کار جاری"):
            read_required_project_documents(self.root, today=date(2026, 12, 16))

    def test_reads_all_five_complete_documents(self):
        from datetime import date
        from scripts.control_center import (
            REQUIRED_PROJECT_DOCUMENTS, format_project_documents,
            read_required_project_documents,
        )
        documents = read_required_project_documents(self.root, today=date(2026, 12, 16))
        self.assertEqual(tuple(documents), REQUIRED_PROJECT_DOCUMENTS)
        rendered = format_project_documents(documents)
        for relative in REQUIRED_PROJECT_DOCUMENTS:
            self.assertIn("===== REQUIRED PROJECT DOCUMENT: " + relative + " =====", rendered)
            self.assertIn(self.docs[relative].strip(), rendered)
        self.assertEqual(sum(len(x) for x in documents.values()),
                         sum(len(x) for x in self.docs.values()))

    def test_each_missing_document_blocks(self):
        from datetime import date
        from scripts.control_center import REQUIRED_PROJECT_DOCUMENTS, read_required_project_documents
        for relative in REQUIRED_PROJECT_DOCUMENTS:
            with self.subTest(relative=relative):
                path = self.root / relative
                saved = path.read_bytes()
                path.unlink()
                with self.assertRaisesRegex(RuntimeError, "missing"):
                    read_required_project_documents(self.root, today=date(2026, 12, 16))
                path.write_bytes(saved)

    def test_empty_and_invalid_utf8_documents_block(self):
        from datetime import date
        from scripts.control_center import read_required_project_documents
        state_path = self.root / "docs/STATE.md"
        state_path.write_text("   ", encoding="utf-8")
        with self.assertRaisesRegex(RuntimeError, "empty"):
            read_required_project_documents(self.root, today=date(2026, 12, 16))
        state_path.write_bytes(b"\xff\xfe")
        with self.assertRaisesRegex(RuntimeError, "unreadable"):
            read_required_project_documents(self.root, today=date(2026, 12, 16))

    def test_stale_future_and_invalid_state_dates_block(self):
        from datetime import date
        from scripts.control_center import read_required_project_documents
        state_path = self.root / "docs/STATE.md"
        original = self.docs["docs/STATE.md"]
        state_path.write_text(original.replace("2026-12-18", "2026-12-15"), encoding="utf-8")
        with self.assertRaisesRegex(RuntimeError, "expired"):
            read_required_project_documents(self.root, today=date(2026, 12, 16))
        state_path.write_text(original.replace("2026-12-16", "2026-12-17"), encoding="utf-8")
        with self.assertRaisesRegex(RuntimeError, "future"):
            read_required_project_documents(self.root, today=date(2026, 12, 16))
        state_path.write_text(original.replace("2026-12-18", "2026-99-99"), encoding="utf-8")
        with self.assertRaisesRegex(RuntimeError, "invalid date"):
            read_required_project_documents(self.root, today=date(2026, 12, 16))

    def test_state_over_50_lines_blocks(self):
        from datetime import date
        from scripts.control_center import read_required_project_documents
        state_path = self.root / "docs/STATE.md"
        state_path.write_text(self.docs["docs/STATE.md"] + ("\nextra" * 50), encoding="utf-8")
        with self.assertRaisesRegex(RuntimeError, "50-line"):
            read_required_project_documents(self.root, today=date(2026, 12, 16))

    def test_conflicting_authoritative_portfolio_rule_blocks(self):
        from datetime import date
        from scripts.control_center import read_required_project_documents
        path = self.root / "PROJECT_PLAN.md"
        path.write_text(self.docs["PROJECT_PLAN.md"].replace("سبد چنداستراتژی", "سبد تک‌استراتژی"), encoding="utf-8")
        with self.assertRaisesRegex(RuntimeError, "incomplete or contradictory|multi-strategy"):
            read_required_project_documents(self.root, today=date(2026, 12, 16))

    def test_repository_reference_documents_fit_source_read_budget(self):
        from datetime import date
        from scripts.project_control import (
            MAX_PROJECT_CONTEXT_CHARS, REQUIRED_PROJECT_DOCUMENTS,
            read_required_project_documents,
        )
        from scripts.project_control import ROOT
        documents = read_required_project_documents(ROOT, today=date(2026, 12, 22))  # Keep fixture date and required STATE markers aligned with the 2026-12-22 state.
        total_chars = sum(len(documents[path]) for path in REQUIRED_PROJECT_DOCUMENTS)
        self.assertLessEqual(total_chars, MAX_PROJECT_CONTEXT_CHARS)
        self.assertLessEqual(MAX_PROJECT_CONTEXT_CHARS, 300_000)

    def test_oversized_context_error_reports_actual_and_configured_limits(self):
        from datetime import date
        from scripts.project_control import read_required_project_documents
        with self.assertRaisesRegex(RuntimeError, r"total_chars=\d+; limit_chars=20"):
            read_required_project_documents(
                self.root, today=date(2026, 12, 16), max_context_chars=20
            )

    def test_oversized_context_blocks_instead_of_truncating(self):
        from datetime import date
        from scripts import control_center
        with mock.patch.object(control_center, "MAX_PROJECT_CONTEXT_CHARS", 20):
            with self.assertRaisesRegex(RuntimeError, "context budget"):
                control_center.read_required_project_documents(self.root, today=date(2026, 12, 16))


    def test_project_document_source_uses_checked_out_commit_not_event_sha(self):
        commit = "a" * 40
        with mock.patch.dict("os.environ", {"GITHUB_SHA": "b" * 40, "GITHUB_REF_NAME": "main"}), \
             mock.patch("scripts.project_control.subprocess.run", side_effect=[
                 mock.Mock(stdout=commit + "\n"),
                 mock.Mock(returncode=1, stdout=""),
             ]):
            source = project_document_source(pathlib.Path("."))
        self.assertEqual(source, {"ref": "main", "commit": commit})


if __name__ == "__main__":
    unittest.main()
