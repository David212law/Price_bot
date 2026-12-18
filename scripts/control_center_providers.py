#!/usr/bin/env python3
"""Provider transport and fallback policy for the Price_bot control center.

The module owns HTTP request construction, safe diagnostics and provider
fallback policy. bind() accepts the coordinator's current dependency surface
so existing callers and monkeypatch-based contract tests remain compatible.
"""
from __future__ import annotations

import json
import os
import re
import time
import urllib.error
import urllib.request

API_URL = "https://api.groq.com/openai/v1/chat/completions"
MAX_PROVIDER_REQUEST_BYTES = 64_000
_RUNTIME = {}


def bind(runtime):
    """Bind the coordinator's current constants and patchable dependencies."""
    _RUNTIME.clear()
    for name in (
        "API_URL", "MAX_PROVIDER_REQUEST_BYTES", "_provider_completion",
        "_is_fallback_eligible_provider_error", "call_zhipu",
    ):
        if name in runtime:
            _RUNTIME[name] = runtime[name]


def _dependency(name, default):
    return _RUNTIME.get(name, default)


def _is_temporary_provider_error(error):
    reason = str(error)
    return any(marker in reason for marker in (
        "_TEMPORARY_HTTP_", "_NETWORK_ERROR", "_EMPTY_RESPONSE",
        "_EMPTY_CONTENT_RESPONSE",
    ))


def _safe_provider_diagnostic_token(value, default="none"):
    """Keep provider metadata compact and redact credential-like values."""
    raw = str(value or "")
    if re.search(
        r"(?:sk|gsk|ghp|github_pat|xox[baprs]?)[-_][A-Za-z0-9_-]{8,}|bearer\s+\S+|api[_-]?key",
        raw,
        flags=re.IGNORECASE,
    ):
        return "redacted"
    token = re.sub(r"[^A-Za-z0-9_.:-]", "_", raw)[:80]
    return token or default


def _provider_error_hint(message):
    """Classify a provider message without returning or storing its contents."""
    lowered = str(message or "").lower()
    if "tool choice" in lowered or "tool_choice" in lowered:
        return "tool_choice_conflict"
    if "tool_calls" in lowered or "tool call" in lowered:
        return "tool_call_schema"
    if "context length" in lowered or "maximum context" in lowered:
        return "context_length"
    if "token" in lowered and ("limit" in lowered or "maximum" in lowered):
        return "token_limit"
    if "model" in lowered and any(word in lowered for word in ("not found", "unsupported", "invalid")):
        return "model_parameter"
    if "json" in lowered or "schema" in lowered or "messages" in lowered:
        return "request_schema"
    return "unspecified"


def _safe_provider_http_error_details(exc, payload, payload_bytes):
    """Return allowlisted diagnostics only; never return raw provider body or request text."""
    raw_body = b""
    try:
        raw_body = exc.read(16_384)
    except Exception:
        pass
    error = {}
    try:
        parsed = json.loads(raw_body.decode("utf-8", errors="replace"))
        candidate = parsed.get("error", {}) if isinstance(parsed, dict) else {}
        if isinstance(candidate, dict):
            error = candidate
    except (ValueError, TypeError):
        pass

    headers = getattr(exc, "headers", None)
    request_id = None
    if headers is not None:
        request_id = headers.get("x-request-id") or headers.get("request-id")
    messages = payload.get("messages") or []
    last_role = messages[-1].get("role", "unknown") if messages and isinstance(messages[-1], dict) else "unknown"
    has_assistant_tool_calls = any(
        isinstance(item, dict) and item.get("role") == "assistant" and bool(item.get("tool_calls"))
        for item in messages
    )
    stage = "after_tool_result" if last_role == "tool" else (
        "after_tool_call" if has_assistant_tool_calls else "initial_or_non_tool_followup"
    )
    details = {
        "request_id": _safe_provider_diagnostic_token(request_id),
        "error_type": _safe_provider_diagnostic_token(error.get("type")),
        "error_code": _safe_provider_diagnostic_token(error.get("code")),
        "error_param": _safe_provider_diagnostic_token(error.get("param")),
        "hint": _provider_error_hint(error.get("message")),
        "stage": stage,
        "payload_bytes": int(payload_bytes),
        "message_count": len(messages),
        "tool_count": len(payload.get("tools") or []),
        "last_role": _safe_provider_diagnostic_token(last_role),
        "assistant_tool_calls": str(bool(has_assistant_tool_calls)).lower(),
        "tool_choice": _safe_provider_diagnostic_token(payload.get("tool_choice")),
        "model": _safe_provider_diagnostic_token(payload.get("model")),
    }
    return " ".join(f"{key}={value}" for key, value in details.items())


