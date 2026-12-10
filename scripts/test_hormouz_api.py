#!/usr/bin/env python3
"""Safe smoke test for the Hormouz OpenAI-compatible API. Never prints secrets or response bodies."""
import json, os, sys, urllib.error, urllib.request

BASE = os.environ.get("HORMOUZ_BASE_URL", "https://api.hormouz.net/v1").rstrip("/")
KEY = os.environ.get("HORMOUS_API_KEY", "").strip()

def request(path, payload=None):
    data = None if payload is None else json.dumps(payload).encode()
    req = urllib.request.Request(
        BASE + path, data=data,
        headers={"Authorization": "Bearer " + KEY, "Content-Type": "application/json",
                 "Accept": "application/json", "User-Agent": "PriceBot-Hormouz-Smoke/1.0"},
        method="GET" if payload is None else "POST")
    try:
        with urllib.request.urlopen(req, timeout=30) as res:
            raw = res.read()
            try: body = json.loads(raw.decode())
            except Exception: body = {}
            return res.status, body, None
    except urllib.error.HTTPError as e:
        # Do not print provider response bodies; they may echo sensitive data.
        return e.code, {}, "http_error"
    except (urllib.error.URLError, TimeoutError):
        return 0, {}, "network_error"

def main():
    if not KEY:
        print("RESULT=FAIL")
        print("CHECK=secret_presence")
        print("DETAIL=HORMOUS_API_KEY is not available to this workflow.")
        return 2

    status, body, err = request("/models")
    print(f"CHECK=models_http_status={status}")
    if status != 200:
        detail = "authentication_or_access" if status in (401, 403) else "payment_or_quota" if status in (402, 429) else err or "endpoint_error"
        print(f"DETAIL={detail}")
        print("RESULT=FAIL")
        return 1

    models = body.get("data") or body.get("models") or []
    model_id = next((x.get("id") for x in models if isinstance(x, dict) and x.get("id")), None)
    print(f"CHECK=models_listed={len(models)}")
    if not model_id:
        print("DETAIL=models_endpoint_returned_no_usable_model_id")
        print("RESULT=FAIL")
        return 1

    status, completion, err = request("/chat/completions", {
        "model": model_id,
        "messages": [{"role": "user", "content": "Reply with OK."}],
        "max_tokens": 5,
        "temperature": 0
    })
    print(f"CHECK=completion_http_status={status}")
    if status != 200:
        detail = "authentication_or_access" if status in (401, 403) else "payment_or_quota" if status in (402, 429) else err or "completion_error"
        print(f"DETAIL={detail}")
        print("RESULT=FAIL")
        return 1

    choices = completion.get("choices") or []
    content = ""
    if choices and isinstance(choices[0], dict):
        content = (choices[0].get("message") or {}).get("content") or ""
    if not content:
        print("DETAIL=empty_completion")
        print("RESULT=FAIL")
        return 1
    print("CHECK=completion_response=nonempty")
    print("RESULT=PASS")
    return 0

if __name__ == "__main__":
    sys.exit(main())
