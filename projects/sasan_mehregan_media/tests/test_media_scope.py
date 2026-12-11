import tempfile
import unittest
from unittest.mock import patch
from pathlib import Path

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
            read_project_file(r"..\PROJECT_CONTROL.md", self.root)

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


if __name__ == "__main__":
    unittest.main()
