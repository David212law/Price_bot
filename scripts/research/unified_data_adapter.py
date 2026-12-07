"""Read-only unified adapter for existing research datasets."""
import json
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parents[2]

SCAN_DIRS = [
    ROOT / "data",
    ROOT / "exchanges",
    ROOT / "archive/2026-11-06/important/baseline_data",
    ROOT / "archive/2026-11-06/research/economic/returns",
    ROOT / "archive/2026-11-28/experiments/research_lab/logs/profiles/returns_matrices",
]

def classify(obj, path=""):
    if isinstance(obj, list) and obj and isinstance(obj[0], dict):
        keys = {str(k).lower() for k in obj[0]}
        if {"t", "o", "h", "l", "c"}.issubset(keys):
            return "ohlcv" if "v" in keys else "ohlc"

    if isinstance(obj, dict) and obj:
        keys = {str(k).lower() for k in obj}
        if {"t", "o", "h", "l", "c"}.issubset(keys):
            return "ohlc"

        values = list(obj.values())
        if all(isinstance(v, (int, float)) for v in values):
            if "return" in path.lower() or "returns" in path.lower():
                return "strategy_returns"
            if "baseline_data" in path.lower():
                return "baseline_series"
            return "numeric_timeseries"

        if all(isinstance(v, dict) for v in values[:20]):
            return "symbol_timeseries"

    return "unknown"

def inspect_file(path):
    try:
        with path.open(encoding="utf-8") as f:
            obj = json.load(f)
        return classify(obj, str(path)), obj
    except Exception:
        return "invalid_or_unsupported", None

def main():
    counts = Counter()
    samples = {}
    total = 0

    for folder in SCAN_DIRS:
        if not folder.exists():
            continue

        for path in folder.rglob("*.json"):
            total += 1
            kind, obj = inspect_file(path)
            counts[kind] += 1

            if kind not in samples:
                samples[kind] = {
                    "file": str(path.relative_to(ROOT)),
                    "records": len(obj) if isinstance(obj, (dict, list)) else 0
                }

    print("READ-ONLY DATA AUDIT")
    print("Files inspected:", total)
    print("\nCLASSIFICATION:")
    for kind, count in counts.most_common():
        print(f"{kind}: {count}")

    print("\nSAMPLES:")
    for kind, sample in samples.items():
        print(f"{kind}: {sample['file']} ({sample['records']} records)")

    print("\nOriginal data files were not modified.")

if __name__ == "__main__":
    main()
