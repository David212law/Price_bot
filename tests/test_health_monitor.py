import pathlib
import subprocess
import sys
import tempfile
import unittest

from scripts import health_monitor


class RepositoryHealthTests(unittest.TestCase):
    def test_direct_script_entrypoint_resolves_project_control_import(self):
        repo_root = pathlib.Path(__file__).resolve().parents[1]
        completed = subprocess.run(
            [sys.executable, "scripts/health_monitor.py", "--help"],
            cwd=repo_root,
            capture_output=True,
            text=True,
            timeout=15,
        )
        self.assertEqual(completed.returncode, 0, completed.stderr)
        self.assertIn("usage:", completed.stdout.lower())
        self.assertNotIn("ModuleNotFoundError", completed.stderr)

    def make_repo(self, root):
        for relative in health_monitor.CRITICAL_FILES:
            path = root / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("# placeholder\n", encoding="utf-8")
        docs = {
            "docs/STATE.md": """# STATE
> آخرین به‌روزرسانی: 2026-12-16
> اعتبار: 2027-01-16
مرجع نهایی: PROJECT_CONTROL.md و PROJECT_PLAN.md
هیچ معامله واقعی مجاز نیست؛ فقط PAPER.
فقط سبد رژیم جاری فعال باشد.
## فایل‌های اجباری برای مطالعه
""",
            "docs/PLAN.md": """### A2. مطالعه اجباری
fail-closed
PAPER ONLY
T1
""",
            "docs/CURRENT_TASK.md": """## کار جاری
شرح کار جاری
## اقدام بعدی
آزمون بعدی
""",
            "PROJECT_CONTROL.md": """## 1) مأموریت
## 2) قوانین غیرقابل‌مذاکره
## 7) قالب اجباری دفتر اقدامات
PAPER ONLY
سبد چنداستراتژی
""",
            "PROJECT_PLAN.md": """## 1) مأموریت پروژه
## 2) اصول طراحی و تصمیم‌های قطعی
PAPER ONLY
سبد چنداستراتژی
""",
        }
        for relative, content in docs.items():
            path = root / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
        workflow = root / ".github/workflows/_disabled/automated_regime_paper.yml"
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

    def test_groq_diagnostic_workflow_is_archived(self):
        self.assertIn("groq_no_tools_check.yml", health_monitor.ARCHIVED_WORKFLOWS)
        repo_root = pathlib.Path(__file__).resolve().parents[1]
        self.assertFalse((repo_root / ".github/workflows/groq_no_tools_check.yml").exists())
        self.assertTrue((repo_root / health_monitor.ARCHIVED_WORKFLOWS["groq_no_tools_check.yml"]).is_file())

    def test_groq_diagnostic_validates_project_documents_before_provider_requests(self):
        workflow_path = pathlib.Path(__file__).resolve().parents[1] / ".github/workflows/_disabled/groq_no_tools_check.yml"
        workflow = workflow_path.read_text(encoding="utf-8")
        checkout = workflow.index("Checkout repository before provider diagnostics")
        gate = workflow.index("Validate mandatory project documents before provider calls")
        first_provider = workflow.index("Run two direct Groq requests without tool fields")
        api_endpoint = workflow.index("https://api.groq.com/openai/v1/chat/completions")
        self.assertLess(checkout, gate)
        self.assertLess(gate, first_provider)
        self.assertLess(gate, api_endpoint)
        gate_step = workflow[gate:first_provider]
        self.assertIn("read_required_project_documents()", gate_step)
        self.assertIn("PROJECT_DOCUMENTS_READ=5", gate_step)
        self.assertEqual(workflow.count("uses: actions/checkout@v4"), 1)

    def test_groq_diagnostic_push_trigger_is_limited_to_its_own_main_file(self):
        workflow_path = pathlib.Path(__file__).resolve().parents[1] / ".github/workflows/_disabled/groq_no_tools_check.yml"
        workflow = workflow_path.read_text(encoding="utf-8")
        self.assertIn("workflow_dispatch:", workflow)
        self.assertIn("push:", workflow)
        self.assertIn('branches:\n      - main\n    paths:\n      - ".github/workflows/groq_no_tools_check.yml"', workflow)
        self.assertIn("uses: actions/checkout@v4", workflow)
        self.assertIn("sys.path.insert(0, str(Path.cwd()))", workflow)
        self.assertIn("from scripts.control_center import call_groq", workflow)
        self.assertIn("TOOL_CALL_PROBE: PASS", workflow)
        self.assertIn("tool_executed", workflow)

    def test_control_center_ci_triggers_on_authoritative_docs_and_agent_instructions(self):
        workflow_path = pathlib.Path(__file__).resolve().parents[1] / ".github/workflows/control_center_tests.yml"
        workflow = workflow_path.read_text(encoding="utf-8")
        required_paths = (
            "PROJECT_CONTROL.md",
            "PROJECT_PLAN.md",
            "docs/STATE.md",
            "docs/PLAN.md",
            "docs/CURRENT_TASK.md",
            "AGENTS.md",
            ".github/copilot-instructions.md",
        )
        for path in required_paths:
            self.assertIn('- "' + path + '"', workflow, path)

    def test_expected_workflow_inventory_is_exactly_two_top_level_files(self):
        self.assertEqual(health_monitor.EXPECTED_WORKFLOWS, {
            "control_center_tests.yml",
        })
        self.assertEqual(set(health_monitor.ARCHIVED_WORKFLOWS), {
            "ai-review.yml",
            "automated_regime_paper.yml",
            "bale_schedule_watchdog.yml",
            "groq_no_tools_check.yml",
            "bale_chat.yml",
        })

    def test_workflow_inventory_docs_match_health_monitor_allowlist(self):
        repo_root = pathlib.Path(__file__).resolve().parents[1]
        readme = (repo_root / "README.md").read_text(encoding="utf-8")
        catalog = (repo_root / "docs/WORKFLOW_CATALOG.md").read_text(encoding="utf-8")
        for name in sorted(health_monitor.EXPECTED_WORKFLOWS):
            workflow_path = ".github/workflows/" + name
            self.assertIn(workflow_path, readme, "README missing " + workflow_path)
            self.assertIn(workflow_path, catalog, "WORKFLOW_CATALOG missing " + workflow_path)
        for workflow_path in health_monitor.ARCHIVED_WORKFLOWS.values():
            self.assertIn(workflow_path, readme, "README missing archived " + workflow_path)
            self.assertIn(workflow_path, catalog, "WORKFLOW_CATALOG missing archived " + workflow_path)
        self.assertIn("Exactly two top-level workflows", catalog)
        self.assertIn("no schedule", catalog.lower())

    def test_checked_out_active_workflow_files_match_allowlist(self):
        repo_root = pathlib.Path(__file__).resolve().parents[1]
        workflow_dir = repo_root / ".github" / "workflows"
        active = {path.name for path in workflow_dir.glob("*.yml")} | {
            path.name for path in workflow_dir.glob("*.yaml")
        }
        self.assertEqual(active, health_monitor.EXPECTED_WORKFLOWS)

    def test_workflow_docs_mark_watchdog_archived(self):
        repo_root = pathlib.Path(__file__).resolve().parents[1]
        readme = (repo_root / "README.md").read_text(encoding="utf-8")
        catalog = (repo_root / "docs/WORKFLOW_CATALOG.md").read_text(encoding="utf-8")
        archived_path = ".github/workflows/_disabled/bale_schedule_watchdog.yml"
        self.assertIn(archived_path, readme)
        self.assertIn(archived_path, catalog)
        self.assertIn("archived", readme.lower())
        self.assertIn("archived", catalog.lower())

    def test_bale_schedule_watchdog_preflights_and_dispatches_only_existing_poller(self):
        repo_root = pathlib.Path(__file__).resolve().parents[1]
        workflow_path = repo_root / ".github" / "workflows" / "_disabled" / "bale_schedule_watchdog.yml"
        workflow = workflow_path.read_text(encoding="utf-8")
        self.assertFalse((repo_root / ".github" / "workflows" / "bale_schedule_watchdog.yml").exists())
        checkout = workflow.index("Checkout repository")
        gate = workflow.index("Validate mandatory project documents before dispatch")
        dispatch = workflow.index("Dispatch existing Bale poller only when stale")
        self.assertLess(checkout, gate)
        self.assertLess(gate, dispatch)
        self.assertIn("read_required_project_documents()", workflow[gate:dispatch])
        self.assertIn("PROJECT_DOCUMENTS_READ=5", workflow[gate:dispatch])
        self.assertIn("workflow_dispatch:", workflow)
        push_trigger = workflow[workflow.index("  push:"):workflow.index("  schedule:")]
        self.assertIn("- main", push_trigger)
        self.assertIn('".github/workflows/bale_schedule_watchdog.yml"', push_trigger)
        self.assertIn("cron: '4/5 * * * *'", workflow)
        self.assertIn("actions: write", workflow)
        self.assertIn('workflow_id: "bale_chat.yml"', workflow)
        self.assertIn("createWorkflowDispatch", workflow)
        self.assertIn("staleAfterMs = 12 * 60 * 1000", workflow)
        self.assertIn('["queued", "in_progress", "requested", "waiting", "pending"]', workflow)
        self.assertNotIn("BALE_BOT_TOKEN", workflow)
        self.assertNotIn("GROQ_API_KEY", workflow)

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
            (root / ".github/workflows/control_center_tests.yml").unlink()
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

    def test_missing_project_document_blocks_before_health_state_write(self):
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            self.make_repo(root)
            (root / "docs/CURRENT_TASK.md").unlink()
            with self.assertRaisesRegex(RuntimeError, "missing"):
                health_monitor.run(root, notify=False)
            self.assertFalse((root / "reports/control_center/health_state.json").exists())

    def test_empty_current_task_blocks_before_health_state_write(self):
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            self.make_repo(root)
            (root / "docs/CURRENT_TASK.md").write_text(
                "## کار جاری\n## اقدام بعدی\nآزمون بعدی\n", encoding="utf-8"
            )
            with self.assertRaisesRegex(RuntimeError, "section is empty or placeholder-only.*کار جاری"):
                health_monitor.run(root, notify=False)
            self.assertFalse((root / "reports/control_center/health_state.json").exists())

    def test_read_only_preflight_does_not_create_or_modify_health_state(self):
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            self.make_repo(root)
            state_path = root / "reports/control_center/health_state.json"
            result = health_monitor.run(root, notify=True, write_state=False)
            self.assertEqual(result["status"], "PASS")
            self.assertEqual(result["persistence"], "skipped_read_only_preflight")
            self.assertFalse(state_path.exists())

    def test_monitor_does_not_notify_when_state_is_unchanged(self):
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            self.make_repo(root)
            first = health_monitor.run(root, notify=False)
            second = health_monitor.run(root, notify=False)
        self.assertTrue(first["status_changed"])
        self.assertFalse(second["status_changed"])


