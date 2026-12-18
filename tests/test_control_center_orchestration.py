import io
import json
import tempfile
import unittest
from urllib.error import HTTPError
from unittest import mock

from scripts import control_center
from scripts import bale_gateway


class SaveReportReadbackTests(unittest.TestCase):
    def test_save_report_reads_back_exact_written_content(self):
        documents = MandatoryDocumentGateTests()._valid_document_fixture()
        with tempfile.TemporaryDirectory(dir=control_center.ROOT) as temp_dir:
            output = __import__("io").StringIO()
            args = mock.Mock(project="price_bot")
            with mock.patch.object(control_center, "REPORTS", control_center.pathlib.Path(temp_dir)), \
                 mock.patch.object(control_center, "read_required_project_documents", return_value=documents), \
                 mock.patch.object(control_center, "begin_action", return_value="ACT-REPORT-TEST"), \
                 mock.patch.object(control_center, "finish_action") as finish, \
                 mock.patch("sys.stdout", output):
                result = control_center.save_report(
                    args, {"display_name": "Price_bot"}, "read-only report request",
                    "deterministic answer", [{"mode": "read_only"}],
                )
            self.assertEqual(result, 0)
            report_files = list(control_center.pathlib.Path(temp_dir).glob("*.md"))
            self.assertEqual(len(report_files), 1)
            report = report_files[0].read_text(encoding="utf-8")
            self.assertIn("deterministic answer", report)
            self.assertIn("REPORT_SHA256=", output.getvalue())
            self.assertIn("REPORT_CHARS=", output.getvalue())
            finish.assert_called_once()
            self.assertIn("sha256=", finish.call_args.args[2])


class MandatoryDocumentGateTests(unittest.TestCase):
    def test_missing_documents_block_deterministic_dispatch_before_any_action(self):
        with mock.patch.object(control_center, "read_required_project_documents",
                               side_effect=RuntimeError("Required project document is missing")), \
             mock.patch.object(control_center, "dispatch_approved_test") as dispatch, \
             mock.patch.object(control_center, "begin_action") as begin:
            with self.assertRaisesRegex(RuntimeError, "missing"):
                control_center.run_explicit_sequence(
                    "چرخه کامل پژوهش و شبیه‌سازی PAPER را روی main اجرا کن"
                )
        dispatch.assert_not_called()
        begin.assert_not_called()

    def test_missing_documents_block_model_tool_before_action_registration(self):
        with mock.patch.object(control_center, "read_required_project_documents",
                               side_effect=RuntimeError("Required project document is missing")), \
             mock.patch.object(control_center, "begin_action") as begin:
            with self.assertRaisesRegex(RuntimeError, "missing"):
                control_center.execute_tool("get_workflow_status", '{"workflow":"bale_chat.yml"}')
        begin.assert_not_called()

    def test_missing_documents_block_report_before_action_registration(self):
        args = mock.Mock(project="price_bot")
        with mock.patch.object(control_center, "read_required_project_documents",
                               side_effect=RuntimeError("Required project document is missing")), \
             mock.patch.object(control_center, "begin_action") as begin:
            with self.assertRaisesRegex(RuntimeError, "missing"):
                control_center.save_report(args, {"display_name":"Price_bot"},
                                           "status", "answer", [])
        begin.assert_not_called()


    def _valid_document_fixture(self):
        return {
            "docs/STATE.md": """# وضعیت
> آخرین به‌روزرسانی: 2026-12-17
> اعتبار: 2026-12-20
مرجع نهایی: PROJECT_CONTROL.md و PROJECT_PLAN.md
هیچ معامله واقعی مجاز نیست؛ فقط PAPER.
فقط سبد رژیم جاری فعال باشد.
## فایل‌های اجباری برای مطالعه
## مأموریت
خلاصه وضعیت.""",
            "docs/PLAN.md": """# برنامه
### A2. مطالعه اجباری
fail-closed
PAPER ONLY
T1
مطالعه اجباری.""",
            "docs/CURRENT_TASK.md": """# کار جاری
## کار جاری
آزمون محدود.
## اقدام بعدی
ادامه آزمون.""",
            "PROJECT_CONTROL.md": (
                """# دفتر کنترل
## 1) مأموریت
""" + "مأموریت " * 120
                + """
## 2) قوانین غیرقابل‌مذاکره
""" + "PAPER ONLY " * 120
                + """
## 7) قالب اجباری دفتر اقدامات
""" + "ثبت " * 120
                + "سبد چنداستراتژی "
                + """
## 3) معیارهای پذیرش چرخه نهایی
""" + "معیار " * 120
                + """
## مرجع برنامه و اولویت فعلی
""" + "اولویت " * 120
                + """
## 9) ممیزی عامل‌ها و الزام تبعیت
""" + "عامل " * 120
                + """
## 10) سوابق تاریخی
""" + "تاریخچه قدیمی " * 3000
            ),
            "PROJECT_PLAN.md": (
                """# دفتر اهداف
## 1) مأموریت پروژه
""" + "ماموریت " * 120
                + """
## 2) اصول طراحی و تصمیم‌های قطعی
""" + "PAPER ONLY سبد چنداستراتژی " + "ابزارمحور " * 120
                + """
## 3) اهداف کلان و معیارهای پذیرش
### G1 — حاکمیت
""" + "ایمنی " * 2000
                + """
## 4) نقشه راه اجرایی
""" + "P0 تا P8 " * 200
                + """
## 8) وضعیت‌ها و تصمیم‌های جاری
""" + "باز " * 120
                + """
## 9) تاریخچه
""" + "قدیمی " * 3000
            ),
        }

    def test_project_documents_are_fully_validated_but_model_context_is_bounded(self):
        documents = self._valid_document_fixture()
        context = control_center.format_model_project_context(documents)
        self.assertLessEqual(len(context), control_center.MAX_MODEL_PROJECT_CONTEXT_CHARS)
        self.assertIn("docs/STATE.md", context)
        self.assertIn("docs/PLAN.md", context)
        self.assertIn("docs/CURRENT_TASK.md", context)
        self.assertIn("PROJECT_CONTROL.md", context)
        self.assertIn("PROJECT_PLAN.md", context)
        self.assertIn("SAFE SOURCE DOCUMENT FINGERPRINTS", context)
        self.assertEqual(context.count("content_sha256="), 5)
        self.assertIn("[EXCERPT BOUNDED", context)
        self.assertNotIn("تاریخچه قدیمی", context)
        self.assertIn("G1 — حاکمیت", context)

    def test_oversized_source_documents_are_compacted_within_global_budget(self):
        documents = self._valid_document_fixture()
        documents["docs/STATE.md"] += "وضعیت " * 5000
        documents["docs/PLAN.md"] += "برنامه " * 5000
        documents["docs/CURRENT_TASK.md"] += "کار " * 5000

        context = control_center.format_model_project_context(documents)

        self.assertLessEqual(len(context), control_center.MODEL_PROJECT_CONTEXT_TARGET_CHARS)
        self.assertLessEqual(len(context), control_center.MAX_MODEL_PROJECT_CONTEXT_CHARS)
        self.assertIn("[EXCERPT BOUNDED: docs/STATE.md", context)
        self.assertIn("[EXCERPT BOUNDED: docs/PLAN.md", context)
        self.assertIn("[EXCERPT BOUNDED: docs/CURRENT_TASK.md", context)
        self.assertIn("PROJECT_CONTROL.md", context)
        self.assertIn("PROJECT_PLAN.md", context)

    def test_model_brief_has_reserved_headroom_below_hard_limit(self):
        documents = self._valid_document_fixture()
        context = control_center.format_model_project_context(documents)

        self.assertLessEqual(len(context), 18_000)
        self.assertLessEqual(len(context), control_center.MAX_MODEL_PROJECT_CONTEXT_CHARS)
        self.assertIn("## 2) قوانین غیرقابل‌مذاکره", context)
        self.assertIn("## 3) اهداف کلان و معیارهای پذیرش", context)

    def test_live_core_documents_fit_and_are_fully_injected(self):
        documents = control_center.read_required_project_documents()
        limits = {
            "docs/STATE.md": 4_000,
            "docs/PLAN.md": 4_500,
            "docs/CURRENT_TASK.md": 5_500,
        }
        for path, limit in limits.items():
            self.assertLessEqual(len(documents[path]), limit, path)
        context = control_center.format_model_project_context(documents)
        for path in limits:
            self.assertIn(documents[path].strip(), context, path)
            self.assertNotIn("[EXCERPT BOUNDED: " + path, context, path)
        self.assertLessEqual(len(context), control_center.MODEL_PROJECT_CONTEXT_TARGET_CHARS)


