"""Mandatory project-control document loading and append-only action ledger."""
from __future__ import annotations

import datetime as dt
import pathlib
import re
import uuid

REQUIRED_PROJECT_DOCUMENTS = (
    "docs/STATE.md", "docs/PLAN.md", "docs/CURRENT_TASK.md",
    "PROJECT_CONTROL.md", "PROJECT_PLAN.md",
)
MAX_PROJECT_CONTEXT_CHARS = 200_000

ROOT = pathlib.Path(__file__).resolve().parents[1]
CONTROL_PATH = ROOT / "PROJECT_CONTROL.md"
REQUIRED_SECTIONS = (
    "## 1) مأموریت",
    "## 2) قوانین غیرقابل‌مذاکره",
    "## 6) برنامه بازگشت به ابزارمحوری",
    "## 7) قالب اجباری دفتر اقدامات",
)


def read_required_project_documents(root: pathlib.Path = ROOT, today=None,
                                    max_context_chars: int = MAX_PROJECT_CONTEXT_CHARS) -> dict[str, str]:
    """Shared fail-closed gate for every operational Price_bot entrypoint."""
    root = pathlib.Path(root)
    documents = {}
    for relative_path in REQUIRED_PROJECT_DOCUMENTS:
        path = root / relative_path
        if not path.is_file():
            raise RuntimeError(f"Required project document is missing; manager action blocked: {relative_path}")
        try:
            content = path.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as exc:
            raise RuntimeError(f"Required project document is unreadable; manager action blocked: {relative_path}") from exc
        if not content.strip():
            raise RuntimeError(f"Required project document is empty; manager action blocked: {relative_path}")
        documents[relative_path] = content

    total_chars = sum(len(content) for content in documents.values())
    if total_chars > max_context_chars:
        raise RuntimeError("Mandatory project documents exceed the safe context budget; manager action blocked without truncation.")

    state = documents["docs/STATE.md"]
    if len(state.splitlines()) > 50:
        raise RuntimeError("docs/STATE.md exceeds the 50-line limit; manager action blocked.")
    updated_match = re.search(r"آخرین به‌روزرسانی:\\s*(\\d{4}-\\d{2}-\\d{2})", state)
    expiry_match = re.search(r"اعتبار:.*?(\\d{4}-\\d{2}-\\d{2})", state)
    if not updated_match or not expiry_match:
        raise RuntimeError("docs/STATE.md must declare a valid update date and expiry date; manager action blocked.")
    try:
        updated_date = dt.date.fromisoformat(updated_match.group(1))
        expiry_date = dt.date.fromisoformat(expiry_match.group(1))
    except ValueError as exc:
        raise RuntimeError("docs/STATE.md contains an invalid date; manager action blocked.") from exc
    current_date = today or dt.datetime.now(dt.timezone.utc).date()
    if updated_date > current_date:
        raise RuntimeError("docs/STATE.md update date is in the future; manager action blocked.")
    if expiry_date < updated_date or current_date > expiry_date:
        raise RuntimeError(f"docs/STATE.md is expired (expiry {expiry_date.isoformat()}); manager action blocked.")

    required_markers = {
        "docs/STATE.md": ("مرجع نهایی:", "هیچ معامله واقعی مجاز نیست", "فقط سبد رژیم جاری فعال باشد", "## فایل‌های اجباری برای مطالعه"),
        "docs/PLAN.md": ("### A2. مطالعه اجباری", "fail-closed", "PAPER ONLY", "T1"),
        "docs/CURRENT_TASK.md": ("## کار جاری", "## اقدام بعدی"),
        "PROJECT_CONTROL.md": ("## 1) مأموریت", "## 2) قوانین غیرقابل‌مذاکره", "## 7) قالب اجباری دفتر اقدامات", "PAPER ONLY"),
        "PROJECT_PLAN.md": ("## 1) مأموریت پروژه", "## 2) اصول طراحی و تصمیم‌های قطعی", "PAPER ONLY", "سبد چنداستراتژی"),
    }
    for relative_path, markers in required_markers.items():
        missing = [marker for marker in markers if marker not in documents[relative_path]]
        if missing:
            raise RuntimeError(f"Required project document is incomplete or contradictory; manager action blocked: {relative_path} ({', '.join(missing)})")

    for label in ("PROJECT_CONTROL.md", "PROJECT_PLAN.md"):
        content = documents[label]
        if "سبد" not in content or not ("چنداستراتژی" in content or "چند استراتژی" in content):
            raise RuntimeError(f"{label} lacks the approved multi-strategy portfolio rule; manager action blocked.")
        if "PAPER ONLY" not in content:
            raise RuntimeError(f"{label} lacks the PAPER-only safety rule; manager action blocked.")
    if "PROJECT_CONTROL.md" not in state or "PROJECT_PLAN.md" not in state:
        raise RuntimeError("docs/STATE.md does not identify both authoritative books; manager action blocked.")
    return documents

def read_control_document(path: pathlib.Path = CONTROL_PATH) -> str:
    """Fail closed if the mandatory project charter is missing or incomplete."""
    if not path.is_file():
        raise RuntimeError("PROJECT_CONTROL.md is missing; manager action blocked.")
    content = path.read_text(encoding="utf-8")
    missing = [section for section in REQUIRED_SECTIONS if section not in content]
    if missing:
        raise RuntimeError("PROJECT_CONTROL.md is incomplete; manager action blocked: " + ", ".join(missing))
    return content

def _append(path: pathlib.Path, text: str) -> None:
    with path.open("a", encoding="utf-8") as handle:
        handle.write("\n" + text.rstrip() + "\n")
        handle.flush()

def begin_action(actor: str, action: str, reason: str, permission: str,
                 scope: str, path: pathlib.Path = CONTROL_PATH,
                 risk: str = "اثر محدود به عملیات ثبت‌شده؛ جزئیات باید در نتیجه درج شود.") -> str:
    """Read the charter immediately before an action, then persist its pre-action record."""
    read_control_document(path)
    stamp = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    action_id = f"ACT-{stamp}-{uuid.uuid4().hex[:6].upper()}"
    entry = (
        f"### {action_id} — پیش از اقدام\n"
        f"- زمان UTC: {stamp}\n- عامل: {actor}\n- اقدام: {action}\n"
        f"- هدف/علت: {reason[:500]}\n- مجوز: {permission}\n- محدوده: {scope[:300]}\n"
        f"- ریسک/اثر: {risk[:300]}\n"
        f"- وضعیت: RUNNING"
    )
    _append(path, entry)
    return action_id

def finish_action(action_id: str, status: str, result: str,
                  evidence: str = "خروجی در گزارش همان اجرا ثبت شد.",
                  path: pathlib.Path = CONTROL_PATH) -> None:
    """Re-read the charter and append the outcome; never overwrite prior records."""
    read_control_document(path)
    stamp = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    _append(path, (
        f"#### تکمیل {action_id}\n- زمان UTC: {stamp}\n- وضعیت نهایی: {status}\n"
        f"- نتیجه: {result[:1000]}\n- مدرک: {evidence[:500]}"
    ))
