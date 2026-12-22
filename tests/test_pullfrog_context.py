import hashlib
import pathlib
import tempfile
import unittest

from scripts.pullfrog_context import (
    MAX_PROMPT_CHARS,
    build_prompt,
    extract_section,
    write_github_output,
)
from scripts.project_control import REQUIRED_PROJECT_DOCUMENTS


def fixture_documents():
    return {
        "PROJECT_CONTROL.md": (
            "## 0) تصمیم جدید و مجوز مستمر مالک — تکمیل دستیار و Pullfrog (2026-12-22)\n"
            "Owner-authorized documentation and read-only PR/CI only.\n"
            "No merge, no billing, no secrets, PAPER ONLY.\n"
            "## 1) مأموریت\nHistorical content must not enter the compact prompt.\n"
        ),
        "PROJECT_PLAN.md": (
            "## G12 — تکمیل دستیار خودکار و Pullfrog (تصمیم صریح مالک، 2026-12-22)\n"
            "Use free quota only; stop on quota and cost uncertainty.\n"
            "## G13 — Later\nNot selected.\n"
        ),
        "docs/STATE.md": "# STATE\nMission: auditable PAPER only.\n",
        "docs/PLAN.md": (
            "### A2. مطالعه اجباری\nRead all five documents fully.\n"
            "### A3. دفتر و snapshot\nRecord pre/post action.\n"
            "### A4. معیار پذیرش\nFail closed on missing evidence.\n"
            "## D — دستیار و هزینه\nFree quota only.\n"
            "## E — Pullfrog\nManual-only and read-only.\n"
            "## F — ایمنی\nNo merge or trade.\n"
        ),
        "docs/CURRENT_TASK.md": "# Current task\nDo not dispatch a provider test.\n",
    }


class PullfrogCompactContextTests(unittest.TestCase):
    def test_prompt_contains_five_fingerprints_and_only_selected_sections(self):
        docs = fixture_documents()
        prompt = build_prompt(docs, "a" * 40)
        self.assertIn("Validated checkout commit: " + "a" * 40, prompt)
        self.assertIn("PAPER ONLY", prompt)
        self.assertIn("No merge, no billing, no secrets", prompt)
        # Verify every mandatory document is represented by its own path, size, and SHA-256.
        for path in REQUIRED_PROJECT_DOCUMENTS:
            expected = (
                f"- {path}: chars={len(docs[path])}; "
                f"sha256={hashlib.sha256(docs[path].encode()).hexdigest()}"
            )
            with self.subTest(document=path):
                self.assertIn(expected, prompt)
        self.assertNotIn("Historical content must not enter", prompt)
        self.assertLessEqual(len(prompt), MAX_PROMPT_CHARS)

    def test_missing_document_blocks_without_truncation(self):
        docs = fixture_documents()
        del docs["docs/PLAN.md"]
        with self.assertRaisesRegex(RuntimeError, "Mandatory documents missing"):
            build_prompt(docs, "a" * 40)

    def test_missing_or_duplicate_heading_blocks(self):
        with self.assertRaisesRegex(RuntimeError, "found 0"):
            extract_section("## Other\ntext", "## Required")
        with self.assertRaisesRegex(RuntimeError, "found 2"):
            extract_section("## Required\none\n## Required\ntwo", "## Required")

    def test_prompt_over_budget_blocks_instead_of_truncating(self):
        docs = fixture_documents()
        docs["docs/CURRENT_TASK.md"] += "x" * MAX_PROMPT_CHARS
        with self.assertRaisesRegex(RuntimeError, "exceeds local budget"):
            build_prompt(docs, "a" * 40)

    def test_github_output_is_multiline_and_contains_prompt(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = pathlib.Path(tmp) / "output.txt"
            write_github_output("line one\nline two", path)
            value = path.read_text(encoding="utf-8")
            self.assertIn("prompt<<PULLFROG_COMPACT_PROMPT_EOF", value)
            self.assertIn("line one\nline two", value)


if __name__ == "__main__":
    unittest.main()