class ReadOnlyContentModeTests(unittest.TestCase):
    def _run_read_only(self, response):
        fixture = MandatoryDocumentGateTests()._valid_document_fixture()
        args = mock.Mock(
            project="price_bot",
            task="[READ_ONLY_CONTENT] پنج سند را خلاصه کن و هیچ تغییری نده",
        )
        def fake_load_json(path):
            name = str(path)
            if name.endswith("projects.json"):
                return {"projects": {"price_bot": {"display_name": "Price_bot", "status": "active"}}}
            if name.endswith("agents.json"):
                return {"default_model": "test-model"}
            if name.endswith("policies.json"):
                return {}
            raise AssertionError(name)
        output = io.StringIO()
        with mock.patch.object(control_center, "read_required_project_documents", return_value=fixture), \
             mock.patch.object(control_center, "format_model_project_context", return_value="bounded five-document context"), \
             mock.patch.object(control_center, "load_json", side_effect=fake_load_json), \
             mock.patch.dict("os.environ", {"GROQ_API_KEY": "test-key"}, clear=True), \
             mock.patch.object(control_center, "call_groq", return_value=response) as call_model, \
             mock.patch.object(control_center, "begin_action") as begin, \
             mock.patch.object(control_center, "finish_action") as finish, \
             mock.patch.object(control_center, "execute_tool") as execute, \
             mock.patch.object(control_center, "save_report") as save_report, \
             mock.patch("pathlib.Path.write_text") as write_text, \
             mock.patch("pathlib.Path.mkdir") as mkdir, \
             mock.patch("sys.stdout", output):
            result = control_center.analyze(args)
        return result, output.getvalue(), call_model, begin, finish, execute, save_report, write_text, mkdir

    def test_read_only_content_reads_docs_and_prints_without_writes_or_tools(self):
        result, output, call_model, begin, finish, execute, save_report, write_text, mkdir = self._run_read_only(
            {"role": "assistant", "content": "خلاصه آزمون معتبر"}
        )
        self.assertEqual(result, 0)
        self.assertIn("READ_ONLY_CONTENT", output)
        self.assertIn("خلاصه آزمون معتبر", output)
        self.assertIn("sha256=", output)
        self.assertIn("اندازه خلاصه ارسالی مدل: 29 کاراکتر", output)
        self.assertIsNone(call_model.call_args.args[3])
        begin.assert_not_called()
        finish.assert_not_called()
        execute.assert_not_called()
        save_report.assert_not_called()
        write_text.assert_not_called()
        mkdir.assert_not_called()

    def test_read_only_content_rejects_empty_model_response_without_writing(self):
        fixture = MandatoryDocumentGateTests()._valid_document_fixture()
        args = mock.Mock(project="price_bot", task="[READ_ONLY_CONTENT] گزارش بده")
        def fake_load_json(path):
            name = str(path)
            if name.endswith("projects.json"):
                return {"projects": {"price_bot": {"display_name": "Price_bot", "status": "active"}}}
            if name.endswith("agents.json"):
                return {"default_model": "test-model"}
            return {}
        with mock.patch.object(control_center, "read_required_project_documents", return_value=fixture), \
             mock.patch.object(control_center, "format_model_project_context", return_value="context"), \
             mock.patch.object(control_center, "load_json", side_effect=fake_load_json), \
             mock.patch.dict("os.environ", {"GROQ_API_KEY": "test-key"}, clear=True), \
             mock.patch.object(control_center, "call_groq", return_value={"role": "assistant", "content": ""}), \
             mock.patch.object(control_center, "begin_action") as begin, \
             mock.patch.object(control_center, "save_report") as save_report:
            with self.assertRaisesRegex(RuntimeError, "READ_ONLY_CONTENT_EMPTY_MODEL_RESPONSE"):
                control_center.analyze(args)
        begin.assert_not_called()
        save_report.assert_not_called()

    def test_read_only_content_blocks_unexpected_model_tool_calls(self):
        fixture = MandatoryDocumentGateTests()._valid_document_fixture()
        args = mock.Mock(project="price_bot", task="[READ_ONLY_CONTENT] گزارش بده")
        def fake_load_json(path):
            name = str(path)
            if name.endswith("projects.json"):
                return {"projects": {"price_bot": {"display_name": "Price_bot", "status": "active"}}}
            if name.endswith("agents.json"):
                return {"default_model": "test-model"}
            return {}
        response = {"role": "assistant", "tool_calls": [{"id": "call-1", "function": {"name": "dispatch_approved_test", "arguments": "{}"}}]}
        with mock.patch.object(control_center, "read_required_project_documents", return_value=fixture), \
             mock.patch.object(control_center, "format_model_project_context", return_value="context"), \
             mock.patch.object(control_center, "load_json", side_effect=fake_load_json), \
             mock.patch.dict("os.environ", {"GROQ_API_KEY": "test-key"}, clear=True), \
             mock.patch.object(control_center, "call_groq", return_value=response), \
             mock.patch.object(control_center, "begin_action") as begin, \
             mock.patch.object(control_center, "execute_tool") as execute:
            with self.assertRaisesRegex(RuntimeError, "READ_ONLY_CONTENT_TOOL_CALL_BLOCKED"):
                control_center.analyze(args)
        begin.assert_not_called()
        execute.assert_not_called()


