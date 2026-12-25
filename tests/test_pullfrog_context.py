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
from scripts.project_control import REQUIRED_PROJECT_DOCUMENTS, read_required_project_documents


def fixture_documents():
    return {
        "PROJECT_CONTROL.md": (
            "## 0) decision\nOwner-authorized documentation only.\n"
            "No merge, no billing, no secrets, PAPER ONLY.\n"
            "## 1) mission\nHistorical content must not enter the compact prompt.\n"
        ),
        "PROJECT_PLAN.md": (
            "## G12 — Pullfrog\nUse free quota only; stop on quota and cost uncertainty.\n"
            "## G13 — Later\nNot selected.\n"
        ),
        "docs/STATE.md": (
            "# STATE\n\n## مأموریت\nAuditable PAPER only; no real trading.\n"
            "## اولویت جاری\nHistorical detail not needed.\n"
        ),
        "docs/PLAN.md": (
            "## E — Pullfrog\nManual-only, read-only, free quota only.\n"
            "## F — Safety\nNo merge or trade.\n"
        ),
        "docs/CURRENT_TASK.md": (
            "# Current task\n\n## کار جاری\nVerify Pullfrog read-only safely.\n"
            "## اقدام بعدی\nCheck quota and prior run costs before any dispatch.\n"
            "## معیار تکمیل\nEvidence required.\n"
        ),
    }


class PullfrogCompactContextTests(unittest.TestCase):
    def test_current_repository_documents_fit_compact_budget(self):
        # Exercise the real five-document gate and current checkout, not only fixtures.
        root = pathlib.Path(__file__).resolve().parents[1]
        documents = read_required_project_documents(root=root)
        prompt = build_prompt(documents, "a" * 40)
        self.assertLessEqual(len(prompt), MAX_PROMPT_CHARS)
        self.assertEqual(set(documents), set(REQUIRED_PROJECT_DOCUMENTS))
    def test_prompt_contains_five_fingerprints_and_compact_live_context(self):
        docs = fixture_documents()
        prompt = build_prompt(docs, "a" * 40)
        self.assertIn("Validated checkout: " + "a" * 40, prompt)
        self.assertIn("Auditable PAPER only", prompt)
        self.assertIn("Verify Pullfrog read-only safely", prompt)
        self.assertIn("Check quota and prior run costs", prompt)
        self.assertIn("Manual-only, read-only", prompt)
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
        docs["docs/PLAN.md"] = docs["docs/PLAN.md"].replace("Manual-only, read-only, free quota only.", "Manual-only, read-only, free quota only." + "x" * MAX_PROMPT_CHARS)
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
