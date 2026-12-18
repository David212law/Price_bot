#!/usr/bin/env python3
"""Allowlisted GitHub repository adapter for the Price_bot control center.

Only the coordinator's explicit read/search/status/test/PAPER allowlists are
accepted. This module never reads secrets or offers arbitrary shell/write APIs.
"""
from __future__ import annotations

import base64
import json
import os
import pathlib
import re
import time
import urllib.error
import urllib.parse
import urllib.request

REPO = os.environ.get("GITHUB_REPOSITORY", "David212law/Price_bot")
APPROVED_WORKFLOWS = {"control_center_tests.yml", "automated_regime_paper.yml"}
MONITORED_WORKFLOWS = APPROVED_WORKFLOWS | {"bale_chat.yml"}
_RUNTIME = {}


def bind(runtime):
    """Bind the coordinator's current allowlists and patchable GitHub request."""
    _RUNTIME.clear()
    for name in ("REPO", "APPROVED_WORKFLOWS", "MONITORED_WORKFLOWS", "github_request"):
        if name in runtime:
            _RUNTIME[name] = runtime[name]


def _dependency(name, default):
    return _RUNTIME.get(name, default)


def github_request(path, method="GET", body=None):
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    if not token: raise RuntimeError("GITHUB_TOKEN is unavailable; repository tools are disabled.")
    repo = _dependency("REPO", REPO)
    data = None if body is None else json.dumps(body).encode()
    req = urllib.request.Request("https://api.github.com/repos/" + repo + "/" + path.lstrip("/"), data=data,
        headers={"Authorization": "Bearer " + token, "Accept": "application/vnd.github+json",
                 "X-GitHub-Api-Version": "2022-11-28", "Content-Type": "application/json"},
        method=method)
    attempts = 3 if method == "GET" else 1
    for attempt in range(attempts):
        try:
            with urllib.request.urlopen(req, timeout=25) as response:
                raw = response.read()
                return json.loads(raw.decode()) if raw else {"status": response.status}
        except urllib.error.HTTPError as exc:
            limited = exc.code == 429
            retry_after = exc.headers.get("Retry-After") if exc.headers else None
            if exc.code == 403:
                detail = exc.read().decode("utf-8", errors="replace").lower()
                limited = "rate limit" in detail or "secondary rate" in detail
            if not limited or method != "GET" or attempt + 1 >= attempts: raise
            delay = None
            if retry_after:
                try: delay = float(retry_after)
                except ValueError: delay = None
            if delay is None and exc.headers:
                reset = exc.headers.get("X-RateLimit-Reset")
                try: delay = max(1.0, float(reset) - time.time()) if reset else None
                except ValueError: delay = None
            if delay is None: delay = 2 ** (attempt + 1)
            if delay > 8:
                raise RuntimeError(f"GitHub API rate limit; retry window is {int(delay)}s, beyond the safe wait budget.") from exc
            time.sleep(max(1.0, delay))

def read_repo_file(path, start_line=1, end_line=None):
    """Read a bounded, 1-based line range; callers can page without silent truncation."""
    path = str(path).strip()
    if not path or path.startswith("/") or ".." in pathlib.PurePosixPath(path).parts:
        raise ValueError("Invalid repository-relative path.")
    start_line = int(start_line or 1)
    if start_line < 1: raise ValueError("start_line must be >= 1.")
    if end_line is not None:
        end_line = int(end_line)
        if end_line < start_line: raise ValueError("end_line must be >= start_line.")
    request = _dependency("github_request", github_request)
    item = request("contents/" + urllib.parse.quote(path, safe="/") + "?ref=main")
    if item.get("type") != "file": raise ValueError("Requested path is not a file.")
    content = base64.b64decode(item.get("content", "")).decode("utf-8", errors="replace")
    lines = content.splitlines()
    total = len(lines)
    stop = min(end_line if end_line is not None else start_line + 199, start_line + 199, total)
    selected = lines[start_line - 1:stop] if start_line <= total else []
    return {"path": path, "content": "\n".join(selected), "start_line": start_line,
            "end_line": start_line + len(selected) - 1 if selected else start_line - 1,
            "total_lines": total, "total_characters": len(content),
            "has_more": stop < total, "next_start_line": stop + 1 if stop < total else None,
            "truncated": stop < total}

