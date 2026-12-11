import tempfile
import unittest
from unittest.mock import patch
from pathlib import Path

from scripts import control_center

from projects.sasan_mehregan_media.runtime.media_scope import (
    list_project_files,
    read_project_file,
    search_project_files,
)


class MediaScopeTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name) / "projects" / "sasan_mehregan_media"
        self.root.mkdir(parents=True)
        (self.root / "README.md").write_text("media project scope\napproved content only\n", encoding="utf-8")
        (self.root / "notes.txt").write_text("rights review required\n", encoding="utf-8")
        self.outside = Path(self.temp.name) / "PROJECT_CONTROL.md"
        self.outside.write_text("price bot private control data\n", encoding="utf-8")
        (self.root.parent / "Price_bot.py").write_text("must not be scanned\n", encoding="utf-8")
        (self.root / ".env").write_text("fake=not-a-secret\n", encoding="utf-8")
        (self.root / "credentials.json").write_text('{"token":"not-real"}', encoding="utf-8")
        (self.root / "image.png").write_bytes(b"\x89PNG")
        patcher = patch("projects.sasan_mehregan_media.runtime.media_scope.PROJECT_ROOT", self.root)
        patcher.start()
        self.addCleanup(patcher.stop)

    def tearDown(self):
        self.temp.cleanup()

    def test_reads_file_inside_media_project(self):
        with self.assertRaises(TypeError):
            read_project_file("README.md", self.root)
        result = read_project_file("README.md")
        self.assertEqual(result["mode"], "read_only")
        self.assertIn("media project scope", result["content"])

    def test_rejects_parent_traversal(self):
        with self.assertRaisesRegex(ValueError, "traversal"):
            read_project_file("../PROJECT_CONTROL.md")

    def test_rejects_absolute_path(self):
        with self.assertRaises(ValueError):
            read_project_file(str(self.outside))

    def test_rejects_backslash_path(self):
        with self.assertRaises(ValueError):
            read_project_file(r"..\PROJECT_CONTROL.md")

    def test_rejects_hidden_and_sensitive_files(self):
        for name in (".env", "credentials.json"):
            with self.subTest(name=name):
                with self.assertRaises(ValueError):
                    read_project_file(name)

    def test_rejects_non_allowlisted_file_types(self):
        with self.assertRaisesRegex(ValueError, "allowlist"):
            read_project_file("image.png")

    def test_rejects_symlink_escape(self):
        link = self.root / "outside.md"
        try:
            link.symlink_to(self.outside)
        except (OSError, NotImplementedError):
            self.skipTest("Symlinks are unavailable on this runner.")
        with self.assertRaisesRegex(ValueError, "Symbolic links"):
            read_project_file("outside.md")

    def test_list_and_search_stay_inside_media_project(self):
        files = list_project_files()
        self.assertIn("README.md", files)
        self.assertNotIn(".env", files)
        self.assertNotIn("credentials.json", files)
        self.assertNotIn("image.png", files)
        matches = search_project_files("rights review")
        self.assertEqual(len(matches), 1)
        self.assertEqual(matches[0]["path"], "notes.txt")

    def test_search_does_not_read_sibling_project(self):
        matches = search_project_files("private control data")
        self.assertEqual(matches, [])


