import os, json, urllib.request, urllib.error, subprocess, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.project_control import read_required_project_documents

# Mandatory anti-forgetting gate: stop before any provider or GitHub API request.
read_required_project_documents(ROOT)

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


def ask(prompt):
    models = ["openai/gpt-oss-120b", "llama-3.3-70b-versatile"]
    errors = []
    for model in models:
        req = urllib.request.Request(
            "https://api.groq.com/openai/v1/chat/completions",
            data=json.dumps({
                "model": model,
                "messages": [
                    {"role": "system", "content": "Expert repo maintainer. Reply concisely in Persian."},
                    {"role": "user", "content": prompt}
                ],
                "temperature": 0.2
            }).encode(),
            headers={
                "Authorization": "Bearer " + KEY,
                "Content-Type": "application/json",
                "Accept": "application/json",
                "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
            },
            method="POST"
        )
        try:
            with urllib.request.urlopen(req, timeout=60) as response:
                return json.loads(response.read().decode())["choices"][0]["message"]["content"]
        except urllib.error.HTTPError as error:
            body = error.read().decode("utf-8", errors="ignore")
            safe_body = (body[:3000] or str(error.reason)).replace(KEY, "[REDACTED]")
            detail = "HTTP " + str(error.code) + " on " + model + ": " + safe_body
            print(detail)
            if error.code in (401, 429):
                raise RuntimeError("Groq authentication/rate limit stop; no fallback attempted: " + detail)
            errors.append(detail)
        except Exception as error:
            detail = "Error on " + model + ": " + str(error)
            print(detail)
            errors.append(detail)

    raise RuntimeError("Groq failed after all configured models: " + " | ".join(errors))


if EV == "pull_request":
    pr = ev.get("pull_request", {})
    number = pr.get("number")
    base = pr.get("base", {}).get("sha")
    head = pr.get("head", {}).get("sha")
    title = pr.get("title", "")
    try:
        diff = subprocess.check_output(
            ["git", "diff", base + "..." + head],
            text=True, errors="ignore"
        )[:12000]
    except Exception as error:
        diff = "Diff unavailable: " + str(error)
    result = ask(
        "PR: " + title + "\n\nDiff:\n" + diff +
        "\n\nReview for bugs, security, and missing tests. Reply in concise Persian bullets. "
        "Do not claim tests were run unless the diff provides evidence."
    )
    gh("POST", "repos/" + REPO + "/issues/" + str(number) + "/comments",
       {"body": "## AI Review (Groq)\n\n" + result})
    print(result)

elif EV == "issues":
    issue = ev.get("issue", {})
    number = issue.get("number")
    result = ask(
        "Issue: " + issue.get("title", "") + "\n\n" +
        (issue.get("body") or "")[:4000] +
        "\n\nTriage: summary, category, priority, missing information, and suggested next step. Persian."
    )
    gh("POST", "repos/" + REPO + "/issues/" + str(number) + "/comments",
       {"body": "## AI Triage (Groq)\n\n" + result})
    print(result)

elif EV == "workflow_dispatch":
    log = subprocess.check_output(["git", "log", "-n", "5", "--oneline"], text=True)
    print("=== Manual Test ===")
    print(ask(
        "Recent commits:\n" + log +
        "\n\nGive a short repository status summary and three prioritized suggestions in Persian."
    ))

elif EV == "schedule":
    try:
        log = subprocess.check_output(
            ["git", "log", "--since=24 hours ago", "--oneline"], text=True
        )
    except Exception:
        log = "(no commits found in the last 24 hours)"
    print("=== Daily Report ===")
    print(ask(
        "Daily report for " + REPO + ":\n" + log[:3000] +
        "\n\nGive a brief summary and three prioritized actions in Persian."
    ))
else:
    print("Unsupported event: " + str(EV))
