#!/usr/bin/env python3
"""Isolated smoke test for Nabeghe's OpenAI-compatible API.

Never prints the API key or raw provider responses.
"""
from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.request

BASE_URL = "https://nabegheapi.ir/v1"
MODEL = os.environ.get("NABEGHE_MODEL", "nabeghe/free")
API_KEY = os.environ.get("NABEGHE_API_KEY", "").strip()


def request(path: str, payload: dict | None = None):
    data = None if payload is None else json.dumps(payload).encode("utf-8")
    headers = {"Accept": "application/json", "Authorization": f"Bearer {API_KEY}"}
    if data is not None:
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(BASE_URL + path, data=data, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=35) as response:
            raw = response.read()
            return response.status, json.loads(raw.decode("utf-8"))
    except urllib.error.HTTPError as exc:
        # Do not print response bodies: provider errors may echo request metadata.
        raise RuntimeError(f"HTTP_{exc.code} from Nabeghe endpoint {path}") from None
    except (urllib.error.URLError, TimeoutError):
        raise RuntimeError(f"NETWORK_ERROR contacting Nabeghe endpoint {path}") from None
    except (UnicodeDecodeError, json.JSONDecodeError):
        raise RuntimeError(f"INVALID_JSON from Nabeghe endpoint {path}") from None


def main() -> int:
    if not API_KEY:
        print("FAIL: GitHub Actions secret NABEGHE_API_KEY is not configured.")
        return 2

    try:
        status, catalog = request("/models")
        models = catalog.get("data", []) if isinstance(catalog, dict) else []
        ids = [str(item.get("id", "")) for item in models if isinstance(item, dict)]
        print(f"PASS models endpoint: HTTP {status}; listed_models={len(ids)}")
        if ids:
            print("Model group/alias advertised:", MODEL in ids)
        else:
            print("WARN: model catalog returned no data entries")

        status, basic = request("/chat/completions", {
            "model": MODEL,
            "messages": [{"role": "user", "content": "Reply with exactly: NABEGHE_API_OK"}],
            "temperature": 0,
            "max_tokens": 64,
        })
        choices = basic.get("choices", [])
        message = choices[0].get("message", {}) if choices else {}
        answer = message.get("content") or ""
        usage = basic.get("usage") or {}
        if not answer:
            raise RuntimeError("EMPTY_TEXT_RESPONSE")
        print(f"PASS text completion: HTTP {status}; response_chars={len(answer)}; "
              f"prompt_tokens={usage.get('prompt_tokens', 'n/a')}; "
              f"completion_tokens={usage.get('completion_tokens', 'n/a')}")

        status, tool_result = request("/chat/completions", {
            "model": MODEL,
            "messages": [
                {"role": "user", "content": "Call the function record_test_result exactly once with status set to passed."}
            ],
            "tools": [{
                "type": "function",
                "function": {
                    "name": "record_test_result",
                    "description": "Record the result of this API compatibility test.",
                    "parameters": {
                        "type": "object",
                        "properties": {"status": {"type": "string", "enum": ["passed"]}},
                        "required": ["status"],
                        "additionalProperties": False,
                    },
                },
            }],
            "tool_choice": "required",
            "temperature": 0,
            "max_tokens": 128,
        })
        tool_choices = tool_result.get("choices", [])
        tool_message = tool_choices[0].get("message", {}) if tool_choices else {}
        calls = tool_message.get("tool_calls") or []
        if not calls:
            raise RuntimeError("TOOL_CALL_NOT_RETURNED")
        function_name = calls[0].get("function", {}).get("name", "")
        if function_name != "record_test_result":
            raise RuntimeError("UNEXPECTED_TOOL_NAME")
        print(f"PASS tool calling: HTTP {status}; tool={function_name}; calls={len(calls)}")
        print("RESULT: PASS — Nabeghe endpoint, text completion, and tool calling are working.")
        return 0
    except RuntimeError as exc:
        print(f"FAIL: {exc}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
