import os, json, urllib.request, subprocess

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
    err = ""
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
        except Exception as e:
            err = str(e)
    raise RuntimeError("Groq failed: " + err)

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