class DeterministicSequenceTests(unittest.TestCase):
    def test_explicit_paper_request_dispatches_without_groq(self):
        calls = []
        with mock.patch.object(control_center, "dispatch_approved_test",
                               side_effect=lambda workflow: calls.append(("dispatch", workflow)) or {"dispatch": "accepted"}), \
             mock.patch.object(control_center, "get_workflow_status",
                               side_effect=lambda workflow: calls.append(("status", workflow)) or {"workflow": workflow, "status": "no_runs"}):
            result = control_center.run_explicit_sequence(
                "چرخه کامل پژوهش و شبیه‌سازی PAPER را روی main اجرا کن"
            )
        self.assertIsNotNone(result)
        answer, results = result
        self.assertIn("PAPER", answer)
        self.assertEqual(calls[0], ("dispatch", "automated_regime_paper.yml"))
        self.assertEqual(calls[1:], [
            ("status", "automated_regime_paper.yml"),
            ("status", "bale_chat.yml"),
        ])
        self.assertEqual(results[0]["status"], "accepted")

    def test_read_only_audit_report_uses_deterministic_github_reads(self):
        documents = MandatoryDocumentGateTests()._valid_document_fixture()
        workflow = (
            "      - name: Run central repository health monitor\n"
            "        run: python scripts/health_monitor.py\n"
            "      - name: Process authorized Bale commands\n"
            "        run: python scripts/bale_gateway.py\n"
        )
        def fake_read(path, start_line=1, end_line=None):
            if path == ".github/workflows/bale_chat.yml":
                content = workflow
                total = len(content.splitlines())
            elif path == "scripts/health_monitor.py":
                content = "health monitor source"
                total = 1
            elif path == "scripts/bale_gateway.py":
                content = "os.replace atomic state write"
                total = 1
            elif path == "reports/control_center/health_state.json":
                content = json.dumps({
                    "status": "PASS", "problems": [],
                    "checked_at_utc": "2026-12-18T07:00:00Z",
                })
                total = 1
            elif path == ".bale_state.json":
                content = json.dumps({
                    "update_id": 88, "message_id": 2100,
                    "status": "completed", "offset": 89,
                })
                total = 1
            elif path == "reports/control_center/action_ledger.md":
                content = "### ACT-20261218-OLD-001 — prior action"
                total = 500
            else:
                raise AssertionError(path)
            return {
                "path": path, "content": content,
                "total_lines": total, "total_characters": len(content),
            }

        task = (
            "Normal mode read-only audit: inspect Bale health and Gateway, "
            "latest scheduled workflow, and action ledger; write pre/post audit "
            "record in the ledger and save the final report."
        )
        with mock.patch.object(control_center, "read_required_project_documents", return_value=documents), \
             mock.patch.object(control_center, "begin_action", return_value="ACT-TEST-1") as begin, \
             mock.patch.object(control_center, "finish_action") as finish, \
             mock.patch.object(control_center, "read_repo_file", side_effect=fake_read) as read_file, \
             mock.patch.object(control_center, "get_workflow_status", return_value={
                 "status": "completed",
                 "recent_runs": [{
                     "id": 123, "event": "schedule", "status": "completed",
                     "conclusion": "success", "created_at": "2026-12-18T05:00:00Z",
                 }],
                 "jobs": [{"name": "Health Monitor", "conclusion": "success"}],
             }) as status:
            result = control_center.run_explicit_sequence(task)

        self.assertIsNotNone(result)
        answer, tool_results = result
        self.assertIn("deterministic", tool_results[0]["mode"])
        self.assertIn("Health Monitor: status=PASS", answer)
        self.assertIn("run_id=123", answer)
        self.assertIn("ACT-20261218-OLD-001", answer)
        self.assertIn("PASS", answer)
        begin.assert_called_once()
        finish.assert_called_once()
        status.assert_called_once_with("bale_chat.yml", event="schedule")
        self.assertTrue(any(call.args[0] == ".bale_state.json" for call in read_file.call_args_list))
        self.assertTrue(any(call.args[0] == "reports/control_center/action_ledger.md" for call in read_file.call_args_list))

    def test_read_only_audit_requires_report_and_ledger_intent(self):
        self.assertTrue(control_center._is_read_only_audit_report_request(
            "read-only audit, save report and action ledger"
        ))
        self.assertFalse(control_center._is_read_only_audit_report_request(
            "read-only status check only"
        ))
        self.assertFalse(control_center._is_read_only_audit_report_request(
            "save report and ledger"
        ))

    def test_workflow_status_supports_schedule_event_filter(self):
        with mock.patch.object(control_center, "github_request", side_effect=[
            {"workflow_runs": [{
                "id": 456, "event": "schedule", "status": "completed",
                "conclusion": "success", "created_at": "2026-12-18T05:00:00Z",
                "run_attempt": 1, "html_url": "https://example.invalid/run/456",
            }]},
            {"jobs": [{"name": "Health Monitor", "status": "completed", "conclusion": "success"}]},
        ]) as request:
            result = control_center.get_workflow_status("bale_chat.yml", event="schedule")
        self.assertIn("event=schedule", request.call_args_list[0].args[0])
        self.assertEqual(result["event"], "schedule")
        self.assertEqual(result["latest_run_id"], 456)

    def test_workflow_status_rejects_unknown_event_filter(self):
        with self.assertRaisesRegex(ValueError, "event filter"):
            control_center.get_workflow_status("bale_chat.yml", event="delete")

    def test_non_explicit_request_does_not_dispatch(self):
        self.assertIsNone(control_center.run_explicit_sequence("وضعیت کلی پروژه را بگو"))

    def test_only_core_workflows_are_dispatchable(self):
        self.assertEqual(control_center.APPROVED_WORKFLOWS,
                         {"control_center_tests.yml", "automated_regime_paper.yml"})
        for protected in ("bale_chat.yml", "trade_reporting_agent.yml",
                          "control_center_watchdog.yml", "control_center.yml",
                          "toolchain_check.yml", "groq_model_shadow_benchmark.yml"):
            self.assertNotIn(protected, control_center.APPROVED_WORKFLOWS)

    def test_status_monitor_rejects_unlisted_workflow(self):
        with self.assertRaises(ValueError):
            control_center.get_workflow_status("unknown.yml")

    def test_report_chunks_preserve_content_and_respect_limit(self):
        report = ("بخش اول\n" + "الف" * 2800 + "\nبخش دوم\n" + "ب" * 2800)
        chunks = bale_gateway.split_report(report, 3000)
        self.assertGreater(len(chunks), 1)
        self.assertTrue(all(len(chunk) <= 3000 for chunk in chunks))
        self.assertEqual("".join(chunks).replace("\n", ""), report.replace("\n", ""))


