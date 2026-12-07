"""Read-only access to the research strategy catalog. Does not execute strategies."""
import json
from pathlib import Path

_DIR = Path(__file__).resolve().parent

def load_catalog():
    return json.loads((_DIR / "catalog.json").read_text(encoding="utf-8"))

def list_strategies(family=None):
    items = load_catalog()["strategies"]
    return [x for x in items if family is None or x["family"] == family]

def find_strategy(name):
    name = name.lower()
    return [x for x in load_catalog()["strategies"]
            if name in x["name"].lower()
            or any(name in q.lower() for q in x["qualified_names"])]

def list_families():
    return load_catalog()["families"]
