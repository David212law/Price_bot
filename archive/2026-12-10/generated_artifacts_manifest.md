# Generated research artifacts archived from the active tree

**Source commit:** `436ec89aac4e5bee58e423ff786cd23c45029bf3`  
**Archived on:** 2026-12-10  
**Policy:** generated outputs are not source-of-truth; source scripts and market/strategy inputs remain tracked. Original Git blobs are preserved in repository history at the source commit above and can be retrieved by their blob IDs.

| Original path | Bytes | Git blob SHA | Action |
|---|---:|---|---|
| `research/exports/strategy_trades_20261204T175857Z/trades_normalized.csv` | 5362618 | `cdbad42da00675d94bc6f75dc892840d164a1fca` | removed from active tree; preserved in Git history |
| `research/exports/strategy_trades_20261204T175857Z/trades_raw.jsonl` | 7867770 | `1d7d3eecf8f0a3055fae7130c5d8fa0d956fbec0` | removed from active tree; preserved in Git history |
| `research/exports/wallex_tmn_strategy_trades_20261204T180727Z/trades_normalized.csv` | 21414210 | `c9d8cb00f5360fcde4c1ce49221cd9f72512d9c4` | removed from active tree; preserved in Git history |
| `research/exports/wallex_tmn_strategy_trades_20261204T180727Z/trades_raw.jsonl` | 24380143 | `40afca54d38fc536d367369502fceab388d2030f` | removed from active tree; preserved in Git history |
| `research/exports/wallex_usdt_strategy_trades_20261204T182718Z/trades_normalized.csv` | 38651770 | `c263f47d1a602c901e86fa1e998baa3aa638cee0` | removed from active tree; preserved in Git history |
| `research/exports/wallex_usdt_strategy_trades_20261204T182718Z/trades_raw.jsonl` | 43280795 | `a04d07fbe4d916003483cd3bae653d6cf8d40dbe` | removed from active tree; preserved in Git history |
| `research/strategy_bank/manifest.json` | 7736872 | `53ccd144cc98e52e993265c3cb2f7eeb11e56099` | removed from active tree; preserved in Git history |
| `research/strategy_bank/catalog.json` | 7734598 | `6dbad7218ff3733e53bb78209284b6d77362c2fb` | removed from active tree; preserved in Git history |

**Regeneration**
- Trade export CSVs: run the relevant `scripts/research/export_*.py` exporter after installing its workflow dependencies.
- Strategy-bank catalog: run `python scripts/research/build_strategy_bank.py`.
- Export files are ignored by Git under `research/exports/`; use workflow artifacts for temporary analysis instead of committing generated bulk data.

**Why these files were pruned**
- The six trade CSV/JSONL files were reproducible generated outputs; normalized CSVs contained raw JSON payloads while separate raw JSONL files repeated the same records.
- `manifest.json` and `catalog.json` are generated research indexes, not runtime dependencies of the core PAPER engine.
- Original strategy sources, market candles, funding histories, compact export summaries, and all historical Git objects are retained.