def _safe_empty_response_details(choice, message, usage):
    """Expose only bounded response metadata; never expose reasoning or message text."""
    content = message.get("content")
    reasoning = message.get("reasoning") or message.get("reasoning_content")
    refusal = message.get("refusal")
    tool_calls = message.get("tool_calls") or []
    details = {
        "finish_reason": _safe_provider_diagnostic_token(choice.get("finish_reason")),
        "choice_index": _safe_provider_diagnostic_token(choice.get("index")),
        "message_keys": ",".join(sorted(
            _safe_provider_diagnostic_token(key) for key in message.keys()
        ))[:240] or "none",
        "content_type": _safe_provider_diagnostic_token(type(content).__name__),
        "content_chars": len(content) if isinstance(content, str) else 0,
        "reasoning_present": str(bool(reasoning)).lower(),
        "reasoning_chars": len(reasoning) if isinstance(reasoning, str) else 0,
        "refusal_present": str(bool(refusal)).lower(),
        "tool_call_count": len(tool_calls),
        "prompt_tokens": _safe_provider_diagnostic_token((usage or {}).get("prompt_tokens")),
        "completion_tokens": _safe_provider_diagnostic_token((usage or {}).get("completion_tokens")),
        "total_tokens": _safe_provider_diagnostic_token((usage or {}).get("total_tokens")),
    }
    return " ".join(f"{key}={value}" for key, value in details.items())


def _provider_completion(api_url, provider, model, api_key, messages, tools=None, extra_payload=None):
    payload = {"model": model, "temperature": 0.1, "max_tokens": 450, "messages": messages}
    if extra_payload:
        payload.update(extra_payload)
    if tools:
        payload["tools"] = tools
        payload["tool_choice"] = "auto"
    encoded_payload = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    request_limit = _dependency("MAX_PROVIDER_REQUEST_BYTES", MAX_PROVIDER_REQUEST_BYTES)
    if len(encoded_payload) > request_limit:
        raise RuntimeError(
            f"{provider}_REQUEST_TOO_LARGE_{len(encoded_payload)}_BYTES_LIMIT_{request_limit}"
        )
    req = urllib.request.Request(
        api_url, data=encoded_payload,
        headers={"Authorization": "Bearer " + api_key, "Content-Type": "application/json",
                 "User-Agent": "PriceBot-ControlCenter/0.3"}, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=75) as response:
            result = json.loads(response.read().decode())
    except urllib.error.HTTPError as exc:
        # Provider bodies are parsed only for allowlisted metadata; raw text is never surfaced.
        if exc.code == 429 or exc.code >= 500:
            raise RuntimeError(f"{provider}_TEMPORARY_HTTP_{exc.code}") from None
        details = _safe_provider_http_error_details(exc, payload, len(encoded_payload))
        raise RuntimeError(f"{provider}_HTTP_{exc.code} [{details}]") from None
    except (urllib.error.URLError, TimeoutError):
        raise RuntimeError(f"{provider}_NETWORK_ERROR") from None
    choices = result.get("choices") or []
    if not choices or not isinstance(choices[0].get("message"), dict):
        raise RuntimeError(f"{provider}_EMPTY_RESPONSE")
    message = choices[0]["message"]
    if not (message.get("tool_calls") or []):
        content = message.get("content")
        if not isinstance(content, str) or not content.strip():
            details = _safe_empty_response_details(
                choices[0], message, result.get("usage") or {}
            )
            raise RuntimeError(f"{provider}_EMPTY_CONTENT_RESPONSE [{details}]")
    message["_provider"] = provider
    return message


