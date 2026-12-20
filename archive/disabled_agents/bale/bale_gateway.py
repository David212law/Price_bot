#!/usr/bin/env python3
"""Single authorized Bale ingress for the AI control center.

The gateway uses an at-most-once recovery policy for uncertain executions:
a request marked in_progress is never silently executed a second time.
"""
import datetime as dt
import json
import os
import pathlib
import subprocess
import sys
import urllib.parse
import urllib.request

try:
    from scripts.project_control import read_required_project_documents
except ModuleNotFoundError:
    from project_control import read_required_project_documents

TOKEN = os.environ.get("BALE_BOT_TOKEN", "").strip()
OWNER_CHAT = str(os.environ.get("BALE_CHAT_ID", "")).strip()
API = "https://tapi.bale.ai/bot" + TOKEN
STATE = pathlib.Path(".bale_state.json")
REPO_WRITE_REQUIRED = False


def api(method, payload=None):
    if method == "getUpdates":
        url = API + "/" + method + "?" + urllib.parse.urlencode(payload or {})
        req = urllib.request.Request(url)
    else:
        data = json.dumps(payload or {}, ensure_ascii=False).encode()
        req = urllib.request.Request(
            API + "/" + method, data=data,
            headers={"Content-Type": "application/json"},
        )
    with urllib.request.urlopen(req, timeout=20) as response:
        result = json.loads(response.read().decode())
    if isinstance(result, dict) and result.get("ok") is False:
        raise RuntimeError("Bale API rejected the request.")
    return result


def load_state(path=STATE):
    """Read the legacy offset or the extended journal; never reset corrupt state."""
    path = pathlib.Path(path)
    if not path.exists():
        return {"offset": 0}
    try:
        state = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise RuntimeError("Bale state is unreadable; polling blocked to prevent replay.") from exc
    if not isinstance(state, dict):
        raise RuntimeError("Bale state has an invalid shape; polling blocked.")
    try:
        offset = int(state.get("offset", 0))
    except (TypeError, ValueError) as exc:
        raise RuntimeError("Bale state offset is invalid; polling blocked.") from exc
    if offset < 0:
        raise RuntimeError("Bale state offset is negative; polling blocked.")
    state["offset"] = offset
    return state


def save_state(state, path=STATE):
    """Atomically persist state so an interrupted write cannot corrupt the offset."""
    path = pathlib.Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + ".tmp")
    payload = json.dumps(state, ensure_ascii=False, sort_keys=True)
    temporary.write_text(payload, encoding="utf-8")
    os.replace(temporary, path)


def split_report(text, max_chars=3000):
    """Split a report in order without dropping its beginning or ending."""
    remaining = text or "پاسخی تولید نشد."
    chunks = []
    while remaining:
        if len(remaining) <= max_chars:
            chunks.append(remaining)
            break
        cut = remaining.rfind("\n", 0, max_chars)
        if cut < max_chars // 2:
            cut = max_chars
        chunks.append(remaining[:cut])
        remaining = remaining[cut:].lstrip("\n")
    return chunks


def send(chat, text):
    text = (text or "پاسخی تولید نشد.")[:3500]
    return api("sendMessage", {"chat_id": chat, "text": text})


