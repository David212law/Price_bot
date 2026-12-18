#!/usr/bin/env python3
"""Build a bounded, auditable project brief for the Price_bot control center.

This module is deliberately side-effect free: it formats already-read and
validated documents. Network access, policy decisions and tool execution stay
in the control-center entrypoint.
"""
from __future__ import annotations

import hashlib

try:
    from scripts.project_control import REQUIRED_PROJECT_DOCUMENTS
except ModuleNotFoundError:
    from project_control import REQUIRED_PROJECT_DOCUMENTS

MAX_MODEL_PROJECT_CONTEXT_CHARS = 20_000
MODEL_PROJECT_CONTEXT_TARGET_CHARS = 18_000

def _bounded_document_excerpt(content, path, max_chars):
    """Bound a whole-document excerpt while retaining both its beginning and latest content."""
    if len(content) <= max_chars:
        return content
    lines = content.splitlines()
    marker = (
        f"\n[EXCERPT BOUNDED: {path}; full source was read and validated locally; "
        f"{len(lines)} source lines; use read_repo_file for omitted details.]\n"
    )
    available = max(0, max_chars - len(marker))
    head_size = (available * 2) // 3
    tail_size = available - head_size
    head = content[:head_size]
    tail = content[-tail_size:] if tail_size else ""
    return head + marker + tail


def _extract_project_section(content, heading, max_chars):
    """Extract a named Markdown section with an exact maximum output size."""
    lines = content.splitlines()
    heading_index = next((i for i, line in enumerate(lines) if line.strip() == heading), None)
    if heading_index is None:
        raise RuntimeError(f"Required project context section is missing: {heading}")
    level = len(heading) - len(heading.lstrip("#"))
    end_index = len(lines)
    for index in range(heading_index + 1, len(lines)):
        line = lines[index]
        if line.startswith("#"):
            candidate_level = len(line) - len(line.lstrip("#"))
            if candidate_level <= level:
                end_index = index
                break
    section = "\n".join(lines[heading_index:end_index]).strip()
    if len(section) <= max_chars:
        return section
    marker = (
        f"\n[EXCERPT BOUNDED: source section continues; fetch exact section from repository "
        f"using read_repo_file. Source lines {heading_index + 1}-{end_index}; "
        f"omitted text was not supplied to the model.]"
    )
    available = max(0, max_chars - len(marker))
    excerpt = section[:available]
    return excerpt + marker


def format_project_documents(documents):
    """Render all five complete documents without truncation for audit and compatibility."""
    return "\n\n".join(
        f"===== REQUIRED PROJECT DOCUMENT: {path} =====\n{documents[path]}"
        for path in REQUIRED_PROJECT_DOCUMENTS
    )


def format_model_project_context(documents):
    """Build a globally bounded brief after all five complete documents pass local validation."""
    core_specs = [
        ("docs/STATE.md", 4_000),
        ("docs/PLAN.md", 4_500),
        ("docs/CURRENT_TASK.md", 5_500),
    ]
    source_metadata = "\n".join(
        f"{path}: chars={len(documents[path])}; content_sha256={hashlib.sha256(documents[path].encode('utf-8')).hexdigest()}"
        for path in REQUIRED_PROJECT_DOCUMENTS
    )
    metadata_block = "===== SAFE SOURCE DOCUMENT FINGERPRINTS =====\n" + source_metadata
    sections = [
        (path, _bounded_document_excerpt(documents[path], path, limit))
        for path, limit in core_specs
    ]
    context = metadata_block + "\n\n" + "\n\n".join(
        f"===== {path} =====\n{content}" for path, content in sections
    )
    if len(context) >= MODEL_PROJECT_CONTEXT_TARGET_CHARS:
        source_sizes = ", ".join(f"{path}={len(documents[path])}" for path in REQUIRED_PROJECT_DOCUMENTS)
        raise RuntimeError(
            "Mandatory core study brief exceeds the safe model budget; "
            f"core_chars={len(context)}; target={MODEL_PROJECT_CONTEXT_TARGET_CHARS}; "
            f"hard_limit={MAX_MODEL_PROJECT_CONTEXT_CHARS}; source_doc_chars=[{source_sizes}]; "
            f"source_fingerprints=[{source_metadata}]. "
            "Full documents were read locally; manager action blocked before provider call."
        )

    selected_sections = [
        ("PROJECT_CONTROL.md", documents["PROJECT_CONTROL.md"], [
            ("## 1) مأموریت", 450),
            ("## 2) قوانین غیرقابل‌مذاکره", 450),
            ("## 3) معیارهای پذیرش چرخه نهایی", 450),
            ("## مرجع برنامه و اولویت فعلی", 450),
            ("## 9) ممیزی عامل‌ها و الزام تبعیت", 450),
        ]),
        ("PROJECT_PLAN.md", documents["PROJECT_PLAN.md"], [
            ("## 1) مأموریت پروژه", 350),
            ("## 2) اصول طراحی و تصمیم‌های قطعی", 600),
            ("## 3) اهداف کلان و معیارهای پذیرش", 2_600),
            ("## 4) نقشه راه اجرایی", 800),
            ("## 8) وضعیت‌ها و تصمیم‌های جاری", 600),
        ]),
    ]
    for path, source, headings in selected_sections:
        for heading, section_limit in headings:
            label = f"===== {path} — {heading} =====\n"
            remaining = MODEL_PROJECT_CONTEXT_TARGET_CHARS - len(context) - len(label) - 2
            if remaining < 320:
                continue
            excerpt = _extract_project_section(source, heading, min(section_limit, remaining))
            candidate = context + "\n\n" + label + excerpt
            if len(candidate) > MODEL_PROJECT_CONTEXT_TARGET_CHARS:
                raise RuntimeError(
                    "Model study brief budget accounting failed; "
                    f"brief_chars={len(candidate)}; target={MODEL_PROJECT_CONTEXT_TARGET_CHARS}; "
                    f"hard_limit={MAX_MODEL_PROJECT_CONTEXT_CHARS}. "
                    "Manager action blocked before provider call."
                )
            context = candidate

    if len(context) > MODEL_PROJECT_CONTEXT_TARGET_CHARS:
        raise RuntimeError(
            "Model study brief exceeds the reserved target; "
            f"brief_chars={len(context)}; target={MODEL_PROJECT_CONTEXT_TARGET_CHARS}; "
            f"hard_limit={MAX_MODEL_PROJECT_CONTEXT_CHARS}. "
            "Manager action blocked before provider call."
        )
    return context