class ProviderRequestSizeTests(unittest.TestCase):
    def test_oversized_provider_payload_is_rejected_before_network_call(self):
        with mock.patch.object(control_center.urllib.request, "urlopen") as urlopen:
            with self.assertRaisesRegex(RuntimeError, "REQUEST_TOO_LARGE"):
                control_center._provider_completion(
                    "https://provider.invalid/chat/completions",
                    "groq",
                    "test-model",
                    "test-key",
                    [{"role": "user", "content": "x" * 70_000}],
                )
        urlopen.assert_not_called()


class ProviderFailoverTests(unittest.TestCase):
    def test_zai_retries_http_429_with_bounded_backoff(self):
        expected = {"role": "assistant", "content": "fallback ok", "_provider": "zhipu"}
        tool_schema = [{
            "type": "function",
            "function": {"name": "get_workflow_status", "parameters": {"type": "object"}},
        }]
        with mock.patch.object(
            control_center, "_provider_completion",
            side_effect=[RuntimeError("zhipu_TEMPORARY_HTTP_429"), expected],
        ) as provider, mock.patch.object(control_center.time, "sleep") as sleep:
            with mock.patch.dict("os.environ", {"ZHIPU_API_KEY": "zai-secret"}, clear=True):
                result = control_center.call_zhipu(
                    [{"role": "user", "content": "read status"}], tool_schema
                )
        self.assertIs(result, expected)
        self.assertEqual(provider.call_count, 2)
        sleep.assert_called_once_with(2)
        self.assertEqual(provider.call_args.args[5], tool_schema)

    def test_zai_http_429_retry_stops_after_three_total_attempts(self):
        error = RuntimeError("zhipu_TEMPORARY_HTTP_429")
        with mock.patch.object(
            control_center, "_provider_completion", side_effect=[error, error, error]
        ) as provider, mock.patch.object(control_center.time, "sleep") as sleep:
            with mock.patch.dict("os.environ", {"ZHIPU_API_KEY": "zai-secret"}, clear=True):
                with self.assertRaisesRegex(RuntimeError, "zhipu_TEMPORARY_HTTP_429"):
                    control_center.call_zhipu([{"role": "user", "content": "read status"}])
        self.assertEqual(provider.call_count, 3)
        self.assertEqual([call.args[0] for call in sleep.call_args_list], [2, 4])

    def test_groq_success_keeps_nabeghe_unused(self):
        expected = {"role": "assistant", "content": "ok"}
        with mock.patch.object(control_center, "_provider_completion", return_value=expected) as provider:
            with mock.patch.dict("os.environ", {"NABEGHE_API_KEY": "fallback-secret"}):
                result = control_center.call_groq("groq-model", "groq-secret", [{"role": "user", "content": "hi"}])
        self.assertIs(result, expected)
        provider.assert_called_once()
        self.assertEqual(provider.call_args.args[1], "groq")

    def test_temporary_groq_failure_uses_nabeghe_and_same_tool_schema(self):
        expected = {"role": "assistant", "tool_calls": []}
        tool_schema = [{"type": "function", "function": {"name": "safe_test"}}]
        with mock.patch.object(control_center, "_provider_completion", side_effect=[RuntimeError("groq_TEMPORARY_HTTP_429"), expected]) as provider:
            with mock.patch.dict("os.environ", {"NABEGHE_API_KEY": "fallback-secret", "NABEGHE_MODEL": "nabeghe/free"}):
                result = control_center.call_groq("groq-model", "groq-secret", [{"role": "user", "content": "test"}], tool_schema)
        self.assertIs(result, expected)
        self.assertEqual(provider.call_count, 2)
        self.assertEqual(provider.call_args.args[1], "nabeghe")
        self.assertEqual(provider.call_args.args[2], "nabeghe/free")
        self.assertEqual(provider.call_args.args[5], tool_schema)

    def test_groq_tool_choice_conflict_uses_nabeghe_fallback(self):
        expected = {"role": "assistant", "content": "fallback ok", "_provider": "nabeghe"}
        tool_schema = [{"type": "function", "function": {"name": "safe_test"}}]
        error = RuntimeError("groq_HTTP_400 [hint=tool_choice_conflict stage=after_tool_result]")
        with mock.patch.object(control_center, "_provider_completion", side_effect=[error, expected]) as provider:
            with mock.patch.dict("os.environ", {"NABEGHE_API_KEY": "fallback-secret", "NABEGHE_MODEL": "nabeghe/free"}):
                result = control_center.call_groq(
                    "groq-model", "groq-secret",
                    [{"role": "tool", "content": "tool result"}], tool_schema)
        self.assertIs(result, expected)
        self.assertEqual(provider.call_count, 2)
        self.assertEqual(provider.call_args.args[1], "nabeghe")
        self.assertEqual(provider.call_args.args[5], tool_schema)

    def test_initial_read_only_tool_schema_error_uses_zai_fallback(self):
        expected = {"role": "assistant", "content": "fallback ok", "_provider": "zhipu"}
        tool_schema = [{
            "type": "function",
            "function": {"name": "get_workflow_status", "parameters": {"type": "object"}},
        }]
        error = RuntimeError(
            "groq_HTTP_400 [hint=tool_call_schema stage=initial_or_non_tool_followup tool_count=1]"
        )
        with mock.patch.object(
            control_center, "_provider_completion", side_effect=[error, expected]
        ) as provider:
            with mock.patch.dict("os.environ", {"ZHIPU_API_KEY": "zai-secret"}, clear=True):
                result = control_center.call_groq(
                    "groq-model", "groq-secret", [{"role": "user", "content": "read status"}],
                    tool_schema,
                )
        self.assertIs(result, expected)
        self.assertEqual(provider.call_count, 2)
        self.assertEqual(provider.call_args.args[1], "zhipu")
        self.assertEqual(provider.call_args.args[5], tool_schema)

    def test_tool_schema_error_never_falls_back_when_dispatch_is_advertised(self):
        tool_schema = [{
            "type": "function",
            "function": {"name": "dispatch_approved_test", "parameters": {"type": "object"}},
        }]
        error = RuntimeError(
            "groq_HTTP_400 [hint=tool_call_schema stage=initial_or_non_tool_followup]"
        )
        with mock.patch.object(control_center, "_provider_completion", side_effect=error) as provider:
            with mock.patch.dict("os.environ", {"ZHIPU_API_KEY": "zai-secret"}, clear=True):
                with self.assertRaisesRegex(RuntimeError, "tool_call_schema"):
                    control_center.call_groq(
                        "groq-model", "groq-secret", [{"role": "user", "content": "dispatch"}],
                        tool_schema,
                    )
        provider.assert_called_once()
        self.assertEqual(provider.call_args.args[1], "groq")

    def test_tool_schema_error_after_tool_call_does_not_use_read_only_fallback(self):
        tool_schema = [{
            "type": "function",
            "function": {"name": "read_repo_file", "parameters": {"type": "object"}},
        }]
        error = RuntimeError(
            "groq_HTTP_400 [hint=tool_call_schema stage=after_tool_call]"
        )
        with mock.patch.object(control_center, "_provider_completion", side_effect=error) as provider:
            with mock.patch.dict("os.environ", {"ZHIPU_API_KEY": "zai-secret"}, clear=True):
                with self.assertRaisesRegex(RuntimeError, "tool_call_schema"):
                    control_center.call_groq(
                        "groq-model", "groq-secret", [{"role": "assistant", "tool_calls": [{"id": "c1"}]}],
                        tool_schema,
                    )
        provider.assert_called_once()

    def test_groq_tool_choice_conflict_uses_zai_when_nabeghe_missing(self):
        expected = {"role": "assistant", "content": "fallback ok", "_provider": "zhipu"}
        error = RuntimeError("groq_HTTP_400 [hint=tool_choice_conflict stage=after_tool_result]")
        with mock.patch.object(control_center, "_provider_completion", side_effect=[error, expected]) as provider:
            with mock.patch.dict("os.environ", {"ZHIPU_API_KEY": "zai-secret"}, clear=True):
                result = control_center.call_groq(
                    "groq-model", "groq-secret", [{"role": "user", "content": "hi"}])
        self.assertIs(result, expected)
        self.assertEqual(provider.call_count, 2)
        self.assertEqual(provider.call_args.args[1], "zhipu")
        self.assertEqual(provider.call_args.kwargs["extra_payload"], {"thinking": {"type": "disabled"}})

    def test_authentication_failure_does_not_fallback(self):
        with mock.patch.object(control_center, "_provider_completion", side_effect=RuntimeError("groq_HTTP_401")) as provider:
            with mock.patch.dict("os.environ", {"NABEGHE_API_KEY": "fallback-secret"}):
                with self.assertRaisesRegex(RuntimeError, "groq_HTTP_401"):
                    control_center.call_groq("groq-model", "groq-secret", [])
        provider.assert_called_once()


    def test_temporary_groq_failure_uses_zai_when_nabeghe_not_configured(self):
        expected = {"role": "assistant", "content": "ok", "_provider": "zhipu"}
        with mock.patch.object(control_center, "_provider_completion",
                               side_effect=[RuntimeError("groq_TEMPORARY_HTTP_503"), expected]) as provider:
            with mock.patch.dict("os.environ", {"ZHIPU_API_KEY": "zai-secret"}, clear=True):
                result = control_center.call_groq("groq-model", "groq-secret", [{"role": "user", "content": "hi"}])
        self.assertIs(result, expected)
        self.assertEqual(provider.call_count, 2)
        self.assertEqual(provider.call_args.args[1], "zhipu")
        self.assertEqual(provider.call_args.kwargs["extra_payload"], {"thinking": {"type": "disabled"}})

    def test_nabeghe_success_prevents_zai_fallback(self):
        expected = {"role": "assistant", "content": "ok", "_provider": "nabeghe"}
        with mock.patch.object(control_center, "_provider_completion",
                               side_effect=[RuntimeError("groq_TEMPORARY_HTTP_429"), expected]) as provider:
            with mock.patch.dict("os.environ", {
                "NABEGHE_API_KEY": "nabeghe-secret", "ZHIPU_API_KEY": "zai-secret"
            }):
                result = control_center.call_groq("groq-model", "groq-secret", [{"role": "user", "content": "hi"}])
        self.assertIs(result, expected)
        self.assertEqual(provider.call_count, 2)
        self.assertEqual(provider.call_args.args[1], "nabeghe")

    def test_zai_failure_is_reported_without_exposing_credentials(self):
        with mock.patch.object(control_center, "_provider_completion",
                               side_effect=[RuntimeError("groq_TEMPORARY_HTTP_503"),
                                            RuntimeError("zhipu_TEMPORARY_HTTP_503")]):
            with mock.patch.dict("os.environ", {"ZHIPU_API_KEY": "do-not-print-this"}, clear=True):
                with self.assertRaisesRegex(RuntimeError, "Z.ai unavailable"):
                    control_center.call_groq("groq-model", "groq-secret", [{"role": "user", "content": "hi"}])

    def test_missing_nabeghe_key_preserves_primary_error(self):
        with mock.patch.object(control_center, "_provider_completion", side_effect=RuntimeError("groq_TEMPORARY_HTTP_503")) as provider:
            with mock.patch.dict("os.environ", {}, clear=True):
                with self.assertRaisesRegex(RuntimeError, "groq_TEMPORARY_HTTP_503"):
                    control_center.call_groq("groq-model", "groq-secret", [])
        provider.assert_called_once()