def _is_rate_limited(exc):
    if exc.code == 429: return True
    if exc.code == 403:
        detail = exc.read().decode("utf-8", errors="replace").lower()
        return "rate limit" in detail or "secondary rate" in detail
    return False

def search_repository(query):
    query = str(query).strip()[:160]
    if not query: raise ValueError("Search query is empty.")
    repo = _dependency("REPO", REPO)
    request = _dependency("github_request", github_request)
    q = urllib.parse.quote(query + " repo:" + repo)
    req = urllib.request.Request("https://api.github.com/search/code?q=" + q,
        headers={"Authorization": "Bearer " + os.environ.get("GITHUB_TOKEN", ""),
                 "Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28"})
    try:
        with urllib.request.urlopen(req, timeout=25) as response:
            data = json.loads(response.read().decode())
        return [{"path": x.get("path"), "url": x.get("html_url")} for x in data.get("items", [])[:8]]
    except urllib.error.HTTPError as exc:
        if not _is_rate_limited(exc): raise
        tree = request("git/trees/main?recursive=1")
        terms = [part.lower() for part in re.split(r"[^a-zA-Z0-9_.-]+", query) if part]
        matches = []
        for item in tree.get("tree", []):
            path = item.get("path", "")
            if item.get("type") == "blob" and all(term in path.lower() for term in terms):
                matches.append({"path": path, "url": f"https://github.com/{repo}/blob/main/{path}"})
                if len(matches) >= 8: break
        return {"matches": matches, "fallback": "repository_tree",
                "tree_truncated": bool(tree.get("truncated")), "search_api_limited": True}

def dispatch_approved_test(workflow):
    """Dispatch only allowlisted diagnostics, unit tests, shadow benchmarks or PAPER research."""
    workflow = str(workflow).strip()
    approved = _dependency("APPROVED_WORKFLOWS", APPROVED_WORKFLOWS)
    request = _dependency("github_request", github_request)
    if workflow not in approved:
        raise ValueError("Workflow is not in the approved safe/PAPER allowlist.")
    result = request("actions/workflows/" + workflow + "/dispatches", method="POST", body={"ref": "main"})
    return {"workflow": workflow, "dispatch": "accepted", "ref": "main", "response": result}


def get_workflow_status(workflow, event=None):
    """Read recent run metadata and latest job outcomes for an allowlisted workflow."""
    workflow = str(workflow).strip()
    monitored = _dependency("MONITORED_WORKFLOWS", MONITORED_WORKFLOWS)
    request = _dependency("github_request", github_request)
    if workflow not in monitored:
        raise ValueError("Workflow is not in the monitored workflow allowlist.")
    if event is not None and event not in {"schedule", "workflow_dispatch", "push"}:
        raise ValueError("Workflow event filter is not allowed.")
    query = "branch=main&per_page=3"
    if event is not None:
        query += "&event=" + urllib.parse.quote(str(event), safe="")
    data = request("actions/workflows/" + workflow + "/runs?" + query)
    runs = data.get("workflow_runs", [])
    recent = [{
        "id": row.get("id"), "event": row.get("event"),
        "status": row.get("status"), "conclusion": row.get("conclusion"),
        "created_at": row.get("created_at"), "run_attempt": row.get("run_attempt"),
        "url": row.get("html_url")
    } for row in runs]
    if not runs:
        return {"workflow": workflow, "status": "no_runs", "recent_runs": []}
    latest = runs[0]
    jobs_data = request("actions/runs/" + str(latest["id"]) + "/jobs?per_page=20")
    jobs = [{
        "name": job.get("name"), "status": job.get("status"),
        "conclusion": job.get("conclusion")
    } for job in jobs_data.get("jobs", [])]
    return {
        "workflow": workflow, "status": latest.get("status"),
        "conclusion": latest.get("conclusion"), "latest_run_id": latest.get("id"),
        "event": latest.get("event"), "created_at": latest.get("created_at"),
        "url": latest.get("html_url"), "jobs": jobs,
        "workflow_level_failure_or_no_jobs": latest.get("conclusion") == "failure" and not jobs,
        "recent_runs": recent
    }
