#!/usr/bin/env python3
"""Deterministic audit, explicit request sequences and internal report writing.

This module contains no entrypoint or network transport of its own. Runtime
dependencies are bound by the coordinator before a sequence is invoked.
"""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import pathlib
import re

try:
    from scripts.project_control import (
        begin_action, finish_action, read_required_project_documents,
        REQUIRED_PROJECT_DOCUMENTS,
    )
except ModuleNotFoundError:
    from project_control import (
        begin_action, finish_action, read_required_project_documents,
        REQUIRED_PROJECT_DOCUMENTS,
    )

ROOT = pathlib.Path(__file__).resolve().parents[1]
REPORTS = ROOT / "reports" / "control_center"
read_repo_file = None
get_workflow_status = None
diagnose_providers = None
execute_tool = None


def bind(runtime):
    """Bind the coordinator's current audited I/O and action dependencies."""
    for name in (
        "ROOT", "REPORTS", "REQUIRED_PROJECT_DOCUMENTS",
        "read_required_project_documents", "begin_action", "finish_action",
        "read_repo_file", "get_workflow_status", "diagnose_providers",
        "execute_tool",
    ):
        if name in runtime:
            globals()[name] = runtime[name]


def _is_read_only_audit_report_request(task):
    lower = str(task or "").lower()
    read_only = any(marker in lower for marker in (
        "read-only", "read only", "فقط خواندن", "فقط خواندنی", "صرفاً خواندن",
    ))
    wants_report = any(marker in lower for marker in ("گزارش", "report"))
    wants_ledger = any(marker in lower for marker in ("دفتر", "ledger", "action_ledger"))
    return read_only and wants_report and wants_ledger


