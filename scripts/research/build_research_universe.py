#!/usr/bin/env python3
"""Build an auditable inventory of every research market-data series and strategy variant.

This is an inventory/coverage gate, not a backtest. Raw data is read-only.
"""
import csv
import importlib
import json
import re
import sys
import types
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(".")
SEARCH_ROOTS = (
    ("normalized", ROOT / "recovered_data_normalized"),
    ("recovered", ROOT / "recovered_data"),
    ("legacy", ROOT / "data"),
)
OUT = ROOT / "regime-discovery-catalog"
VENUES = ("aster", "hyperliquid", "kucoin", "wallex")
TIMEFRAME_RE = re.compile(r"(?:^|[_-])(\d+)(m|h|d|w)(?:[_\-.]|$)", re.I)


def strategy_registry():
    lib = ROOT / "recovered_strategies" / "library"
    pkg = types.ModuleType("strategies")
    pkg.__path__ = []
    mod = types.ModuleType("strategies.library")
    mod.__path__ = [str(lib)]
    sys.modules["strategies"] = pkg
    sys.modules["strategies.library"] = mod
    return importlib.import_module("strategies.library.registry")


def load_json(path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        return None, repr(exc)


def as_records(obj):
    if isinstance(obj, list):
        return obj
    if isinstance(obj, dict):
        for key in ("candles", "funding", "rows", "data", "records"):
            value = obj.get(key)
            if isinstance(value, list):
                return value
    return None


def infer_kind(path, obj):
    records = as_records(obj)
    if records:
        sample = next((x for x in records if isinstance(x, dict)), None)
        if sample:
            keys = set(sample)
            if {"o", "h", "l", "c"}.issubset(keys) and ({"t"}.issubset(keys) or "time" in keys):
                return "ohlcv", records
            if ("rate" in keys or "fundingRate" in keys) and ("t" in keys or "timepoint" in keys):
                return "funding", records
    name = path.name.lower()
    if "funding" in name:
        return "funding_unparsed", records or []
    if TIMEFRAME_RE.search(path.stem):
        return "ohlcv_unparsed", records or []
    return "aggregate_or_unknown", records or []


def timeframe(path):
    # Folder metadata wins over a misleading filename (Wallex legacy files
    # include one hourly series stored under a 1h folder with a _4h suffix).
    for part in reversed(path.parts[:-1]):
        if re.fullmatch(r"\d+(?:m|h|d|w)", part, re.I):
            return part.lower()
    m = TIMEFRAME_RE.search(path.stem)
    return (m.group(1) + m.group(2).lower()) if m else "unknown"


def venue_for(path, root_name):
    parts = [x.lower() for x in path.parts]
    for venue in VENUES:
        if venue in parts:
            return venue
    if "wallex" in path.name.lower():
        return "wallex"
    return "unknown"


def inspect_records(kind, records):
    ts = []
    invalid = 0
    if kind == "ohlcv":
        seen = set()
        units = set()
        for row in records:
            try:
                t = int(row.get("t", row.get("time")))
                units.add("seconds" if t < 100000000000 else "milliseconds")
                t = t * 1000 if t < 100000000000 else t
                o, h, l, c = [float(row[k]) for k in ("o", "h", "l", "c")]
                v = float(row.get("v", 0))
                if t <= 0 or min(o, h, l, c) <= 0 or v < 0 or h < max(o, l, c) or l > min(o, h, c):
                    invalid += 1
                    continue
                ts.append(t)
                seen.add(t)
            except Exception:
                invalid += 1
        duplicates = len(ts) - len(set(ts))
        ordered = sorted(set(ts))
        gaps = sum(1 for a, b in zip(ordered, ordered[1:]) if b <= a)
        intervals = [b-a for a, b in zip(ordered, ordered[1:]) if b > a]
        interval = sorted(intervals)[len(intervals)//2] if intervals else None
        return {"rows": len(records), "valid_rows": len(ts), "invalid_rows": invalid,
                "duplicates": duplicates, "start": ordered[0] if ordered else None,
                "end": ordered[-1] if ordered else None, "non_increasing_gaps": gaps,
                "timestamp_unit": next(iter(units)) if len(units) == 1 else ("mixed" if units else None),
                "observed_interval_ms": interval}
    if kind == "funding":
        units = set()
        for row in records:
            try:
                t = int(row.get("t", row.get("timepoint", row.get("time"))))
                units.add("seconds" if t < 100000000000 else "milliseconds")
                t = t * 1000 if t < 100000000000 else t
                rate = float(row.get("rate", row.get("fundingRate")))
                if t <= 0:
                    invalid += 1
                else:
                    ts.append(t)
            except Exception:
                invalid += 1
        ordered = sorted(set(ts))
        intervals = [b-a for a, b in zip(ordered, ordered[1:]) if b > a]
        interval = sorted(intervals)[len(intervals)//2] if intervals else None
        return {"rows": len(records), "valid_rows": len(ts), "invalid_rows": invalid,
                "duplicates": len(ts) - len(set(ts)), "start": ordered[0] if ordered else None,
                "end": ordered[-1] if ordered else None, "non_increasing_gaps": 0,
                "timestamp_unit": next(iter(units)) if len(units) == 1 else ("mixed" if units else None),
                "observed_interval_ms": interval}
    return {"rows": len(records), "valid_rows": None, "invalid_rows": None,
            "duplicates": None, "start": None, "end": None, "non_increasing_gaps": None,
            "timestamp_unit": None, "observed_interval_ms": None}



def inspect_daily_close(values):
    valid = []
    invalid = 0
    for day, value in values.items():
        try:
            from datetime import date
            date.fromisoformat(str(day))
            price = float(value)
            if price <= 0:
                invalid += 1
            else:
                valid.append((str(day), price))
        except Exception:
            invalid += 1
    valid.sort()
    flat = sum(1 for a, b in zip(valid, valid[1:]) if a[1] == b[1])
    return {"rows": len(values), "valid_rows": len(valid), "invalid_rows": invalid,
            "duplicates": 0, "start": valid[0][0] if valid else None,
            "end": valid[-1][0] if valid else None, "flat_close_steps": flat,
            "timestamp_unit": "date", "observed_interval_ms": 86400000}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    series = []
    scanned = 0
    for source, base in SEARCH_ROOTS:
        if not base.exists():
            continue
        for path in sorted(base.rglob("*.json")):
            if source == "legacy" and not re.search(r"wallex.*all|crypto_5y", path.name, re.I):
                continue
            scanned += 1
            obj = load_json(path)
            error = None
            if isinstance(obj, tuple):
                obj, error = None, obj[1]
            rel = str(path)
            if source == "legacy" and path.name.lower() in (
                "wallex_tmn_all.json", "wallex_usdt_all.json", "crypto_5y_usd.json"
            ) and isinstance(obj, dict):
                # Aggregate daily sources are symbol -> {YYYY-MM-DD: close}.
                # Preserve them as close-only series; never fabricate OHLCV/volume.
                is_wallex = path.name.lower().startswith("wallex_")
                for symbol, values in obj.items():
                    if not isinstance(values, dict):
                        continue
                    meta = inspect_daily_close(values)
                    series.append({
                        "source": source, "path": rel,
                        "venue": "wallex" if is_wallex else "reference",
                        "symbol_file": str(symbol), "timeframe": "1d", "kind": "daily_close",
                        "read_error": "", **meta,
                    })
                continue
            kind, records = infer_kind(path, obj) if obj is not None else ("json_error", [])
            meta = inspect_records(kind, records)
            series.append({
                "source": source, "path": rel, "venue": venue_for(path, source),
                "symbol_file": path.stem, "timeframe": timeframe(path), "kind": kind,
                "read_error": error or "", **meta,
            })

    reg = strategy_registry()
    candle = getattr(reg, "CANDLE_STRATEGIES", {})
    funding = getattr(reg, "FUNDING_STRATS", {})
    variants = []
    for kind, strategies in (("candle", candle), ("funding", funding)):
        for name, (_, grid) in strategies.items():
            try:
                combos = reg.expand_param_grid(grid)
            except Exception as exc:
                variants.append({"kind": kind, "strategy": name, "variants": 0,
                                 "status": "GRID_ERROR", "error": repr(exc)})
                continue
            variants.append({"kind": kind, "strategy": name, "variants": len(combos),
                             "status": "OK", "error": ""})

    with (OUT / "series.csv").open("w", newline="", encoding="utf-8") as f:
        fields = sorted({key for row in series for key in row}) if series else ["source", "path", "venue", "symbol_file", "timeframe", "kind"]
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(series)
    with (OUT / "strategy_variants.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["kind", "strategy", "variants", "status", "error"])
        w.writeheader()
        w.writerows(variants)

    by_source_kind = Counter((x["source"], x["kind"]) for x in series)
    by_venue_tf = Counter((x["venue"], x["timeframe"], x["kind"]) for x in series)
    summary = {
        "scanned_json_files": scanned,
        "series_records": len(series),
        "wallex_daily_close_symbols": sum(1 for x in series if x["venue"] == "wallex" and x["kind"] == "daily_close"),
        "reference_daily_close_symbols": sum(1 for x in series if x["venue"] == "reference" and x["kind"] == "daily_close"),
        "series_by_source_and_kind": {f"{a}:{b}": n for (a, b), n in sorted(by_source_kind.items())},
        "series_by_venue_timeframe_kind": {f"{a}:{b}:{c}": n for (a, b, c), n in sorted(by_venue_tf.items())},
        "candle_strategy_count": len(candle),
        "funding_strategy_count": len(funding),
        "candle_variant_count": sum(x["variants"] for x in variants if x["kind"] == "candle" and x["status"] == "OK"),
        "funding_variant_count": sum(x["variants"] for x in variants if x["kind"] == "funding" and x["status"] == "OK"),
        "strategy_grid_errors": [x for x in variants if x["status"] != "OK"],
        "unparsed_or_unknown": [x["path"] for x in series if x["kind"] in ("aggregate_or_unknown", "ohlcv_unparsed", "funding_unparsed", "json_error")],
        "raw_data_modified": False,
        "note": "Catalog only. Unknown/aggregate files require source-specific parsers before they can be used as candle or funding series.",
    }
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(json.dumps(summary, indent=2))
    if summary["candle_strategy_count"] == 0:
        raise SystemExit("strategy registry did not load")
    if summary["strategy_grid_errors"]:
        raise SystemExit("one or more strategy parameter grids failed to expand")


if __name__ == "__main__":
    main()