import pathlib
import subprocess
import sys
import tempfile
import unittest

from scripts import health_monitor


class RepositoryHealthTests(unittest.TestCase):
    def test_direct_script_entrypoint_resolves_project_control_import(self):
        repo_root = pathlib.Path(__file__).resolve().parents[1]
        completed = subprocess.run(
            [sys.executable, "scripts/health_monitor.py", "--help"],
            cwd=repo_root,
            capture_output=True,
            text=True,
            timeout=15,
        )
        self.assertEqual(completed.returncode, 0, completed.stderr)
        self.assertIn("usage:", completed.stdout.lower())
        self.assertNotIn("ModuleNotFoundError", completed.stderr)

    def make_repo(self, root):
        for relative in health_monitor.CRITICAL_FILES:
            path = root / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("# placeholder\n", encoding="utf-8")
        docs = {
            "docs/STATE.md": """# STATE
> آخرین به‌روزرسانی: 2026-12-16
> اعتبار: 2027-01-16
مرجع نهایی: PROJECT_CONTROL.md و PROJECT_PLAN.md
هیچ معامله واقعی مجاز نیست؛ فقط PAPER.
فقط سبد رژیم جاری فعال باشد.
## فایل‌های اجباری برای مطالعه
""",
            "docs/PLAN.md": """### A2. مطالعه اجباری
fail-closed
PAPER ONLY
T1
""",
            "docs/CURRENT_TASK.md": """## کار جاری
شرح کار جاری
## اقدام بعدی
آزمون بعدی
""",
            "PROJECT_CONTROL.md": """## 1) مأموریت
## 2) قوانین غیرقابل‌مذاکره
## 7) قالب اجباری دفتر اقدامات
PAPER ONLY
سبد چنداستراتژی
""",
            "PROJECT_PLAN.md": """## 1) مأموریت پروژه
## 2) اصول طراحی و تصمیم‌های قطعی
PAPER ONLY
سبد چنداستراتژی
""",
        }
        for relative, content in docs.items():
            path = root / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
        workflow = root / ".github/workflows/_disabled/automated_regime_paper.yml"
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

    def test_groq_diagnostic_workflow_is_archived(self):
        self.assertIn("groq_no_tools_check.yml", health_monitor.ARCHIVED_WORKFLOWS)
        repo_root = pathlib.Path(__file__).resolve().parents[1]
        self.assertFalse((repo_root / ".github/workflows/groq_no_tools_check.yml").exists())
        self.assertTrue((repo_root / health_monitor.ARCHIVED_WORKFLOWS["groq_no_tools_check.yml"]).is_file())

    def test_groq_diagnostic_validates_project_documents_before_provider_requests(self):
        workflow_path = pathlib.Path(__file__).resolve().parents[1] / ".github/workflows/_disabled/groq_no_tools_check.yml"
        workflow = workflow_path.read_text(encoding="utf-8")
        checkout = workflow.index("Checkout repository before provider diagnostics")
        gate = workflow.index("Validate mandatory project documents before provider calls")
        first_provider = workflow.index("Run two direct Groq requests without tool fields")
        api_endpoint = workflow.index("https://api.groq.com/openai/v1/chat/completions")
        self.assertLess(checkout, gate)
        self.assertLess(gate, first_provider)
        self.assertLess(gate, api_endpoint)
        gate_step = workflow[gate:first_provider]
        self.assertIn("read_required_project_documents()", gate_step)
        self.assertIn("PROJECT_DOCUMENTS_READ=5", gate_step)
        self.assertEqual(workflow.count("uses: actions/checkout@v4"), 1)

    def test_groq_diagnostic_push_trigger_is_limited_to_its_own_main_file(self):
        workflow_path = pathlib.Path(__file__).resolve().parents[1] / ".github/workflows/_disabled/groq_no_tools_check.yml"
        workflow = workflow_path.read_text(encoding="utf-8")
        self.assertIn("workflow_dispatch:", workflow)
        self.assertIn("push:", workflow)
        self.assertIn('branches:\n      - main\n    paths:\n      - ".github/workflows/groq_no_tools_check.yml"', workflow)
        self.assertIn("uses: actions/checkout@v4", workflow)
        self.assertIn("sys.path.insert(0, str(Path.cwd()))", workflow)
        self.assertIn("from scripts.control_center import call_groq", workflow)
        self.assertIn("TOOL_CALL_PROBE: PASS", workflow)
        self.assertIn("tool_executed", workflow)

    def test_control_center_ci_triggers_on_authoritative_docs_and_agent_instructions(self):
        workflow_path = pathlib.Path(__file__).resolve().parents[1] / ".github/workflows/control_center_tests.yml"
        workflow = workflow_path.read_text(encoding="utf-8")
        required_paths = (
            "PROJECT_CONTROL.md",
            "PROJECT_PLAN.md",
            "docs/STATE.md",
            "docs/PLAN.md",
            "docs/CURRENT_TASK.md",
            "AGENTS.md",
            ".github/copilot-instructions.md",
        )
        for path in required_paths:
            self.assertIn('- "' + path + '"', workflow, path)

    def test_expected_workflow_inventory_is_exactly_two_top_level_files(self):
        self.assertEqual(health_monitor.EXPECTED_WORKFLOWS, {
            "control_center_tests.yml",
        })
        self.assertEqual(set(health_monitor.ARCHIVED_WORKFLOWS), {
            "ai-review.yml",
            "automated_regime_paper.yml",
            "bale_schedule_watchdog.yml",
            "groq_no_tools_check.yml",
            "bale_chat.yml",
        })

    def test_workflow_inventory_docs_match_health_monitor_allowlist(self):
        repo_root = pathlib.Path(__file__).resolve().parents[1]
        readme = (repo_root / "README.md").read_text(encoding="utf-8")
        catalog = (repo_root / "docs/WORKFLOW_CATALOG.md").read_text(encoding="utf-8")
        for name in sorted(health_monitor.EXPECTED_WORKFLOWS):
            workflow_path = ".github/workflows/" + name
            self.assertIn(workflow_path, readme, "README missing " + workflow_path)
            self.assertIn(workflow_path, catalog, "WORKFLOW_CATALOG missing " + workflow_path)
        for workflow_path in health_monitor.ARCHIVED_WORKFLOWS.values():
            self.assertIn(workflow_path, readme, "README missing archived " + workflow_path)
            self.assertIn(workflow_path, catalog, "WORKFLOW_CATALOG missing archived " + workflow_path)
        self.assertIn("Exactly two top-level workflows", catalog)
        self.assertIn("no schedule", catalog.lower())

    def test_checked_out_active_workflow_files_match_allowlist(self):
        repo_root = pathlib.Path(__file__).resolve().parents[1]
        workflow_dir = repo_root / ".github" / "workflows"
        active = {path.name for path in workflow_dir.glob("*.yml")} | {
            path.name for path in workflow_dir.glob("*.yaml")
        }
        self.assertEqual(active, health_monitor.EXPECTED_WORKFLOWS)

    def test_workflow_docs_mark_watchdog_archived(self):
        repo_root = pathlib.Path(__file__).resolve().parents[1]
        readme = (repo_root / "README.md").read_text(encoding="utf-8")
        catalog = (repo_root / "docs/WORKFLOW_CATALOG.md").read_text(encoding="utf-8")
        archived_path = ".github/workflows/_disabled/bale_schedule_watchdog.yml"
        self.assertIn(archived_path, readme)
        self.assertIn(archived_path, catalog)
        self.assertIn("archived", readme.lower())
        self.assertIn("archived", catalog.lower())

    def test_bale_schedule_watchdog_preflights_and_dispatches_only_existing_poller(self):
        repo_root = pathlib.Path(__file__).resolve().parents[1]
        workflow_path = repo_root / ".github" / "workflows" / "_disabled" / "bale_schedule_watchdog.yml"
        workflow = workflow_path.read_text(encoding="utf-8")
        self.assertFalse((repo_root / ".github" / "workflows" / "bale_schedule_watchdog.yml").exists())
        checkout = workflow.index("Checkout repository")
        gate = workflow.index("Validate mandatory project documents before dispatch")
        dispatch = workflow.index("Dispatch existing Bale poller only when stale")
        self.assertLess(checkout, gate)
        self.assertLess(gate, dispatch)
        self.assertIn("read_required_project_documents()", workflow[gate:dispatch])
        self.assertIn("PROJECT_DOCUMENTS_READ=5", workflow[gate:dispatch])
        self.assertIn("workflow_dispatch:", workflow)
        push_trigger = workflow[workflow.index("  push:"):workflow.index("  schedule:")]
        self.assertIn("- main", push_trigger)
        self.assertIn('".github/workflows/bale_schedule_watchdog.yml"', push_trigger)
        self.assertIn("cron: '4/5 * * * *'", workflow)
        self.assertIn("actions: write", workflow)
        self.assertIn('workflow_id: "bale_chat.yml"', workflow)
        self.assertIn("createWorkflowDispatch", workflow)
        self.assertIn("staleAfterMs = 12 * 60 * 1000", workflow)
        self.assertIn('["queued", "in_progress", "requested", "waiting", "pending"]', workflow)
        self.assertNotIn("BALE_BOT_TOKEN", workflow)
        self.assertNotIn("GROQ_API_KEY", workflow)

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
            (root / ".github/workflows/control_center_tests.yml").unlink()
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

    def test_missing_project_document_blocks_before_health_state_write(self):
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            self.make_repo(root)
            (root / "docs/CURRENT_TASK.md").unlink()
            with self.assertRaisesRegex(RuntimeError, "missing"):
                health_monitor.run(root, notify=False)
            self.assertFalse((root / "reports/control_center/health_state.json").exists())

    def test_empty_current_task_blocks_before_health_state_write(self):
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            self.make_repo(root)
            (root / "docs/CURRENT_TASK.md").write_text(
                "## کار جاری\n## اقدام بعدی\nآزمون بعدی\n", encoding="utf-8"
            )
            with self.assertRaisesRegex(RuntimeError, "section is empty or placeholder-only.*کار جاری"):
                health_monitor.run(root, notify=False)
            self.assertFalse((root / "reports/control_center/health_state.json").exists())

    def test_read_only_preflight_does_not_create_or_modify_health_state(self):
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            self.make_repo(root)
            state_path = root / "reports/control_center/health_state.json"
            result = health_monitor.run(root, notify=True, write_state=False)
            self.assertEqual(result["status"], "PASS")
            self.assertEqual(result["persistence"], "skipped_read_only_preflight")
            self.assertFalse(state_path.exists())

    def test_monitor_does_not_notify_when_state_is_unchanged(self):
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            self.make_repo(root)
            first = health_monitor.run(root, notify=False)
            second = health_monitor.run(root, notify=False)
        self.assertTrue(first["status_changed"])
        self.assertFalse(second["status_changed"])


    def test_stateful_health_monitor_is_skipped_for_explicit_read_only_requests(self):
        repo_root = pathlib.Path(__file__).resolve().parents[1]
        workflow = (repo_root / ".github/workflows/bale_chat.yml").read_text(encoding="utf-8")
        stateful = workflow.split("- name: Run central repository health monitor", 1)[1].split(
            "- name: Send PAPER report through the central Bale workflow", 1
        )[0]
        self.assertNotIn("continue-on-error", stateful)
        self.assertIn("if: steps.gateway.outputs.repo_write_allowed != 'false'", stateful)
        self.assertLess(
            workflow.index("Process authorized Bale commands through central control center"),
            workflow.index("Run central repository health monitor"),
        )

    def test_bale_agent_is_archived_and_not_an_active_workflow(self):
        repo_root = pathlib.Path(__file__).resolve().parents[1]
        self.assertFalse((repo_root / ".github/workflows/bale_chat.yml").exists())
        self.assertTrue((repo_root / "archive/disabled_agents/bale/bale_chat.yml").is_file())
        self.assertTrue((repo_root / "archive/disabled_agents/bale/bale_gateway.py").is_file())
        self.assertFalse((repo_root / "tests/test_bale_gateway.py").exists())

if __name__ == "__main__":
    unittest.main()