def run_read_only_audit_sequence(task):
    """Deterministic GitHub read-only audit/report path; does not call an LLM or execute tools."""
    if not _is_read_only_audit_report_request(task):
        return None

    project_documents = read_required_project_documents()
    action_id = begin_action(
        "central_manager",
        "deterministic_read_only_audit",
        "جمع‌آوری مستقیم شواهد read-only برای درخواست گزارش/دفتر؛ بدون وابستگی به tool-call مدل.",
        "درخواست صریح مالک برای حسابرسی و گزارش؛ فقط GitHub GET و ثبت داخلی گزارش/دفتر",
        "پنج سند، health/Gateway state، Bale workflow، ledger",
    )
    try:
        # Every repository/API read is preceded by the shared five-document gate.
        def guarded_read(path, start_line=1, end_line=None):
            read_required_project_documents()
            return read_repo_file(path, start_line, end_line)

        def guarded_status(workflow, event=None):
            read_required_project_documents()
            return get_workflow_status(workflow, event=event)

        source_paths = [
            ".github/workflows/bale_chat.yml",
            "scripts/health_monitor.py",
            "scripts/bale_gateway.py",
        ]
        source_reads = {path: guarded_read(path, 1, 200) for path in source_paths}
        health_raw = guarded_read("reports/control_center/health_state.json", 1, 100)
        gateway_raw = guarded_read(".bale_state.json", 1, 100)
        ledger_head = guarded_read("reports/control_center/action_ledger.md", 1, 1)
        ledger_total = int(ledger_head.get("total_lines", 0))
        ledger_start = max(1, ledger_total - 59)
        ledger_tail = guarded_read(
            "reports/control_center/action_ledger.md", ledger_start, ledger_total or None
        )
        scheduled = guarded_status("bale_chat.yml", event="schedule")

        def parse_json_result(result, label):
            try:
                return json.loads(result.get("content", ""))
            except (TypeError, ValueError):
                raise RuntimeError(label + "_JSON_INVALID")

        health = parse_json_result(health_raw, "HEALTH_STATE")
        gateway = parse_json_result(gateway_raw, "BALE_STATE")
        ledger_ids = re.findall(r"ACT-[A-Z0-9-]+", ledger_tail.get("content", ""))
        latest_ledger_id = ledger_ids[-1] if ledger_ids else "not_found"

        workflow_text = source_reads[".github/workflows/bale_chat.yml"].get("content", "")
        health_step = workflow_text.find("Run central repository health monitor")
        gateway_step = workflow_text.find("Process authorized Bale commands")
        health_segment = (
            workflow_text[health_step:gateway_step]
            if health_step >= 0 and gateway_step > health_step else ""
        )
        fail_closed = bool(health_segment) and "continue-on-error: true" not in health_segment
        recent_schedule = scheduled.get("recent_runs") or []
        latest_schedule = recent_schedule[0] if recent_schedule else {}

        fingerprints = [
            {
                "path": path,
                "characters": len(project_documents[path]),
                "sha256": hashlib.sha256(project_documents[path].encode("utf-8")).hexdigest(),
            }
            for path in REQUIRED_PROJECT_DOCUMENTS
        ]
        result = {
            "mode": "deterministic_read_only_audit",
            "project_document_fingerprints": fingerprints,
            "source_files_read": [
                {
                    "path": path,
                    "total_lines": data.get("total_lines"),
                    "total_characters": data.get("total_characters"),
                }
                for path, data in source_reads.items()
            ],
            "health_monitor": {
                "status": health.get("status"),
                "problems": health.get("problems"),
                "checked_at_utc": health.get("checked_at_utc"),
            },
            "bale_gateway_state": {
                "update_id": gateway.get("update_id"),
                "message_id": gateway.get("message_id"),
                "status": gateway.get("status"),
                "offset": gateway.get("offset"),
            },
            "latest_scheduled_bale_run": {
                "run_id": latest_schedule.get("id"),
                "event": latest_schedule.get("event"),
                "status": latest_schedule.get("status"),
                "conclusion": latest_schedule.get("conclusion"),
                "created_at": latest_schedule.get("created_at"),
                "workflow_status": scheduled.get("status"),
                "jobs": scheduled.get("jobs", []),
            },
            "health_monitor_fail_closed_order": fail_closed,
            "latest_action_ledger_id": latest_ledger_id,
            "ledger_lines": ledger_total,
            "safety": "read_only_github_get_no_tool_execution_no_dispatch_no_paper_no_live_orders",
        }

        answer = (
            "گزارش حسابرسی فقط‌خواندنی به‌صورت قطعی و بدون فراخوانی مدل/ابزار تولید شد.\n\n"
            + "- پنج سند مرجع: هر پنج سند خوانده و SHA-256 آنها ثبت شد.\n"
            + f"- Health Monitor: status={result['health_monitor']['status']}؛ "
              f"problems={result['health_monitor']['problems']}؛ "
              f"checked_at={result['health_monitor']['checked_at_utc']}\n"
            + f"- Bale Gateway: update_id={result['bale_gateway_state']['update_id']}؛ "
              f"message_id={result['bale_gateway_state']['message_id']}؛ "
              f"status={result['bale_gateway_state']['status']}؛ "
              f"offset={result['bale_gateway_state']['offset']}\n"
            + f"- آخرین اجرای زمان‌بندی‌شده Bale: run_id={latest_schedule.get('id')}؛ "
              f"conclusion={latest_schedule.get('conclusion')}؛ "
              f"created_at={latest_schedule.get('created_at')}\n"
            + f"- ترتیب fail-closed در Workflow سلامت پیش از Gateway: "
              f"{'PASS' if fail_closed else 'NOT_VERIFIED'}\n"
            + f"- آخرین شناسه دفتر اقدامات پیش از این گزارش: {latest_ledger_id}\n"
            + "- هیچ ابزار معاملاتی اجرا، هیچ Workflow dispatch و هیچ PAPER/سفارش انجام نشد."
        )
        finish_action(
            action_id,
            "PASSED_WITH_EVIDENCE",
            "حسابرسی read-only با GitHub GET تکمیل شد؛ پنج سند، Health Monitor، Gateway، schedule و ledger خوانده شدند.",
            "گزارش مرکز فرماندهی؛ شناسه دفتر پیش از اقدام: " + latest_ledger_id,
        )
        return answer, [result]
    except Exception as exc:
        finish_action(action_id, "FAILED", "حسابرسی read-only ناموفق: " + str(exc), "GitHub read-only audit")
        raise


