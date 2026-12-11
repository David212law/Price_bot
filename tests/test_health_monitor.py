import pathlib
import tempfile
import unittest

from scripts import health_monitor


class RepositoryHealthTests(unittest.TestCase):
    def make_repo(self, root):
        for relative in health_monitor.CRITICAL_FILES:
            path = root / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("# placeholder\n", encoding="utf-8")
        workflow = root / ".github/workflows/automated_regime_paper.yml"
        workflow.write_text(
            "name: Automated Regime Research and Paper Replay\n"
            "permissions:\n  contents: read\n"
            "run: python scripts/research/automated_regime_paper.py\n",
            encoding="utf-8",
        )
        (root / "scripts/research/automated_regime_paper.py").write_text(
            "# PAPER research engine\n", encoding="utf-8"
        )
        for name in health_monitor.EXPECTED_WORKFLOWS:
            path = root / ".github/workflows" / name
            if not path.exists():
                path.write_text("name: test\n", encoding="utf-8")

    def test_healthy_repository_passes(self):
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            self.make_repo(root)
            result = health_monitor.inspect_repository(root)
        self.assertEqual(result["status"], "PASS", result["problems"])
        self.assertEqual(result["problems"], [])

    def test_missing_workflow_fails_closed(self):
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            self.make_repo(root)
            (root / ".github/workflows/bale_chat.yml").unlink()
            result = health_monitor.inspect_repository(root)
        self.assertEqual(result["status"], "FAIL")
        self.assertTrue(any("unexpected_active_workflows" in x for x in result["problems"]))

    def test_python_syntax_error_is_detected(self):
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            self.make_repo(root)
            (root / "scripts/control_center.py").write_text("def broken(:\n", encoding="utf-8")
            result = health_monitor.inspect_repository(root)
        self.assertEqual(result["status"], "FAIL")
        self.assertTrue(any("python_syntax_error:scripts/control_center.py" in x
                            for x in result["problems"]))

    def test_monitor_does_not_notify_when_state_is_unchanged(self):
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            self.make_repo(root)
            first = health_monitor.run(root, notify=False)
            second = health_monitor.run(root, notify=False)
        self.assertTrue(first["status_changed"])
        self.assertFalse(second["status_changed"])


if __name__ == "__main__":
    unittest.main()