class MediaControlCenterIsolationTests(unittest.TestCase):
    def test_media_report_directory_rejects_symlink_escape(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            media_root = root / "projects" / "sasan_mehregan_media"
            media_root.mkdir(parents=True)
            outside = root / "outside"
            outside.mkdir()
            try:
                (media_root / "reports").symlink_to(outside, target_is_directory=True)
            except (OSError, NotImplementedError):
                self.skipTest("Symlinks are unavailable on this runner.")
            with patch.object(control_center, "ROOT", root), \
                 patch.object(control_center, "MEDIA_PROJECT_ROOT", media_root), \
                 patch.object(control_center, "MEDIA_REPORTS", media_root / "reports" / "control_center"):
                with self.assertRaisesRegex(RuntimeError, "symbolic links"):
                    control_center._prepare_media_report_directory()

    def test_media_tool_allowlist_contains_only_scoped_read_only_tools(self):
        names = {item["function"]["name"] for item in control_center.MEDIA_TOOL_SPECS}
        self.assertEqual(names, {"media_list_files", "media_read_file", "media_search_files"})
        self.assertFalse(names.intersection({
            "read_repo_file", "search_repository", "dispatch_approved_test",
            "get_workflow_status",
        }))

    def test_media_tool_execution_uses_media_charter_and_action_log(self):
        with patch.object(control_center, "read_control_document", return_value="media charter") as read_doc, \
             patch.object(control_center, "begin_action", return_value="MEDIA-ACT-1") as begin, \
             patch.object(control_center, "finish_action") as finish, \
             patch.object(control_center.media_scope, "list_project_files", return_value=["README.md"]):
            result = control_center.execute_media_tool("media_list_files", "{}")
        self.assertEqual(result["files"], ["README.md"])
        read_doc.assert_called_once_with(path=control_center.MEDIA_CONTROL_PATH)
        self.assertEqual(begin.call_args.kwargs["path"], control_center.MEDIA_CONTROL_PATH)
        self.assertEqual(finish.call_args.kwargs["path"], control_center.MEDIA_CONTROL_PATH)

    def test_media_tool_rejects_non_media_tools(self):
        with patch.object(control_center, "read_control_document", return_value="media charter"):
            with self.assertRaisesRegex(ValueError, "not permitted"):
                control_center.execute_media_tool("search_repository", '{"query":"secret"}')

    def test_analyze_routes_media_to_its_own_prompt_and_report_directory(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root_dir = Path(temp_dir)
            media_project_root = root_dir / "projects" / "sasan_mehregan_media"
            media_project_root.mkdir(parents=True)
            media_control_path = media_project_root / "PROJECT_CONTROL.md"
            media_control_path.write_text("test charter", encoding="utf-8")
            report_dir = media_project_root / "reports" / "control_center"
            captured = {}

            def fake_call(model, api_key, messages, tools):
                captured["system"] = messages[0]["content"]
                captured["tools"] = tools
                return {"role": "assistant", "content": "media-only response", "_provider": "groq"}

            with patch.object(control_center, "ROOT", root_dir), \
                 patch.object(control_center, "MEDIA_PROJECT_ROOT", media_project_root), \
                 patch.object(control_center, "MEDIA_CONTROL_PATH", media_control_path), \
                 patch.object(control_center, "MEDIA_REPORTS", report_dir), \
                 patch.object(control_center, "read_control_document", return_value="MEDIA_CHARTER") as read_doc, \
                 patch.object(control_center, "load_json", side_effect=AssertionError("global config must not be loaded")), \
                 patch.object(control_center, "call_groq", side_effect=fake_call), \
                 patch.object(control_center, "begin_action", return_value="MEDIA-ACT-2"), \
                 patch.object(control_center, "finish_action"), \
                 patch.dict("os.environ", {"GROQ_API_KEY": "test-key"}, clear=True):
                result = control_center.analyze(
                    type("Args", (), {"project": "sasan_media", "task": "برنامه پروژه رسانه را بررسی کن"})()
                )

            self.assertEqual(result, 0)
            self.assertEqual(read_doc.call_args.kwargs["path"], control_center.MEDIA_CONTROL_PATH)
            self.assertIn("MEDIA_CHARTER", captured["system"])
            self.assertNotIn("فرمانده Price_bot", captured["system"])
            self.assertEqual(
                {x["function"]["name"] for x in captured["tools"]},
                {"media_list_files", "media_read_file", "media_search_files"},
            )
            reports = list(report_dir.glob("*.md"))
            self.assertEqual(len(reports), 1)
            self.assertIn("media-only response", reports[0].read_text(encoding="utf-8"))



if __name__ == "__main__":
    unittest.main()