class LiveProviderDiagnosticTests(unittest.TestCase):
    def test_diagnostic_calls_each_provider_and_exercises_live_fallback_destinations(self):
        def fake_completion(api_url, provider, model, api_key, messages, tools=None, extra_payload=None):
            return {"role": "assistant", "content": "ok", "_provider": provider}

        env = {
            "GROQ_API_KEY": "groq-test-key",
            "NABEGHE_API_KEY": "nabeghe-test-key",
            "ZHIPU_API_KEY": "zhipu-test-key",
            "GROQ_MODEL": "groq-test-model",
            "NABEGHE_MODEL": "nabeghe-test-model",
            "ZHIPU_MODEL": "zhipu-test-model",
        }
        with mock.patch.dict("os.environ", env, clear=True), \
             mock.patch.object(control_center, "_provider_completion", side_effect=fake_completion):
            report = control_center.diagnose_providers()

        self.assertEqual([x["status"] for x in report["direct_provider_checks"]],
                         ["PASS", "PASS", "PASS"])
        self.assertEqual([x["provider"] for x in report["direct_provider_checks"]],
                         ["groq", "nabeghe", "zhipu"])
        self.assertEqual([x["status"] for x in report["fallback_path_checks"]],
                         ["PASS", "PASS"])
        self.assertEqual([x["provider"] for x in report["fallback_path_checks"]],
                         ["nabeghe", "zhipu"])
        self.assertIn("no_workflow_dispatch", report["safety"])

    def test_bale_diagnostic_phrase_uses_deterministic_path_without_groq_tools(self):
        expected = {"direct_provider_checks": [], "fallback_path_checks": []}
        with mock.patch.object(control_center, "diagnose_providers", return_value=expected):
            result = control_center.run_explicit_sequence(
                "تست تشخیصی اتصال مدل‌های Groq، Nabeghe و Z.ai را انجام بده"
            )
        self.assertIsNotNone(result)
        answer, report = result
        self.assertIn("تشخیصی", answer)
        self.assertEqual(report, expected)
        with mock.patch.object(control_center, "diagnose_providers", return_value=expected):
            plain_status = control_center.run_explicit_sequence(
                "فقط وضعیت اتصال و عملکرد مدل‌های Groq، Nabeghe و Z.ai را بررسی کن"
            )
        self.assertIsNotNone(plain_status)


