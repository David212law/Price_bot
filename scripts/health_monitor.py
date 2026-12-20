#!/usr/bin/env python3
"""Read-only, fail-closed repository health checks for the central control center."""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
import pathlib
import sys
import urllib.request

# Direct execution sets sys.path[0] to scripts/, not the repository root.
# Add the root before importing the shared project-control package.
ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.project_control import read_required_project_documents
STATE_PATH = ROOT / "reports" / "control_center" / "health_state.json"
# Only the disabled Bale workflow file remains at the top level during freeze.
# All executable workflows, including CI, are archived until manager acceptance.
EXPECTED_WORKFLOWS = {
    "bale_chat.yml",
}
ARCHIVED_WORKFLOWS = {
    "ai-review.yml": ".github/workflows/_disabled/ai-review.yml",
    "control_center_tests.yml": ".github/workflows/_disabled/control_center_tests.yml",
    "automated_regime_paper.yml": ".github/workflows/_disabled/automated_regime_paper.yml",
    "bale_schedule_watchdog.yml": ".github/workflows/_disabled/bale_schedule_watchdog.yml",
    "groq_no_tools_check.yml": ".github/workflows/_disabled/groq_no_tools_check.yml",
}
CRITICAL_FILES = (
    "requirements-paper.txt",
    "scripts/control_center.py",
    "scripts/project_control.py",
    "scripts/bale_gateway.py",
    "scripts/trade_reporting_agent.py",
    "scripts/research/automated_regime_paper.py",
    ".github/workflows/bale_chat.yml",
    ".github/workflows/_disabled/control_center_tests.yml",
    ".github/workflows/_disabled/ai-review.yml",
    ".github/workflows/_disabled/automated_regime_paper.yml",
    ".github/workflows/_disabled/bale_schedule_watchdog.yml",
    ".github/workflows/_disabled/groq_no_tools_check.yml",
    "archive/disabled_agents/groq_agent.py",
)
PYTHON_FILES = (
    "scripts/control_center.py",
    "scripts/bale_gateway.py",
    "scripts/trade_reporting_agent.py",
    "scripts/research/automated_regime_paper.py",
)


def inspect_repository(root: pathlib.Path = ROOT) -> dict:
    """Check repository structure, Python syntax and immutable safety invariants."""
    problems: list[str] = []
    for relative in CRITICAL_FILES:
        if not (root / relative).is_file():
            problems.append("missing_required_file:" + relative)

    workflow_dir = root / ".github" / "workflows"
    if workflow_dir.is_dir():
        active = {p.name for p in workflow_dir.glob("*.yml")} | {
            p.name for p in workflow_dir.glob("*.yaml")
        }
        if active != EXPECTED_WORKFLOWS:
            problems.append("unexpected_active_workflows:" + ",".join(sorted(active)))
    else:
        problems.append("missing_workflow_directory")

    for name, relative in ARCHIVED_WORKFLOWS.items():
        if not (root / relative).is_file():
            problems.append("missing_archived_workflow:" + relative)
        if (workflow_dir / name).exists():
            problems.append("archived_workflow_still_in_root:" + name)

    for relative in PYTHON_FILES:
        path = root / relative
        if path.is_file():
            try:
                compile(path.read_text(encoding="utf-8"), relative, "exec")
            except (SyntaxError, UnicodeError) as exc:
                problems.append("python_syntax_error:" + relative + ":" + str(getattr(exc, "lineno", "?")))

    paper_workflow = root / ".github" / "workflows" / "_disabled" / "automated_regime_paper.yml"
    if paper_workflow.is_file():
        text = paper_workflow.read_text(encoding="utf-8")
        required = (
            'name: Automated Regime Research and Paper Replay',
            'python scripts/research/automated_regime_paper.py',
            'permissions:',
            'contents: read',
        )
        for marker in required:
            if marker not in text:
                problems.append("paper_workflow_safety_marker_missing:" + marker.replace("\n", " "))

    paper_engine = root / "scripts" / "research" / "automated_regime_paper.py"
    if paper_engine.is_file():
        source = paper_engine.read_text(encoding="utf-8")
        if "PAPER" not in source:
            problems.append("paper_engine_mode_marker_missing")

    return {
        "status": "FAIL" if problems else "PASS",
        "problems": problems,
        "checked_files": len(CRITICAL_FILES),
        "compiled_python_files": sum((root / p).is_file() for p in PYTHON_FILES),
        "active_workflows": sorted(
            p.name for p in workflow_dir.glob("*.yml")
        ) if workflow_dir.is_dir() else [],
        "mode": "read_only_no_code_or_secret_mutation",
    }


def _send_bale(text: str) -> None:
    token = os.environ.get("BALE_BOT_TOKEN", "").strip()
    chat_id = os.environ.get("BALE_CHAT_ID", "").strip()
    if not token or not chat_id:
        return
    payload = json.dumps({"chat_id": chat_id, "text": text}, ensure_ascii=False).encode()
    request = urllib.request.Request(
        "https://tapi.bale.ai/bot" + token + "/sendMessage",
        data=payload,
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(request, timeout=20) as response:
        if response.status >= 300:
            raise RuntimeError("Bale notification failed with HTTP " + str(response.status))


def run(root: pathlib.Path = ROOT, notify: bool = True, write_state: bool = True) -> dict:
    read_required_project_documents(root)
    result = inspect_repository(root)
    result["checked_at_utc"] = dt.datetime.now(dt.timezone.utc).isoformat()
    if not write_state:
        result["status_changed"] = None
        result["persistence"] = "skipped_read_only_preflight"
        return result
    state_path = root / "reports" / "control_center" / "health_state.json"
    state_path.parent.mkdir(parents=True, exist_ok=True)
    fingerprint = hashlib.sha256(
        json.dumps({"status": result["status"], "problems": result["problems"]},
                   sort_keys=True).encode()
    ).hexdigest()
    previous = {}
    try:
        previous = json.loads(state_path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        pass
    state_path.write_text(json.dumps({
        "status": result["status"],
        "fingerprint": fingerprint,
        "checked_at_utc": result["checked_at_utc"],
        "problems": result["problems"],
    }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    changed = previous.get("fingerprint") != fingerprint
    result["status_changed"] = changed
    if notify and changed:
        heading = "🟢 سلامت مخزن Price_bot: PASS" if result["status"] == "PASS" else "🔴 هشدار سلامت مخزن Price_bot"
        details = "\n".join("- " + item for item in result["problems"]) or "- فایل‌های ضروری، نحو پایتون و ساختار گردش‌کارها سالم‌اند."
        _send_bale(heading + "\n" + details + "\nحالت بررسی: فقط‌خواندنی؛ هیچ فایل کد یا Secret اصلاح نشده است.")
    return result


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--no-bale", action="store_true")
    parser.add_argument("--no-state-write", action="store_true")
    args = parser.parse_args()
    try:
        result = run(notify=not args.no_bale, write_state=not args.no_state_write)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0 if result["status"] == "PASS" else 1
    except Exception as exc:
        print("HEALTH_MONITOR_ERROR: " + str(exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
