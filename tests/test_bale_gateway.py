import json
import pathlib
import subprocess
import tempfile
import unittest
from unittest import mock

from scripts import bale_gateway


class BaleGatewayEntrypointGovernanceTests(unittest.TestCase):
    def test_main_fails_closed_before_polling_when_project_documents_are_invalid(self):
        with mock.patch.object(bale_gateway, "read_required_project_documents",
                               side_effect=RuntimeError("Required project document is missing")):
            with mock.patch.object(bale_gateway, "TOKEN", "test-token"), \
                 mock.patch.object(bale_gateway, "OWNER_CHAT", "12345"), \
                 mock.patch.object(bale_gateway, "api") as api_call:
                with self.assertRaisesRegex(RuntimeError, "Required project document"):
                    bale_gateway.main()
        api_call.assert_not_called()


class BaleGatewayStateTests(unittest.TestCase):
    def test_explicit_read_only_request_disables_repository_commit(self):
        task = "فقط وضعیت آخرین اجرای workflow را بخوان؛ هیچ dispatch، تغییر فایل یا اجرای PAPER انجام نده."
        self.assertTrue(bale_gateway._is_explicit_repo_read_only(task))

    def test_ordinary_request_is_not_misclassified_as_read_only(self):
        self.assertFalse(bale_gateway._is_explicit_repo_read_only("وضعیت کلی پروژه را بررسی کن"))


    def test_legacy_offset_state_is_backward_compatible(self):
        with tempfile.TemporaryDirectory() as directory:
            path = pathlib.Path(directory) / ".bale_state.json"
            path.write_text('{"offset": 41}', encoding="utf-8")
            self.assertEqual(bale_gateway.load_state(path), {"offset": 41})

    def test_corrupt_state_fails_closed_instead_of_resetting_offset(self):
        with tempfile.TemporaryDirectory() as directory:
            path = pathlib.Path(directory) / ".bale_state.json"
            path.write_text("{broken", encoding="utf-8")
            with self.assertRaisesRegex(RuntimeError, "unreadable"):
                bale_gateway.load_state(path)

    def test_state_write_is_atomic_and_round_trips_metadata(self):
        with tempfile.TemporaryDirectory() as directory:
            path = pathlib.Path(directory) / ".bale_state.json"
            state = {"offset": 8, "last_processed": {"update_id": 7, "status": "completed"}}
            bale_gateway.save_state(state, path)
            self.assertEqual(json.loads(path.read_text(encoding="utf-8")), state)
            self.assertFalse(path.with_name(path.name + ".tmp").exists())