class ProviderHttpErrorDiagnosticsTests(unittest.TestCase):
    def test_http_400_reports_safe_stage_metadata_without_raw_provider_text(self):
        raw_body = json.dumps({
            "error": {
                "type": "invalid_request_error",
                "code": "invalid_tool_choice",
                "param": "tool_choice",
                "message": (
                    "Tool choice is none, but model called a tool. "
                    "secret=sk-test-secret and private prompt: NEVER-LEAK-THIS"
                ),
            }
        }).encode("utf-8")
        error = HTTPError(
            "https://api.groq.com/openai/v1/chat/completions",
            400,
            "Bad Request",
            {"x-request-id": "req-safe-123"},
            io.BytesIO(raw_body),
        )
        messages = [
            {"role": "user", "content": "private prompt NEVER-LEAK-THIS"},
            {"role": "assistant", "tool_calls": [{"id": "call_1"}]},
            {"role": "tool", "tool_call_id": "call_1", "content": "private tool result"},
        ]
        tools = [{"type": "function", "function": {"name": "get_workflow_status"}}]

        with mock.patch.object(control_center.urllib.request, "urlopen", side_effect=error):
            with self.assertRaisesRegex(RuntimeError, "groq_HTTP_400") as raised:
                control_center._provider_completion(
                    "https://api.groq.com/openai/v1/chat/completions",
                    "groq",
                    "test-model",
                    "api-key-must-not-appear",
                    messages,
                    tools,
                )

        diagnostic = str(raised.exception)
        self.assertIn("request_id=req-safe-123", diagnostic)
        self.assertIn("error_type=invalid_request_error", diagnostic)
        self.assertIn("error_code=invalid_tool_choice", diagnostic)
        self.assertIn("error_param=tool_choice", diagnostic)
        self.assertIn("hint=tool_choice_conflict", diagnostic)
        self.assertIn("stage=after_tool_result", diagnostic)
        self.assertIn("message_count=3", diagnostic)
        self.assertIn("tool_count=1", diagnostic)
        self.assertIn("last_role=tool", diagnostic)
        self.assertIn("assistant_tool_calls=true", diagnostic)
        self.assertIn("tool_choice=auto", diagnostic)
        self.assertNotIn("sk-test-secret", diagnostic)
        self.assertNotIn("api-key-must-not-appear", diagnostic)
        self.assertNotIn("NEVER-LEAK-THIS", diagnostic)
        self.assertNotIn("Tool choice is none", diagnostic)
        self.assertNotIn("private tool result", diagnostic)

    def test_provider_error_hint_classifies_without_returning_message(self):
        self.assertEqual(
            control_center._provider_error_hint("Invalid messages schema in request"),
            "request_schema",
        )
        self.assertEqual(
            control_center._provider_error_hint("The model was not found"),
            "model_parameter",
        )
        self.assertEqual(
            control_center._provider_error_hint("unrecognized provider detail"),
            "unspecified",
        )

    def test_provider_diagnostic_token_redacts_credential_like_values(self):
        self.assertEqual(
            control_center._safe_provider_diagnostic_token("sk-test-secret"),
            "redacted",
        )
        self.assertEqual(
            control_center._safe_provider_diagnostic_token("gsk_0123456789abcdef"),
            "redacted",
        )
        self.assertEqual(
            control_center._safe_provider_diagnostic_token("Bearer sensitive-token-value"),
            "redacted",
        )
        self.assertEqual(
            control_center._safe_provider_diagnostic_token("invalid_tool_choice"),
            "invalid_tool_choice",
        )

