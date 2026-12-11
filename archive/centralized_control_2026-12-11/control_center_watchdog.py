#!/usr/bin/env python3
"""Scheduled health monitor with a single bounded retry for failed diagnostics.

This monitor is send-only to Bale. It never polls Bale updates, executes shell
commands, deploys code, or places exchange orders.
"""
from __future__ import annotations

import json
import os
import urllib.parse
import urllib.request
from datetime import datetime, timezone

REPO = os.environ.get("GITHUB_REPOSITORY", "David212law/Price_bot")
API = "https://api.github.com/repos/" + REPO

# Keep this allowlist synchronized with .github/workflows on main.
# Only the core test workflow is safe for an automatic one-time retry.
DIAGNOSTIC_WORKFLOWS = ("control_center_tests.yml",)
OBSERVED_WORKFLOWS = DIAGNOSTIC_WORKFLOWS + (
    "automated_regime_paper.yml",
    "bale_chat.yml",
    "trade_reporting_agent.yml",
)
MAX_AUTO_RETRY_ATTEMPT = 1


def github_request(path: str, method: str = "GET") -> dict:
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    if not token:
        raise RuntimeError("GITHUB_TOKEN is not configured.")
    req = urllib.request.Request(
        API + "/" + path.lstrip("/"),
        headers={
            "Authorization": "Bearer " + token,
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
        },
        method=method,
    )
    with urllib.request.urlopen(req, timeout=25) as response:
        raw = response.read()
        return json.loads(raw.decode("utf-8")) if raw else {}


def send_bale(message: str) -> bool:
    token = os.environ.get("BALE_BOT_TOKEN", "").strip()
    chat_id = os.environ.get("BALE_CHAT_ID", "").strip()
    if not token or not chat_id:
        print("BALE_NOTIFICATION skipped: credentials unavailable")
        return False
    payload = json.dumps({"chat_id": chat_id, "text": message[:3500]}).encode()
    req = urllib.request.Request(
        "https://tapi.bale.ai/bot" + token + "/sendMessage",
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=20) as response:
        print("BALE_NOTIFICATION sent:", response.status)
    return True


def inspect_workflow(filename: str) -> dict:
    query = urllib.parse.urlencode({"branch": "main", "per_page": 1})
    data = github_request("actions/workflows/" + filename + "/runs?" + query)
    runs = data.get("workflow_runs", [])
    if not runs:
        return {
            "workflow": filename,
            "status": "no_runs",
            "retry": "none",
            "health_issue": filename == "automated_regime_paper.yml",
        }

    run = runs[0]
    state = {
        "workflow": filename,
        "run_id": run.get("id"),
        "run_attempt": int(run.get("run_attempt") or 1),
        "status": run.get("status", "unknown"),
        "conclusion": run.get("conclusion"),
        "created_at": run.get("created_at"),
        "url": run.get("html_url"),
        "retry": "none",
    }
    failed = state["status"] == "completed" and state["conclusion"] == "failure"
    state["health_issue"] = failed
    if filename == "automated_regime_paper.yml" and state.get("created_at"):
        created = datetime.fromisoformat(state["created_at"].replace("Z", "+00:00"))
        age_hours = (datetime.now(timezone.utc) - created).total_seconds() / 3600
        state["age_hours"] = round(age_hours, 2)
        if age_hours > 6:
            state["health_issue"] = True
    if (
        failed
        and filename in DIAGNOSTIC_WORKFLOWS
        and state["run_attempt"] <= MAX_AUTO_RETRY_ATTEMPT
    ):
        github_request(
            "actions/runs/" + str(state["run_id"]) + "/rerun-failed-jobs",
            method="POST",
        )
        state["retry"] = "requested_once"
    elif failed and filename in DIAGNOSTIC_WORKFLOWS:
        state["retry"] = "retry_limit_reached"
    elif failed:
        state["retry"] = "manual_review_only"
    return state


def format_report(results: list[dict]) -> str:
    lines = [
        "🧭 مرکز فرماندهی — گزارش پایش خودکار",
        "زمان UTC: " + datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S"),
        "",
    ]
    for item in results:
        name = item["workflow"]
        if item["status"] == "no_runs":
            lines.append("⚪ " + name + ": هنوز اجرایی ثبت نشده است.")
            continue
        status = item["status"]
        conclusion = item.get("conclusion") or "در حال اجرا/نامشخص"
        lines.append("• " + name + ": " + status + " / " + conclusion)
        if item["retry"] == "requested_once":
            lines.append("  ↳ تلاش مجددِ فقط jobهای ناموفق درخواست شد.")
        elif item["retry"] == "retry_limit_reached":
            lines.append("  ↳ سقف یک تلاش مجدد خودکار طی شده؛ بررسی انسانی لازم است.")
        elif item["retry"] == "manual_review_only":
            lines.append("  ↳ این گردش‌کار فقط گزارش می‌شود؛ اجرای مجدد خودکار انجام نشد.")
        if item.get("age_hours") is not None:
            lines.append("  عمر آخرین اجرا: " + str(item["age_hours"]) + " ساعت")
        if item.get("url"):
            lines.append("  " + item["url"])
    lines += [
        "",
        "محدودیت ایمنی: فقط تست‌های اصلی حداکثر یک‌بار retry می‌شوند.",
        "چرخه PAPER و درگاه بله فقط پایش می‌شوند؛ هیچ سفارش واقعی یا تغییر کد انجام نمی‌شود.",
        "این گردش‌کار فقط پیام می‌فرستد و getUpdates را فراخوانی نمی‌کند.",
    ]
    return "\n".join(lines)


def main() -> int:
    results = []
    errors = []
    for filename in OBSERVED_WORKFLOWS:
        try:
            results.append(inspect_workflow(filename))
        except Exception as exc:
            errors.append(filename + ": " + str(exc))
            results.append({"workflow": filename, "status": "monitor_error", "retry": "none"})
    report = format_report(results)
    if errors:
        report += "\n\nخطاهای پایش:\n" + "\n".join(errors)
    print(report)
    needs_attention = bool(errors) or any(item.get("health_issue") for item in results)
    if needs_attention:
        send_bale("⚠️ نیازمند بررسی مرکز فرماندهی\n\n" + report)
    else:
        print("BALE_NOTIFICATION skipped: all monitored workflows are healthy")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