class BaleGatewayUpdateTests(unittest.TestCase):
    def setUp(self):
        bale_gateway.REPO_WRITE_REQUIRED = False
        self.temp = tempfile.TemporaryDirectory()
        self.state_path = pathlib.Path(self.temp.name) / ".bale_state.json"
        self.state = {"offset": 10}
        self.update = {
            "update_id": 10,
            "message": {
                "message_id": 777,
                "chat": {"id": 12345},
                "text": "/price [READ_ONLY_CONTENT] وضعیت پروژه را گزارش کن",
            },
        }
        self.send_calls = []
        self.executor = mock.Mock(return_value=mock.Mock(returncode=0, stdout="گزارش آماده", stderr=""))

    def tearDown(self):
        self.temp.cleanup()

    def sender(self, chat, text):
        self.send_calls.append((chat, text))

    def test_read_only_request_sets_workflow_output_before_execution(self):
        output_path = self.state_path.parent / "github_output.txt"
        self.update["message"]["text"] = (
            "/price فقط وضعیت آخرین اجرای workflow را بخوان؛ "
            "هیچ dispatch، تغییر فایل یا اجرای PAPER انجام نده."
        )
        with mock.patch.dict("os.environ", {"GITHUB_OUTPUT": str(output_path)}), \
             mock.patch.object(bale_gateway, "OWNER_CHAT", "12345"):
            result = bale_gateway.handle_update(
                self.update, self.state, self.state_path,
                sender=self.sender, executor=self.executor,
            )
        self.assertEqual(result, "completed")
        self.assertIn("repo_write_allowed=false", output_path.read_text(encoding="utf-8"))

    def test_acknowledgement_failure_does_not_advance_offset_or_execute(self):
        def fail_sender(chat, text):
            raise OSError("network unavailable")

        with mock.patch.object(bale_gateway, "OWNER_CHAT", "12345"):
            with self.assertRaises(OSError):
                bale_gateway.handle_update(
                    self.update, self.state, self.state_path,
                    sender=fail_sender, executor=self.executor,
                )
        self.assertEqual(self.state["offset"], 10)
        self.executor.assert_not_called()
        self.assertFalse(self.state_path.exists())

    def test_pending_marker_is_saved_before_executor_starts(self):
        def executor(command, **kwargs):
            saved = json.loads(self.state_path.read_text(encoding="utf-8"))
            self.assertEqual(saved["in_progress"]["update_id"], 10)
            return mock.Mock(returncode=0, stdout="نتیجه", stderr="")

        with mock.patch.object(bale_gateway, "OWNER_CHAT", "12345"):
            result = bale_gateway.handle_update(
                self.update, self.state, self.state_path,
                sender=self.sender, executor=executor,
            )
        self.assertEqual(result, "completed")
        saved = json.loads(self.state_path.read_text(encoding="utf-8"))
        self.assertEqual(saved["offset"], 11)
        self.assertNotIn("in_progress", saved)
        self.assertEqual(saved["last_processed"]["update_id"], 10)
        self.assertEqual(saved["last_processed"]["message_id"], 777)
        self.assertEqual(saved["last_processed"]["status"], "completed")
        self.assertNotIn("text", saved)
        self.assertNotIn("chat_id", saved)

    def test_interrupted_request_is_not_executed_twice(self):
        self.state["in_progress"] = {
            "update_id": 10, "message_id": 777, "started_at_utc": "2026-12-17T00:00:00+00:00"
        }
        bale_gateway.save_state(self.state, self.state_path)
        with mock.patch.object(bale_gateway, "OWNER_CHAT", "12345"):
            result = bale_gateway.handle_update(
                self.update, self.state, self.state_path,
                sender=self.sender, executor=self.executor,
            )
        self.assertEqual(result, "interrupted_not_replayed")
        self.executor.assert_not_called()
        saved = json.loads(self.state_path.read_text(encoding="utf-8"))
        self.assertEqual(saved["offset"], 11)
        self.assertEqual(saved["last_processed"]["status"], "interrupted_not_replayed")
        self.assertIn("اجرای دوباره", self.send_calls[-1][1])

    def test_failed_final_delivery_leaves_pending_and_retry_does_not_reexecute(self):
        calls = {"count": 0}
        def flaky_sender(chat, text):
            calls["count"] += 1
            if calls["count"] == 2:
                raise OSError("delivery failed")
            self.send_calls.append((chat, text))

        with mock.patch.object(bale_gateway, "OWNER_CHAT", "12345"):
            with self.assertRaises(OSError):
                bale_gateway.handle_update(
                    self.update, self.state, self.state_path,
                    sender=flaky_sender, executor=self.executor,
                )
            saved = json.loads(self.state_path.read_text(encoding="utf-8"))
            self.assertEqual(saved["offset"], 10)
            self.assertEqual(saved["in_progress"]["update_id"], 10)
            retry = bale_gateway.handle_update(
                self.update, saved, self.state_path,
                sender=self.sender, executor=self.executor,
            )
        self.assertEqual(retry, "interrupted_not_replayed")
        self.executor.assert_called_once()
        final_state = json.loads(self.state_path.read_text(encoding="utf-8"))
        self.assertEqual(final_state["offset"], 11)

    def test_timeout_is_recorded_without_automatic_reexecution(self):
        def timeout_executor(command, **kwargs):
            raise subprocess.TimeoutExpired(command, 360)
        with mock.patch.object(bale_gateway, "OWNER_CHAT", "12345"):
            result = bale_gateway.handle_update(
                self.update, self.state, self.state_path,
                sender=self.sender, executor=timeout_executor,
            )
        self.assertEqual(result, "timed_out_unknown")
        saved = json.loads(self.state_path.read_text(encoding="utf-8"))
        self.assertEqual(saved["offset"], 11)
        self.assertEqual(saved["last_processed"]["status"], "timed_out_unknown")

    def test_unauthorized_update_is_ignored_and_offset_is_saved(self):
        update = {
            "update_id": 10,
            "message": {"message_id": 888, "chat": {"id": 99999}, "text": "/price do something"},
        }
        with mock.patch.object(bale_gateway, "OWNER_CHAT", "12345"):
            result = bale_gateway.handle_update(
                update, self.state, self.state_path,
                sender=self.sender, executor=self.executor,
            )
        self.assertEqual(result, "ignored")
        self.executor.assert_not_called()
        saved = json.loads(self.state_path.read_text(encoding="utf-8"))
        self.assertEqual(saved["offset"], 11)
        self.assertEqual(saved["last_processed"]["status"], "ignored")
        self.assertEqual(self.send_calls, [])


    def test_newer_update_resolves_missing_pending_without_blocking_queue(self):
        self.state["in_progress"] = {
            "update_id": 10, "message_id": 777, "started_at_utc": "2026-12-17T00:00:00+00:00"
        }
        bale_gateway.save_state(self.state, self.state_path)
        newer = {
            "update_id": 11,
            "message": {
                "message_id": 778,
                "chat": {"id": 12345},
                "text": "/price [READ_ONLY_CONTENT] وضعیت پروژه را گزارش کن",
            },
        }
        with mock.patch.object(bale_gateway, "OWNER_CHAT", "12345"):
            result = bale_gateway.handle_update(
                newer, self.state, self.state_path,
                sender=self.sender, executor=self.executor,
            )
        self.assertEqual(result, "completed")
        self.executor.assert_called_once()
        saved = json.loads(self.state_path.read_text(encoding="utf-8"))
        self.assertEqual(saved["offset"], 12)
        self.assertEqual(saved["last_interrupted"]["update_id"], 10)
        self.assertEqual(saved["last_interrupted"]["status"], "interrupted_not_replayed")
        self.assertEqual(saved["last_processed"]["update_id"], 11)
        self.assertIn("درخواست قبلی", self.send_calls[0][1])


if __name__ == "__main__":
    unittest.main()