def run_explicit_sequence(task):
    # Read all five documents before interpreting or executing deterministic requests.
    read_required_project_documents()
    audit_sequence = run_read_only_audit_sequence(task)
    if audit_sequence is not None:
        return audit_sequence
    lower=task.lower()
    provider_named = any(name in lower for name in ("groq", "nabeghe", "z.ai", "zhipu"))
    diagnostic_intent = (("تشخیصی" in lower and ("مدل" in lower or "provider" in lower)) or
                         ("اتصال" in lower and provider_named) or "diagnose providers" in lower)
    if diagnostic_intent:
        read_required_project_documents()
        action_id = begin_action("central_manager", "diagnose_providers",
            "بررسی مستقیم سلامت ارائه‌دهندگان و مسیر fallback طبق درخواست مالک.",
            "درخواست تشخیصی مالک؛ بدون dispatch و بدون معامله", "Groq/Nabeghe/Z.ai")
        try:
            read_required_project_documents()
            result = diagnose_providers()
            finish_action(action_id, "PASSED_WITH_EVIDENCE", "بررسی تشخیصی انجام شد؛ جزئیات در گزارش همین درخواست.", "گزارش تشخیصی بدون secret")
            return ("آزمایش تشخیصی مستقیم مدل‌ها و مسیرهای جایگزینی انجام شد. در آزمون مسیر جایگزینی، قطعی موقت مدل بالادستی شبیه‌سازی شده و API مدل مقصد به‌صورت زنده فراخوانی شده است.", result)
        except Exception as exc:
            finish_action(action_id, "FAILED", "بررسی تشخیصی ناموفق: " + str(exc), "گزارش خطا")
            raise
    paper_intent = any(x in lower for x in ("چرخه کامل پژوهش", "شبیه‌سازی paper", "چرخه paper", "paper replay", "paper research")) and any(x in lower for x in ("اجرا", "شروع", "dispatch"))
    if paper_intent:
        try:
            read_required_project_documents()
            dispatch = execute_tool("dispatch_approved_test", json.dumps({"workflow":"automated_regime_paper.yml"}))
            answer = "درخواست اجرای چرخه PAPER روی main به GitHub ارسال شد. پذیرش dispatch به معنی موفقیت نیست؛ نتیجه پس از پایان Actions قابل تأیید است. هیچ سفارش واقعی ثبت نمی‌شود."
            results = [{"tool":"dispatch_approved_test","status":"accepted","dispatch":dispatch}]
        except Exception as exc:
            answer = "چرخه PAPER آغاز نشد: " + str(exc)
            results = [{"tool":"dispatch_approved_test","status":"failed","error":str(exc)}]
        for wf in ("automated_regime_paper.yml", "bale_chat.yml"):
            try:
                read_required_project_documents()
                status = execute_tool("get_workflow_status", json.dumps({"workflow":wf}))
                results.append({"tool":"get_workflow_status","result":status})
            except Exception as exc:
                results.append({"tool":"get_workflow_status","workflow":wf,"error":str(exc)})
        return answer, results
    return None

def save_report(args,project,task,answer,results):
    read_required_project_documents()
    action_id = begin_action("central_manager", "save_manager_report",
        "ذخیره نتیجه درخواست و خروجی ابزارها برای امکان بررسی مالک.",
        "درخواست مالک؛ فقط گزارش داخلی، بدون تغییر مسیر معاملاتی", "reports/control_center")
    try:
        stamp=dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        read_required_project_documents()
        REPORTS.mkdir(parents=True,exist_ok=True)
        path=REPORTS/f"{stamp}_{args.project}.md"
        report="# گزارش مرکز فرماندهی\n\n"+f"- زمان UTC: {stamp}\n- پروژه: {project['display_name']}\n\n## درخواست\n\n"+task+"\n\n## نتیجه\n\n"+answer+"\n\n## داده ابزارها\n\n"+json.dumps(results,ensure_ascii=False,indent=2)+"\n\n## محدودیت‌ها\n\n- معاملات فقط Paper؛ سفارش واقعی ممنوع.\n- اجرای shell آزاد ممنوع.\n- تغییرات حساس نیازمند تأیید مالک‌اند.\n"
        path.write_text(report,encoding="utf-8")
        read_back = path.read_text(encoding="utf-8")
        if read_back != report:
            raise RuntimeError("REPORT_READBACK_MISMATCH")
        report_sha256 = hashlib.sha256(read_back.encode("utf-8")).hexdigest()
        finish_action(
            action_id, "PASSED_WITH_EVIDENCE",
            "گزارش درخواست ذخیره و read-back شد؛ chars=" + str(len(read_back)) + "; sha256=" + report_sha256,
            str(path.relative_to(ROOT)),
        )
        print("REPORT_PATH="+str(path.relative_to(ROOT)))
        print("REPORT_CHARS="+str(len(read_back)))
        print("REPORT_SHA256="+report_sha256)
        print(report)
        return 0
    except Exception as exc:
        finish_action(action_id, "FAILED", "ذخیره گزارش ناموفق: " + str(exc), "گزارش خطا")
        raise
