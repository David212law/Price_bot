#!/usr/bin/env python3
"""Minimal, secret-safe Z.ai API smoke test."""
import json
import os
import sys
import urllib.error
import urllib.request

BASE_URL = "https://api.z.ai/api/paas/v4"
MODEL = "glm-4.7-flash"

def fail(category, status=None, code=None):
    parts = [f"RESULT=FAIL", f"CATEGORY={category}"]
    if status is not None:
        parts.append(f"HTTP_STATUS={status}")
    if code is not None:
        parts.append(f"API_CODE={code}")
    print(" ".join(parts))
    raise SystemExit(1)

key = os.environ.get("ZHIPU_API_KEY", "").strip()
if not key:
    fail("SECRET_MISSING")

payload = {
    "model": MODEL,
    "messages": [{"role": "user", "content": "Reply with exactly: OK"}],
    "max_tokens": 64,
    # GLM-4.7 thinks by default; disable it for this tiny smoke-test reply.
    "thinking": {"type": "disabled"},
    "stream": False,
}
request = urllib.request.Request(
    BASE_URL + "/chat/completions",
    data=json.dumps(payload).encode("utf-8"),
    headers={
        "Authorization": "Bearer " + key,
        "Content-Type": "application/json",
        "Accept": "application/json",
    },
    method="POST",
)
try:
    with urllib.request.urlopen(request, timeout=30) as response:
        status = response.status
        body = json.loads(response.read().decode("utf-8"))
except urllib.error.HTTPError as exc:
    raw = exc.read().decode("utf-8", errors="replace")
    code = None
    try:
        data = json.loads(raw)
        err = data.get("error", data)
        if isinstance(err, dict):
            code = err.get("code") or err.get("type")
    except Exception:
        pass
    if exc.code in (401, 403):
        fail("AUTH_OR_PERMISSION", exc.code, code)
    if exc.code in (402, 429):
        fail("BALANCE_QUOTA_OR_RATE_LIMIT", exc.code, code)
    if exc.code == 400:
        fail("MODEL_OR_REQUEST_REJECTED", exc.code, code)
    fail("HTTP_ERROR", exc.code, code)
except Exception as exc:
    # Print exception class only; never expose request headers or key.
    fail("NETWORK_OR_RESPONSE_ERROR_" + type(exc).__name__)

choices = body.get("choices") or []
content = ""
if choices and isinstance(choices[0], dict):
    message = choices[0].get("message") or {}
    content = message.get("content") or ""
if not isinstance(content, str) or not content.strip():
    fail("EMPTY_COMPLETION", status)
print(f"HTTP_STATUS={status}")
print(f"MODEL={MODEL}")
print("COMPLETION=NON_EMPTY")
print("RESULT=PASS")