def route(text):
    text = text.strip()
    if text in ("/start", "/help", "راهنما"):
        return None, (
            "مرکز فرماندهی هوشمند فعال است.\n"
            "/price <درخواست> — مدیریت Price_bot\n"
            "/media <درخواست> — مدیریت ساسان مهرگان\n"
            "/status — وضعیت اتصال\n"
            "درخواست بدون پیشوند به Price_bot ارجاع می‌شود.\n"
            "مدیر مرکزی می‌تواند مخزن را جست‌وجو و بخواند، تست‌ها و چرخه PAPER مجاز را اجرا کند و وضعیت ابزارها را نظارت کند.\n"
            "معاملات واقعی و اجرای کد دلخواه ممنوع است؛ درگاه دریافت بله محافظت‌شده است."
        )
    if text == "/status":
        return None, "درگاه بله فعال است؛ درخواست‌ها به مرکز فرماندهی هوشمند هدایت می‌شوند. اجرای ابزارها محدود به فهرست مجاز است."
    if text.startswith("/price "):
        return "price_bot", text[7:].strip()
    if text.startswith("/media "):
        return "sasan_media", text[7:].strip()
    if text.startswith("/run "):
        parts = text.split(maxsplit=2)
        if len(parts) < 3:
            return None, "قالب درست: /run price_bot <درخواست> یا /run sasan_media <درخواست>"
        aliases = {"price_bot": "price_bot", "sasan_media": "sasan_media"}
        if parts[1] not in aliases:
            return None, "نام پروژه ناشناخته است."
        return aliases[parts[1]], parts[2]
    return "price_bot", text


def _is_explicit_repo_read_only(task):
    """Recognize only explicit requests to inspect without dispatching or changing repository files."""
    value = str(task or "").lower()
    asks_read = any(token in value for token in ("فقط", "صرفاً", "صرفا")) and any(
        token in value for token in ("بخوان", "خواندن", "وضعیت", "read-only", "read only")
    )
    forbids_mutation = any(token in value for token in (
        "هیچ dispatch", "بدون dispatch", "dispatch نکن", "تغییر فایل", "تغییر مخزن",
        "هیچ فایل", "بدون تغییر", "paper انجام نده", "اجرای paper نکن",
        "no dispatch", "no file changes", "do not dispatch", "do not modify",
    ))
    return asks_read and forbids_mutation


def _write_github_output(name, value):
    """Expose a non-sensitive workflow decision to later steps."""
    output_path = os.environ.get("GITHUB_OUTPUT", "").strip()
    if not output_path:
        return
    with open(output_path, "a", encoding="utf-8") as handle:
        handle.write(f"{name}={value}\n")


def _utc_now():
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")


def _commit_update(state, update, status, path):
    message = update.get("message") or {}
    state["offset"] = max(int(state.get("offset", 0)), int(update["update_id"]) + 1)
    state.pop("in_progress", None)
    state["last_processed"] = {
        "update_id": int(update["update_id"]),
        "message_id": message.get("message_id"),
        "processed_at_utc": _utc_now(),
        "status": status,
    }
    save_state(state, path)


