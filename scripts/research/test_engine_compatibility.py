import json
import math
from pathlib import Path

import pandas as pd
import vectorbt as vbt
import backtrader as bt

ROOT = Path("recovered_data")
EXCHANGES = ("aster", "hyperliquid", "kucoin")
REQUIRED = ("t", "o", "h", "l", "c", "v")

class SmokeStrategy(bt.Strategy):
    pass

def load_candles(path):
    raw = json.loads(path.read_text())
    rows = raw if isinstance(raw, list) else raw.get("candles", [])
    if not rows or not isinstance(rows[0], dict):
        raise ValueError("No candle rows")

    df = pd.DataFrame(rows)
    if not set(REQUIRED).issubset(df.columns):
        raise ValueError("Candle schema mismatch")

    for key in REQUIRED:
        df[key] = pd.to_numeric(df[key], errors="coerce")

    df = df.dropna(subset=list(REQUIRED)).copy()
    bad = (
        (df["h"] < df[["o", "l", "c"]].max(axis=1)) |
        (df["l"] > df[["o", "h", "c"]].min(axis=1)) |
        (df["v"] < 0)
    )
    rejected = int(bad.sum())
    df = df.loc[~bad].copy()

    unit = "ms" if df["t"].abs().median() > 1e12 else "s"
    df["datetime"] = pd.to_datetime(df["t"], unit=unit, utc=True)
    df = df.drop_duplicates("datetime").sort_values("datetime")
    df = df.set_index("datetime")

    df = df.rename(columns={
        "o": "open", "h": "high", "l": "low",
        "c": "close", "v": "volume"
    })
    return df, rejected

def main():
    files = []
    for exchange in EXCHANGES:
        paths = sorted((ROOT / exchange).glob("*.json"))
        for path in paths:
            if "funding" in path.name.lower():
                continue
            df, rejected = load_candles(path)
            files.append((exchange, path, df, rejected))

    print("CANDLE FILES VALIDATED:", len(files))
    for exchange in EXCHANGES:
        group = [x for x in files if x[0] == exchange]
        print(exchange, "files:", len(group),
              "rows:", sum(len(x[2]) for x in group),
              "excluded_anomalies:", sum(x[3] for x in group))

    print("\nENGINE TESTS")
    for exchange in EXCHANGES:
        candidates = [x for x in files if x[0] == exchange and len(x[2]) >= 30]
        if not candidates:
            raise RuntimeError(f"No usable sample for {exchange}")

        _, path, df, _ = candidates[0]
        close = df["close"].astype(float)

        portfolio = vbt.Portfolio.from_holding(close, init_cash=1000)
        value = float(portfolio.total_return())
        if not math.isfinite(value):
            raise RuntimeError("VectorBT returned non-finite result")

        feed_df = df[["open", "high", "low", "close", "volume"]].copy()
        cerebro = bt.Cerebro()
        cerebro.adddata(bt.feeds.PandasData(dataname=feed_df))
        cerebro.addstrategy(SmokeStrategy)
        cerebro.run()

        print(exchange, "| VectorBT: OK | Backtrader: OK |",
              "sample:", path.name, "| rows:", len(df))

    print("\nRESULT: ALL TESTS PASSED")

if __name__ == "__main__":
    main()
