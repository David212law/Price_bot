#!/usr/bin/env python3
"""Safe Hormouz Chat Completions smoke test. Never prints secrets or response bodies."""
import json
import os
import sys
import urllib.error
import urllib.request

BASE = os.environ.get("HORMOUZ_BASE_URL", "https://api.hormouz.net/v1").rstrip("/")
KEY = os.environ.get("HORMOUS_API_KEY", "").strip()
MODEL = "openai/gpt-6.1-sol"


def main():
    if not KEY:
        print("RESULT=FAIL")
        print("CHECK=secret_presence")
        print("DETAIL=HORMOUS_API_KEY is not available to this workflow.")
        return 2

    payload = {
        "model": MODEL,
        "messages": [{"role": "user", "content": "Reply with OK."}],
        "max_tokens": 5,
        "temperature": 0,
    }
    req = urllib.request.Request(
        BASE + "/chat/completions",
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": "Bearer " + KEY,
            "Content-Type": "application/json",
            "Accept": "application/json",
            "User-Agent": "PriceBot-Hormouz-Smoke/1.1",
        },
        method="POST",
    )

    try:
        with urllib.request.urlopen(req, timeout=45) as response:
            status = response.status
            raw = response.read()
    except urllib.error.HTTPError as error:
        status = error.code
        raw = b""
    except (urllib.error.URLError, TimeoutError):
        print("CHECK=completion_http_status=0")
        print("DETAIL=network_error")
        print("RESULT=FAIL")
        return 1

    print(f"CHECK=completion_http_status={status}")
    if status != 200:
        detail = (
            "authentication_or_access" if status in (401, 403)
            else "payment_or_quota" if status in (402, 429)
            else "endpoint_or_provider_error"
        )
        print(f"DETAIL={detail}")
        print("RESULT=FAIL")
        return 1

    try:
        body = json.loads(raw.decode("utf-8"))
        choices = body.get("choices") or []
        message = choices[0].get("message") or {} if choices else {}
        content = message.get("content")
        if isinstance(content, list):
            content = " ".join(
                item.get("text", "") for item in content if isinstance(item, dict)
            )
    except (UnicodeDecodeError, json.JSONDecodeError, AttributeError, TypeError):
        content = ""

    if not content:
        print("DETAIL=empty_or_unreadable_completion")
        print("RESULT=FAIL")
        return 1

    print("CHECK=model=" + MODEL)
    print("CHECK=completion_response=nonempty")
    print("RESULT=PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