class EmptyModelResponseDiagnosticsTests(unittest.TestCase):
    def test_empty_content_reports_allowlisted_metadata_without_reasoning_or_prompt(self):
        payload = {
            "choices": [{
                "index": 0,
                "finish_reason": "length",
                "message": {
                    "role": "assistant",
                    "content": "",
                    "reasoning": "PRIVATE_REASONING_DO_NOT_LOG",
                    "refusal": None,
                },
            }],
            "usage": {"prompt_tokens": 123, "completion_tokens": 450, "total_tokens": 573},
        }
        http_response = mock.MagicMock()
        http_response.__enter__.return_value.read.return_value = json.dumps(payload).encode("utf-8")

        with mock.patch.object(control_center.urllib.request, "urlopen", return_value=http_response):
            with self.assertRaisesRegex(RuntimeError, "groq_EMPTY_CONTENT_RESPONSE") as raised:
                control_center._provider_completion(
                    "https://api.groq.com/openai/v1/chat/completions",
                    "groq",
                    "test-model",
                    "api-key-must-not-appear",
                    [{"role": "user", "content": "PRIVATE_PROMPT_DO_NOT_LOG"}],
                )

        diagnostic = str(raised.exception)
        self.assertIn("finish_reason=length", diagnostic)
        self.assertIn("content_type=str", diagnostic)
        self.assertIn("content_chars=0", diagnostic)
        self.assertIn("reasoning_present=true", diagnostic)
        self.assertIn("reasoning_chars=28", diagnostic)
        self.assertIn("prompt_tokens=123", diagnostic)
        self.assertIn("completion_tokens=450", diagnostic)
        self.assertNotIn("PRIVATE_REASONING_DO_NOT_LOG", diagnostic)
        self.assertNotIn("PRIVATE_PROMPT_DO_NOT_LOG", diagnostic)
        self.assertNotIn("api-key-must-not-appear", diagnostic)

    def test_empty_content_is_eligible_for_configured_provider_fallback(self):
        expected = {"role": "assistant", "content": "fallback answer", "_provider": "nabeghe"}
        with mock.patch.object(
            control_center, "_provider_completion",
            side_effect=[RuntimeError("groq_EMPTY_CONTENT_RESPONSE [finish_reason=length]"), expected],
        ) as provider:
            with mock.patch.dict("os.environ", {
                "NABEGHE_API_KEY": "fallback-secret",
                "NABEGHE_MODEL": "nabeghe/free",
            }, clear=True):
                result = control_center.call_groq(
                    "groq-model", "groq-secret", [{"role": "user", "content": "test"}]
                )

        self.assertIs(result, expected)
        self.assertEqual(provider.call_count, 2)
        self.assertEqual(provider.call_args.args[1], "nabeghe")

    def test_blank_content_with_tool_calls_is_not_misclassified_as_empty_answer(self):
        payload = {
            "choices": [{
                "index": 0,
                "finish_reason": "tool_calls",
                "message": {
                    "role": "assistant",
                    "content": "",
                    "tool_calls": [{"id": "call_1", "type": "function"}],
                },
            }],
        }
        http_response = mock.MagicMock()
        http_response.__enter__.return_value.read.return_value = json.dumps(payload).encode("utf-8")

        with mock.patch.object(control_center.urllib.request, "urlopen", return_value=http_response):
            message = control_center._provider_completion(
                "https://api.groq.com/openai/v1/chat/completions",
                "groq",
                "test-model",
                "api-key",
                [{"role": "user", "content": "test"}],
            )

        self.assertEqual(len(message["tool_calls"]), 1)



