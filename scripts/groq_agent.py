import os, json, re, urllib.request, urllib.error, subprocess

KEY = os.environ.get("GROQ_API_KEY")
GH = os.environ.get("GITHUB_TOKEN")
EV = os.environ.get("GITHUB_EVENT_NAME")
REPO = os.environ.get("GITHUB_REPOSITORY")

if not KEY:
    print("ERROR: GROQ_API_KEY secret missing")
    raise SystemExit(1)

ep = os.environ.get("GITHUB_EVENT_PATH")
ev = {}
if ep and os.path.exists(ep):
    with open(ep, encoding="utf-8") as f:
        ev = json.load(f)

def gh(method, path, body=None):
    url = "https://api.github.com/" + path
    data = json.dumps(body).encode() if body else None
    req = urllib.request.Request(url, data=data, method=method, headers={
        "Authorization": "Bearer " + GH,
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "Content-Type": "application/json",
        "User-Agent": "PriceBot-AI"
    })
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode())

def _safe_diagnostic(value):
    text = str(value)
    for secret in (KEY, GH):
        if secret:
            text = text.replace(secret, "[REDACTED]")
    text = re.sub(r"(?i)(bearer\\s+)[A-Za-z0-9._~+/-]+", r"\\1[REDACTED]", text)
    text = re.sub(r"gsk_[A-Za-z0-9_-]+", "[REDACTED_GROQ_KEY]", text)
    return text[:500]


def _http_error_summary(model, exc):
    headers = getattr(exc, "headers", None) or {}
    request_id = headers.get("x-request-id") or headers.get("x-groq-request-id")
    retry_after = headers.get("retry-after")
    body_bytes = b""
    try:
        body_bytes = exc.read(4096)
        payload = json.loads(body_bytes.decode("utf-8", errors="replace"))
    except Exception:
        payload = {}

    details = []
    error = payload.get("error") if isinstance(payload, dict) else None
    if isinstance(error, dict):
        for key in ("message", "type", "code"):
            value = error.get(key)
            if value is not None:
                details.append(key + "=" + _safe_diagnostic(value))
    elif isinstance(error, str):
        details.append("error=" + _safe_diagnostic(error))

    parts = ["model=" + model, "HTTP " + str(exc.code)]
    if getattr(exc, "reason", None):
        parts.append("reason=" + _safe_diagnostic(exc.reason))
    if request_id:
        parts.append("request_id=" + _safe_diagnostic(request_id))
    if retry_after:
        parts.append("retry_after=" + _safe_diagnostic(retry_after))
    if details:
        parts.extend(details)
    else:
        parts.append("response_body_bytes=" + str(len(body_bytes)) + "; body_not_logged")
    return "; ".join(parts)


def ask(prompt):
    models = ["openai/gpt-oss-120b", "llama-3.3-70b-versatile"]
    errors = []
    for m in models:
        req = urllib.request.Request(
            "https://api.groq.com/openai/v1/chat/completions",
            data=json.dumps({
                "model": m,
                "messages": [
                    {"role": "system", "content": "Expert repo maintainer. Reply concisely in Persian."},
                    {"role": "user", "content": prompt}
                ],
                "temperature": 0.2
            }).encode(),
            headers={
                "Authorization": "Bearer " + KEY,
                "Content-Type": "application/json"
            },
            method="POST"
        )
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.loads(r.read().decode())["choices"][0]["message"]["content"]
        except urllib.error.HTTPError as e:
            errors.append(_http_error_summary(m, e))
        except urllib.error.URLError as e:
            errors.append("model=" + m + "; network_error=" + type(e.reason).__name__ + ": " + _safe_diagnostic(e.reason))
        except TimeoutError as e:
            errors.append("model=" + m + "; timeout=" + _safe_diagnostic(e))
        except Exception as e:
            errors.append("model=" + m + "; unexpected_error=" + type(e).__name__ + ": " + _safe_diagnostic(e))
    raise RuntimeError("Groq failed: " + " | ".join(errors))

if EV == "pull_request":
    pr = ev.get("pull_request", {})
    num = pr.get("number")
    base = pr.get("base", {}).get("sha")
    head = pr.get("head", {}).get("sha")
    title = pr.get("title", "")
    try:
        diff = subprocess.check_output(
            ["git", "diff", base + "..." + head],
            text=True, errors="ignore"
        )[:12000]
    except Exception as e:
        diff = str(e)
    txt = ask("PR: " + title + "\n\nDiff:\n" + diff + "\n\nReview for bugs, security, tests. Persian bullets.")
    gh("POST", "repos/" + REPO + "/issues/" + str(num) + "/comments", {"body": "## AI Review (Groq)\n\n" + txt})
    print(txt)

elif EV == "issues":
    iss = ev.get("issue", {})
    num = iss.get("number")
    txt = ask("Issue: " + iss.get("title", "") + "\n\n" + (iss.get("body") or "")[:4000] + "\n\nTriage: summary, category, priority, questions. Persian.")
    gh("POST", "repos/" + REPO + "/issues/" + str(num) + "/comments", {"body": "## AI Triage (Groq)\n\n" + txt})
    print(txt)

elif EV == "workflow_dispatch":
    log = subprocess.check_output(["git", "log", "-n", "5", "--oneline"], text=True)
    print("=== Manual Test ===")
    print(ask("Recent commits:\n" + log + "\n\nShort repo summary and 3 suggestions in Persian."))

elif EV == "schedule":
    try:
        log = subprocess.check_output(["git", "log", "--since=24 hours ago", "--oneline"], text=True)
    except Exception:
        log = "(none)"
    print("=== Daily Report ===")
    print(ask("Daily report for " + REPO + ":\n" + log[:3000] + "\n\nBrief summary and 3 actions in Persian."))
