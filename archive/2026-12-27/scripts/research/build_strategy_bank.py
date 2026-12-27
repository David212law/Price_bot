
import ast, hashlib, json, re, subprocess, sys
from pathlib import Path
from collections import Counter, defaultdict

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "research/strategy_bank"
SKIP = {".git", ".venv", "venv", "__pycache__", "node_modules",
        ".pytest_cache", ".mypy_cache", "site-packages"}
WRAPPER = re.compile(
    r"^(build|load|save|run|get|list|calc|make|_make|generate|"
    r"analyze|test|rank|select|describe|validate|check|export|"
    r"import|parse|format|merge|combine|register|discover|"
    r"update|delete|remove|create|main|cli|setup|install)_?"
)
STRATEGY = re.compile(r"^(strat_|strategy_|alpha_|signal_)|^(m\d+_|a\d+_)")
DATA_WORDS = {
    "candles", "ohlcv", "close", "open", "high", "low",
    "prices", "returns", "volume", "df"
}

def sha(data):
    return hashlib.sha256(data).hexdigest()

def classify(node, name):
    if WRAPPER.match(name.lower()):
        return "tool_or_helper"
    if STRATEGY.match(name.lower()):
        return "strategy_candidate"
    args = node.args.args
    first = args[0].arg.lower() if args else ""
    if first in DATA_WORDS:
        names = {x.id.lower() for x in ast.walk(node) if isinstance(x, ast.Name)}
        if names & DATA_WORDS:
            return "strategy_candidate"
    return "tool_or_helper"

def extract(source, path, source_type, blob=None):
    raw = source.encode("utf-8", "replace")
    file_hash = sha(raw)
    try:
        tree = ast.parse(source)
    except Exception as e:
        return [], [{
            "path": path, "source_type": source_type,
            "blob": blob, "error": str(e)[:300],
            "file_hash": file_hash
        }]
    found = []
    def walk(body, parents=()):
        for node in body:
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                qname = ".".join((*parents, node.name))
                try:
                    segment = ast.get_source_segment(source, node) or ""
                except Exception:
                    segment = ""
                normalized = ast.dump(node, include_attributes=False)
                found.append({
                    "name": node.name,
                    "qualified_name": qname,
                    "kind": classify(node, node.name),
                    "ast_hash": sha(normalized.encode()),
                    "code_hash": sha(segment.encode()),
                    "file_hash": file_hash,
                    "path": path,
                    "source_type": source_type,
                    "blob": blob,
                    "line_start": getattr(node, "lineno", None),
                    "line_end": getattr(node, "end_lineno", None),
                    "arguments": [a.arg for a in node.args.args],
                    "nested": bool(parents)
                })
                walk(node.body, (*parents, node.name))
            elif isinstance(node, ast.ClassDef):
                walk(node.body, (*parents, node.name))
    walk(tree.body)
    return found, []