class SasanProjectIsolationTests(unittest.TestCase):
    def _sasan_project(self, **overrides):
        project = {
            "display_name": "Sasan Mehregan Media",
            "repository": None,
            "status": "registered_in_monorepo_planning_only",
        }
        project.update(overrides)
        return project

    def test_sasan_planning_profile_exposes_no_tools_for_any_task(self):
        for task in (
            "وضعیت پروژه را بررسی کن",
            "فایل‌های مخزن را جستجو کن",
            "workflow را اجرا کن و dispatch بزن",
            "کد را بخوان و تست کن",
        ):
            self.assertEqual(
                control_center.select_project_tools(
                    "sasan_media", self._sasan_project(), task
                ),
                [],
            )

    def test_sasan_tool_call_is_denied_before_any_repository_or_workflow_access(self):
        with mock.patch.object(control_center, "read_required_project_documents", return_value={}), \
             mock.patch.object(control_center, "begin_action", return_value="ACT-SASAN-DENY"), \
             mock.patch.object(control_center, "finish_action") as finish, \
             mock.patch.object(control_center, "read_repo_file") as read_file, \
             mock.patch.object(control_center, "search_repository") as search, \
             mock.patch.object(control_center, "dispatch_approved_test") as dispatch, \
             mock.patch.object(control_center, "get_workflow_status") as status:
            with self.assertRaisesRegex(PermissionError, "PROJECT_POLICY_DENIED"):
                control_center.execute_tool(
                    "read_repo_file", '{"path":"docs/STATE.md"}', "sasan_media"
                )
        read_file.assert_not_called()
        search.assert_not_called()
        dispatch.assert_not_called()
        status.assert_not_called()
        finish.assert_called_once()
        self.assertEqual(finish.call_args.args[1], "FAILED")

    def test_sasan_invalid_status_or_connected_repository_fails_closed(self):
        with self.assertRaisesRegex(RuntimeError, "PROFILE_INVALID"):
            control_center.select_project_tools(
                "sasan_media",
                self._sasan_project(status="active"),
                "read files",
            )
        with self.assertRaisesRegex(RuntimeError, "MUST_REMAIN_UNCONNECTED"):
            control_center.select_project_tools(
                "sasan_media",
                self._sasan_project(repository="David212law/Price_bot"),
                "read files",
            )

    def test_unknown_project_fails_closed(self):
        with self.assertRaisesRegex(RuntimeError, "UNKNOWN_OR_INACTIVE"):
            control_center.select_project_tools(
                "unknown", {"status": "active"}, "read files"
            )

    def test_price_bot_read_and_status_tools_remain_available(self):
        project = {"status": "active"}
        read_tools = control_center.select_project_tools(
            "price_bot", project, "فایل‌ها را جستجو کن"
        )
        status_tools = control_center.select_project_tools(
            "price_bot", project, "وضعیت workflow"
        )
        self.assertEqual(
            {item["function"]["name"] for item in read_tools},
            {"search_repository", "read_repo_file"},
        )
        self.assertEqual(
            {item["function"]["name"] for item in status_tools},
            {"get_workflow_status"},
        )

    def test_sasan_document_allowlist_is_confined_to_project_root(self):
        self.assertTrue(all(
            path.startswith("projects/sasan_mehregan_media/")
            for path in control_center.SASAN_MEDIA_DOCUMENTS
        ))

    def test_missing_sasan_document_blocks_planning_context(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            with self.assertRaisesRegex(RuntimeError, "Required Sasan project document is missing"):
                control_center.load_sasan_media_documents(temp_dir)

    def test_sasan_project_symlink_escape_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            base = control_center.pathlib.Path(temp_dir)
            root = base / "repo"
            outside = base / "outside"
            root.mkdir()
            outside.mkdir()
            (root / "projects").mkdir()
            (root / "projects" / "sasan_mehregan_media").symlink_to(
                outside, target_is_directory=True
            )
            with self.assertRaisesRegex(RuntimeError, "root symlink escaped"):
                control_center.load_sasan_media_documents(root)

    def test_sasan_report_path_cannot_escape_through_symlink(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            base = control_center.pathlib.Path(temp_dir)
            reports = base / "reports"
            outside = base / "outside"
            reports.mkdir()
            outside.mkdir()
            (reports / "sasan_media").symlink_to(outside, target_is_directory=True)
            with self.assertRaisesRegex(RuntimeError, "namespace symlink escaped"):
                control_center.sasan_report_directory(reports)

    def test_sasan_reports_are_persisted_under_control_center_namespace(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            reports = control_center.pathlib.Path(temp_dir) / "reports"
            result = control_center.sasan_report_directory(reports)
            self.assertEqual(result, reports.resolve() / "sasan_media")

    def test_price_bot_cannot_read_sasan_report_paths(self):
        with mock.patch.object(control_center, "github_request") as request:
            with self.assertRaisesRegex(PermissionError, "cannot read Sasan"):
                control_center.read_repo_file(
                    "reports/control_center/sasan_media/private.md"
                )
        request.assert_not_called()

    def test_price_bot_repository_search_hides_sasan_reports(self):
        payload = {
            "items": [
                {"path": "reports/control_center/sasan_media/private.md", "html_url": "private"},
                {"path": "reports/control_center/price_bot/report.md", "html_url": "allowed"},
            ]
        }
        response = mock.MagicMock()
        response.__enter__.return_value.read.return_value = json.dumps(payload).encode("utf-8")
        with mock.patch.object(control_center.urllib.request, "urlopen", return_value=response):
            results = control_center.search_repository("report", project_id="price_bot")
        self.assertEqual(results, [
            {"path": "reports/control_center/price_bot/report.md", "url": "allowed"}
        ])


    def test_sasan_action_ledger_is_project_private(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            reports = control_center.pathlib.Path(temp_dir) / "reports"
            with mock.patch.object(control_center, "REPORTS", reports):
                ledger = control_center.project_action_ledger_path("sasan_media")
                self.assertEqual(ledger, reports.resolve() / "sasan_media" / "action_ledger.md")
                self.assertIsNone(control_center.project_action_ledger_path("price_bot"))

    def test_sasan_action_wrappers_use_private_ledger_for_both_phases(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            reports = control_center.pathlib.Path(temp_dir) / "reports"
            with mock.patch.object(control_center, "REPORTS", reports), \
                 mock.patch.object(control_center, "begin_action", return_value="ACT-SASAN-LEDGER") as begin, \
                 mock.patch.object(control_center, "finish_action") as finish:
                action_id = control_center.begin_project_action(
                    "sasan_media", "manager", "test", "reason", "permission", "scope"
                )
                control_center.finish_project_action(
                    "sasan_media", action_id, "PASSED_WITH_EVIDENCE", "result", "evidence"
                )
        expected = reports.resolve() / "sasan_media" / "action_ledger.md"
        self.assertEqual(begin.call_args.kwargs["ledger_path"], expected)
        self.assertEqual(finish.call_args.kwargs["ledger_path"], expected)

if __name__ == "__main__":
    unittest.main()
