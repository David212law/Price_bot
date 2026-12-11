"""Mandatory project-control document loading and append-only action ledger."""
from __future__ import annotations

import datetime as dt
import pathlib
import uuid

ROOT = pathlib.Path(__file__).resolve().parents[1]
CONTROL_PATH = ROOT / "PROJECT_CONTROL.md"
REQUIRED_SECTIONS = (
    "## 1) مأموریت",
    "## 2) قوانین غیرقابل‌مذاکره",
    "## 6) برنامه بازگشت به ابزارمحوری",
    "## 7) قالب اجباری دفتر اقدامات",
)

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
        f"- ریسک/اثر: {risk[:300]}\\n"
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
