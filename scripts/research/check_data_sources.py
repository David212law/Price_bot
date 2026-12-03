import os
import json
import time
import requests
import ccxt

OUT = "data-connectivity"
os.makedirs(OUT, exist_ok=True)

results = []

def save(name, data):
    with open(f"{OUT}/{name}.json", "w") as f:
        json.dump(data, f, indent=2)

def test_ccxt(exchange_id):
    exchange = getattr(ccxt, exchange_id)({
        "enableRateLimit": True,
        "timeout": 20000,
    })
    markets = exchange.load_markets()

    symbol = next(
        (s for s, m in markets.items()
         if m.get("base") == "BTC"
         and m.get("quote") in ("USDT", "USDC")
         and m.get("active") is not False),
        None
    )

    if not symbol:
        raise RuntimeError("BTC/USDT or BTC/USDC market not found")

    candles = exchange.fetch_ohlcv(symbol, "1h", limit=5)

    if not candles:
        raise RuntimeError("No OHLCV candles returned")

    data = {
        "exchange": exchange_id,
        "symbol": symbol,
        "timeframe": "1h",
        "candles": candles,
    }
    save(exchange_id, data)
    return len(markets), len(candles)

def test_wallex():
    base = "https://api.wallex.ir"

    response = requests.get(
        base + "/v1/markets", timeout=20
    )
    response.raise_for_status()
    markets = response.json()["result"]["symbols"]

    symbol = next(
        (s for s in ("BTCTMN", "BTCUSDT") if s in markets),
        None
    )
    if not symbol:
        raise RuntimeError("BTC market not found")

    now = int(time.time())
    response = requests.get(
        base + "/v1/udf/history",
        params={
            "symbol": symbol,
            "resolution": "60",
            "from": now - 86400,
            "to": now,
        },
        timeout=20,
    )
    response.raise_for_status()
    data = response.json()

    if data.get("s") != "ok" or not data.get("t"):
        raise RuntimeError(f"No valid candle data: {data.get('s')}")

    save("wallex", {
        "exchange": "wallex",
        "symbol": symbol,
        "timeframe": "1h",
        "candles": data,
    })
    return len(markets), len(data["t"])

for exchange_id in ("kucoin", "hyperliquid", "aster"):
    try:
        markets, candles = test_ccxt(exchange_id)
        print(f"PASS {exchange_id}: markets={markets}, candles={candles}")
        results.append((exchange_id, "PASS"))
    except Exception as e:
        print(f"FAIL {exchange_id}: {e}")
        results.append((exchange_id, "FAIL"))

try:
    markets, candles = test_wallex()
    print(f"PASS wallex: markets={markets}, candles={candles}")
    results.append(("wallex", "PASS"))
except Exception as e:
    print(f"FAIL wallex: {e}")
    results.append(("wallex", "FAIL"))

with open(f"{OUT}/summary.json", "w") as f:
    json.dump(results, f, indent=2)

if any(status == "FAIL" for _, status in results):
    raise SystemExit(1)