def main():
    if (OUT / "manifest.json").exists() or (OUT / "catalog.json").exists():
        print("STOP: خروجی بانک از قبل وجود دارد؛ بازنویسی انجام نشد.")
        return 2

    current, errors = [], []
    excluded = SKIP | {"strategy_bank"}
    for p in ROOT.rglob("*.py"):
        rel = p.relative_to(ROOT)
        if any(part in excluded for part in rel.parts):
            continue
        try:
            src = p.read_text(encoding="utf-8", errors="replace")
            items, errs = extract(src, rel.as_posix(), "working_tree")
            current.extend(items)
            errors.extend(errs)
        except Exception as e:
            errors.append({"path": rel.as_posix(), "error": str(e)[:300]})

    # تاریخچه Git: همه نسخه‌های یکتای فایل‌های Python در تمام refها
    historical, hist_errors = [], []
    try:
        listing = subprocess.check_output(
            ["git", "rev-list", "--objects", "--all"],
            cwd=ROOT, stderr=subprocess.DEVNULL
        ).decode("utf-8", "replace").splitlines()

        objects = {}
        for line in listing:
            parts = line.split(" ", 1)
            if len(parts) != 2 or not parts[1].endswith(".py"):
                continue
            oid, path = parts
            objects.setdefault(oid, set()).add(path)

        proc = subprocess.Popen(
            ["git", "cat-file", "--batch"], cwd=ROOT,
            stdin=subprocess.PIPE, stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL
        )
        for oid, paths in objects.items():
            try:
                proc.stdin.write((oid + "\n").encode())
                proc.stdin.flush()
                header = proc.stdout.readline().decode().strip().split()
                if len(header) < 3 or header[1] != "blob":
                    continue
                size = int(header[2])
                data = proc.stdout.read(size)
                proc.stdout.read(1)  # newline
                src = data.decode("utf-8", "replace")
                for path in sorted(paths):
                    items, errs = extract(src, path, "git_history", oid)
                    historical.extend(items)
                    hist_errors.extend(errs)
            except Exception as e:
                hist_errors.append({"blob": oid, "error": str(e)[:200]})
        proc.stdin.close()
        proc.wait()
    except Exception as e:
        hist_errors.append({"error": "git history scan: " + str(e)[:300]})

    # گروه‌بندی بر اساس AST؛ نسخه‌های هم‌کد یکی می‌شوند اما منابع حفظ می‌شوند.
    groups = {}
    helpers = {}
    for item in current + historical:
        target = groups if item["kind"] == "strategy_candidate" else helpers
        key = item["ast_hash"]
        if key not in target:
            target[key] = {
                "id": key[:16],
                "name": item["name"],
                "qualified_names": [],
                "family": "unclassified",
                "ast_hash": key,
                "versions": [],
                "sources": []
            }
        rec = target[key]
        if item["qualified_name"] not in rec["qualified_names"]:
            rec["qualified_names"].append(item["qualified_name"])
        version_key = (item["code_hash"], item["file_hash"])
        if not any((v["code_hash"], v["file_hash"]) == version_key
                   for v in rec["versions"]):
            rec["versions"].append({
                "code_hash": item["code_hash"],
                "file_hash": item["file_hash"],
                "source_type": item["source_type"]
            })
        source = {
            "path": item["path"],
            "source_type": item["source_type"],
            "blob": item["blob"],
            "line_start": item["line_start"],
            "line_end": item["line_end"],
            "qualified_name": item["qualified_name"],
            "nested": item["nested"]
        }
        if source not in rec["sources"]:
            rec["sources"].append(source)

    def family(name):
        n = name.lower()
        rules = [
            ("mean_reversion", ("mean", "reversion", "zscore", "connors")),
            ("momentum", ("momentum", "macd", "roc", "rsi")),
            ("trend", ("trend", "sma", "ema", "moving_average")),
            ("breakout", ("breakout", "channel", "donchian", "nr_")),
            ("volatility", ("bollinger", "keltner", "volatility", "atr")),
            ("volume", ("volume", "obv", "vwap")),
            ("funding", ("funding", "basis", "carry")),
            ("arbitrage", ("pairs", "arbitrage", "spread")),
            ("hybrid", ("hybrid", "combo", "ensemble"))
        ]
        for label, words in rules:
            if any(w in n for w in words):
                return label
        return "unclassified"

    candidates = list(groups.values())
    helper_list = list(helpers.values())
    for x in candidates:
        x["family"] = family(x["name"])
        x["sources"].sort(key=lambda s: (s["source_type"], s["path"]))
    for x in helper_list:
        x["sources"].sort(key=lambda s: (s["source_type"], s["path"]))

    candidates.sort(key=lambda x: (x["family"], x["name"], x["id"]))
    helper_list.sort(key=lambda x: (x["name"], x["id"]))

    manifest = {
        "schema_version": 1,
        "purpose": "Research-only strategy inventory; no execution or production integration",
        "branch": subprocess.getoutput("git branch --show-current"),
        "head": subprocess.getoutput("git rev-parse --short HEAD"),
        "counts": {
            "working_tree_functions": len(current),
            "historical_functions": len(historical),
            "unique_strategy_candidates": len(candidates),
            "unique_helpers": len(helper_list),
            "historical_unique_blobs_scanned": len(objects) if "objects" in locals() else 0,
            "parse_errors": len(errors) + len(hist_errors)
        },
        "candidates": candidates,
        "helpers": helper_list,
        "parse_errors": errors + hist_errors
    }
    catalog = {
        "schema_version": 1,
        "strategies": candidates,
        "helpers": helper_list,
        "families": dict(Counter(x["family"] for x in candidates))
    }
    (OUT / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    (OUT / "catalog.json").write_text(
        json.dumps(catalog, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    print("BANK BUILD COMPLETE")
    for k, v in manifest["counts"].items():
        print(f"{k}: {v}")
    print("FAMILIES:", json.dumps(catalog["families"], ensure_ascii=False))
    print("OUTPUT:", OUT.relative_to(ROOT))
    return 0

if __name__ == "__main__":
    sys.exit(main())