def handle_update(update, state, state_path=STATE, sender=send, executor=subprocess.run):
    """Process one update and persist its offset only after it is safely resolved."""
    if "update_id" not in update:
        raise RuntimeError("Bale update has no update_id; polling blocked.")
    uid = int(update["update_id"])
    if uid < int(state.get("offset", 0)):
        return "already_processed"

    message = update.get("message") or {}
    chat = str((message.get("chat") or {}).get("id", ""))
    text = message.get("text", "")
    message_id = message.get("message_id")

    pending = state.get("in_progress")
    if pending:
        pending_id = int(pending.get("update_id", -1))
        if pending_id == uid:
            sender(chat or OWNER_CHAT, "نتیجه درخواست قبلی نامشخص ماند؛ برای جلوگیری از اجرای دوباره، آن را خودکار تکرار نکردم. لطفاً /status را بررسی و در صورت نیاز درخواست را دوباره ارسال کن.")
            _commit_update(state, update, "interrupted_not_replayed", state_path)
            return "interrupted_not_replayed"
        if pending_id < uid:
            sender(chat or OWNER_CHAT, "درخواست قبلی با شناسه پیام ثبت‌شده نتیجه قطعی ندارد؛ برای جلوگیری از اجرای دوباره آن را تکرار نمی‌کنم و اکنون درخواست جدید را بررسی می‌کنم.")
            state["offset"] = max(int(state.get("offset", 0)), pending_id + 1)
            state["last_interrupted"] = {
                "update_id": pending_id,
                "message_id": pending.get("message_id"),
                "processed_at_utc": _utc_now(),
                "status": "interrupted_not_replayed",
            }
            state.pop("in_progress", None)
            save_state(state, state_path)
        else:
            raise RuntimeError("Bale updates arrived out of order; polling blocked.")

    if not text or chat != OWNER_CHAT:
        _commit_update(state, update, "ignored", state_path)
        return "ignored"

    project, task = route(text)
    if project is None:
        sender(chat, task)
        _commit_update(state, update, "help_or_status", state_path)
        return "help_or_status"
    if not task:
        sender(chat, "درخواست خالی است. از /help راهنما بگیر.")
        _commit_update(state, update, "empty_request", state_path)
        return "empty_request"

    # Read-only requests may create ephemeral runner files, but must never commit them.
    global REPO_WRITE_REQUIRED
    repo_read_only = _is_explicit_repo_read_only(task)
    if not repo_read_only:
        REPO_WRITE_REQUIRED = True
    _write_github_output("repo_write_allowed", "true" if REPO_WRITE_REQUIRED else "false")

    # Acknowledge first. If this fails, the offset remains unchanged.
    sender(chat, "درخواست دریافت شد؛ مدیر هوشمند در حال بررسی و استفاده از ابزارهای مجاز است.")
    state["in_progress"] = {
        "update_id": uid,
        "message_id": message_id,
        "started_at_utc": _utc_now(),
    }
    save_state(state, state_path)

    command = [
        sys.executable, "scripts/control_center.py", "analyze",
        "--project", project, "--task", task,
    ]
    try:
        result = executor(command, capture_output=True, text=True, timeout=360)
    except subprocess.TimeoutExpired:
        sender(chat, "اجرای درخواست از مهلت مجاز عبور کرد؛ برای جلوگیری از اجرای دوباره خودکار، نتیجه نامشخص ثبت شد. ابتدا /status را بررسی کن.")
        _commit_update(state, update, "timed_out_unknown", state_path)
        return "timed_out_unknown"
    except Exception as exc:
        sender(chat, "اجرای درخواست کامل نشد؛ خطای داخلی از نوع " + type(exc).__name__ + ".")
        _commit_update(state, update, "execution_error", state_path)
        return "execution_error"

    if result.returncode == 0:
        marker = "REPORT_PATH="
        report_path = next(
            (line.split("=", 1)[1].strip()
             for line in result.stdout.splitlines() if line.startswith(marker)),
            None,
        )
        try:
            report = pathlib.Path(report_path).read_text(encoding="utf-8") if report_path else result.stdout
        except (OSError, UnicodeError):
            report = "مدیر درخواست را بدون خطای اجرایی به پایان رساند، اما فایل گزارش قابل خواندن نبود. وضعیت اجرای واقعی را جداگانه بررسی کن."
        for chunk in split_report(report):
            sender(chat, chunk)
        _commit_update(state, update, "completed", state_path)
        return "completed"

    error = (result.stderr or result.stdout or "خطای نامشخص")[-1800:]
    sender(chat, "اجرای درخواست کامل نشد:\n" + error)
    _commit_update(state, update, "failed", state_path)
    return "failed"


def main():
    # The gateway is an operational entrypoint too: validate the five current
    # project documents before checking credentials or making any network call.
    read_required_project_documents()
    if not TOKEN or not OWNER_CHAT:
        raise SystemExit("Bale credentials are not configured.")
    global REPO_WRITE_REQUIRED
    REPO_WRITE_REQUIRED = False
    state = load_state()
    updates = api("getUpdates", {"offset": state["offset"], "timeout": 5}).get("result", [])
    for update in updates:
        handle_update(update, state)
    if updates:
        # A mixed batch must persist any ordinary request, even if a later
        # message in the same poll was explicitly read-only.
        _write_github_output("repo_write_allowed", "true" if REPO_WRITE_REQUIRED else "false")


if __name__ == "__main__":
    main()