READ_ONLY_TOOL_NAMES = frozenset({
    "search_repository",
    "read_repo_file",
    "get_workflow_status",
})


def _is_read_only_tool_schema(tools):
    """Allow schema-error failover only when every advertised tool is read-only."""
    if not isinstance(tools, list) or not tools:
        return False
    for tool in tools:
        if not isinstance(tool, dict) or tool.get("type") != "function":
            return False
        function = tool.get("function")
        if not isinstance(function, dict) or function.get("name") not in READ_ONLY_TOOL_NAMES:
            return False
    return True


def _is_fallback_eligible_provider_error(error, tools=None):
    """Retry transient/tool-choice errors; schema errors only for initial read-only tool requests."""
    reason = str(error)
    transient = any(marker in reason for marker in
                    ("_TEMPORARY_HTTP_", "_NETWORK_ERROR", "_EMPTY_RESPONSE", "_EMPTY_CONTENT_RESPONSE"))
    tool_choice_incompatibility = (
        "_HTTP_400" in reason and "hint=tool_choice_conflict" in reason
    )
    initial_read_only_schema_error = (
        "_HTTP_400" in reason
        and "hint=tool_call_schema" in reason
        and "stage=initial_or_non_tool_followup" in reason
        and _is_read_only_tool_schema(tools)
    )
    return transient or tool_choice_incompatibility or initial_read_only_schema_error


def call_zhipu(messages, tools=None):
    """Call Z.ai as the final configured fallback; retry HTTP 429 at most twice."""
    api_key = os.environ.get("ZHIPU_API_KEY", "").strip()
    if not api_key:
        raise RuntimeError("zhipu_NOT_CONFIGURED")
    model = os.environ.get("ZHIPU_MODEL", "glm-4.7-flash").strip() or "glm-4.7-flash"
    base_url = os.environ.get("ZHIPU_BASE_URL", "https://api.z.ai/api/paas/v4").rstrip("/")
    completion = _dependency("_provider_completion", _provider_completion)
    for attempt in range(3):
        try:
            return completion(
                base_url + "/chat/completions", "zhipu", model, api_key, messages, tools,
                extra_payload={"thinking": {"type": "disabled"}}
            )
        except RuntimeError as exc:
            if "zhipu_TEMPORARY_HTTP_429" not in str(exc) or attempt == 2:
                raise
            time.sleep(2 * (attempt + 1))


def call_groq(model, api_key, messages, tools=None):
    """Provider order: Groq primary, Nabeghe fallback, then Z.ai fallback."""
    completion = _dependency("_provider_completion", _provider_completion)
    eligible = _dependency("_is_fallback_eligible_provider_error", _is_fallback_eligible_provider_error)
    zai_call = _dependency("call_zhipu", call_zhipu)
    api_url = _dependency("API_URL", API_URL)
    try:
        return completion(api_url, "groq", model, api_key, messages, tools)
    except RuntimeError as primary_error:
        if not eligible(primary_error, tools):
            raise
        failures = [f"Groq unavailable ({primary_error})"]

        fallback_key = os.environ.get("NABEGHE_API_KEY", "").strip()
        if fallback_key:
            fallback_model = os.environ.get("NABEGHE_MODEL", "nabeghe/free").strip() or "nabeghe/free"
            fallback_url = os.environ.get("NABEGHE_BASE_URL", "https://nabegheapi.ir/v1").rstrip("/")
            try:
                return completion(
                    fallback_url + "/chat/completions", "nabeghe", fallback_model,
                    fallback_key, messages, tools)
            except RuntimeError as fallback_error:
                failures.append(f"Nabeghe unavailable ({fallback_error})")

        zai_key = os.environ.get("ZHIPU_API_KEY", "").strip()
        if zai_key:
            try:
                return zai_call(messages, tools)
            except RuntimeError as zai_error:
                failures.append(f"Z.ai unavailable ({zai_error})")

        if len(failures) == 1:
            raise
        raise RuntimeError("; ".join(failures)) from None
