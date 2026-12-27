import json
import math
from pathlib import Path
from collections import Counter

import pandas as pd
import vectorbt as vbt
import backtrader as bt

ROOT = Path("recovered_data")
WALLEX = Path("recovered_data/wallex")
REQUIRED = ("t", "o", "h", "l", "c", "v")

class SmokeStrategy(bt.Strategy):
    pass

def load_candles(path):
    raw = json.loads(path.read_text())
    rows = raw if isinstance(raw, list) else raw.get("candles", [])
    if not rows:
        raise ValueError("No candle rows")

    df = pd.DataFrame(rows)
    if not set(REQUIRED).issubset(df.columns):
        raise ValueError("Candle schema mismatch")

    for key in REQUIRED:
        df[key] = pd.to_numeric(df[key], errors="coerce")

    valid_num = df[list(REQUIRED)].notna().all(axis=1)
    valid_num &= pd.Series(
        __import__("numpy").isfinite(df[list(REQUIRED)].to_numpy()).all(axis=1),
        index=df.index
    )
    df = df.loc[valid_num].copy()

    bad = (
        (df["o"] <= 0) | (df["h"] <= 0) |
        (df["l"] <= 0) | (df["c"] <= 0) |
        (df["h"] < df[["o", "l", "c"]].max(axis=1)) |
        (df["l"] > df[["o", "h", "c"]].min(axis=1)) |
        (df["l"] > df["h"]) | (df["v"] < 0)
    )
    rejected = int((~valid_num).sum()) + int(bad.sum())
    df = df.loc[~bad].copy()

    unit = "ms" if df["t"].abs().median() > 1e12 else "s"
    df["datetime"] = pd.to_datetime(df["t"], unit=unit, utc=True)
    duplicates = int(df["datetime"].duplicated().sum())
    df = df.drop_duplicates("datetime").sort_values("datetime")
    df = df.set_index("datetime")

    diffs = df.index.to_series().diff().dropna().dt.total_seconds()
    interval = int(Counter(diffs).most_common(1)[0][0]) if len(diffs) else 0
    gaps = sum(max(0, round(x / interval) - 1)
               for x in diffs if interval and x > interval * 1.5)

    df = df.rename(columns={
        "o": "open", "h": "high", "l": "low",
        "c": "close", "v": "volume"
    })
    return df, rejected, duplicates, interval, gaps

def main():
    files = []
    for path in sorted(WALLEX.rglob("*.json")):
        df, rejected, duplicates, interval, gaps = load_candles(path)
        files.append((path, df, rejected, duplicates, interval, gaps))

    for exchange in ("aster", "hyperliquid", "kucoin"):
        for path in sorted((ROOT / exchange).glob("*.json")):
            if "funding" in path.name.lower():
                continue
            df, rejected, duplicates, interval, gaps = load_candles(path)
            files.append((path, df, rejected, duplicates, interval, gaps))

    print("FILES:", len(files))
    print("FILE | ROWS | REJECTED | DUPLICATES | INTERVAL | GAPS")
    for path, df, rejected, duplicates, interval, gaps in files:
        label = {3600:"1h", 14400:"4h", 86400:"1d"}.get(interval, str(interval)+"s")
        print(f"{path.name} | {len(df)} | {rejected} | {duplicates} | {label} | {gaps}")

    print("\nENGINE TESTS")
    passed = 0
    for path, df, rejected, duplicates, interval, gaps in files:
        if len(df) < 30:
            print(path.name, "| SKIP: insufficient valid rows")
            continue

        close = df["close"].astype(float)
        result = float(vbt.Portfolio.from_holding(
            close, init_cash=1000
        ).total_return())
        if not math.isfinite(result):
            raise RuntimeError(f"VectorBT invalid result: {path}")

        feed = df[["open", "high", "low", "close", "volume"]].copy()
        feed.index = feed.index.tz_convert(None)
        cerebro = bt.Cerebro()
        cerebro.adddata(bt.feeds.PandasData(dataname=feed))
        cerebro.addstrategy(SmokeStrategy)
        cerebro.run()

        print(path.name, "| VectorBT OK | Backtrader OK")
        passed += 1

    print("\nENGINE TESTS PASSED:", passed)
    print("RESULT: ALL TESTED FILES PASSED")

if __name__ == "__main__":
    main()
