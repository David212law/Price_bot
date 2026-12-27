import json, time
from pathlib import Path
from collections import defaultdict
import requests

API = "https://api.wallex.ir"
OUT = Path("recovered_data/wallex/USDT/4h")
OUT.mkdir(parents=True, exist_ok=True)

session = requests.Session()
session.headers.update({"User-Agent": "PriceBot-Research/1.0"})

r = session.get(API + "/v1/markets", timeout=30)
r.raise_for_status()
markets = r.json()["result"]["symbols"]
symbols = sorted(s for s in markets if str(s).endswith("USDT"))

now = int(time.time())
start = now - 4000 * 3600
success, failed = [], []

for i, symbol in enumerate(symbols, 1):
    try:
        response = session.get(
            API + "/v1/udf/history",
            params={
                "symbol": symbol,
                "resolution": "60",
                "from": start,
                "to": now
            },
            timeout=30
        )
        response.raise_for_status()
        data = response.json()

        if data.get("s") != "ok":
            raise ValueError("API status: " + str(data.get("s")))

        arrays = [data.get(k, []) for k in ("t","o","h","l","c","v")]
        if not arrays[0] or len({len(a) for a in arrays}) != 1:
            raise ValueError("Missing or inconsistent OHLCV arrays")

        hourly = {}
        for t, o, h, l, c, v in zip(*arrays):
            t = int(t)
            values = list(map(float, (o,h,l,c,v)))
            if not all(map(lambda x: x == x and abs(x) != float("inf"), values)):
                continue
            if min(values[:4]) <= 0 or values[4] < 0:
                continue
            hourly[t] = values

        buckets = defaultdict(list)
        for t, values in hourly.items():
            bucket = (t // 14400) * 14400
            buckets[bucket].append((t, values))

        candles = []
        for bucket, rows in sorted(buckets.items()):
            rows.sort()
            expected = [bucket + j*3600 for j in range(4)]
            if [x[0] for x in rows] != expected:
                continue
            vals = [x[1] for x in rows]
            candles.append({
                "t": bucket,
                "o": vals[0][0],
                "h": max(x[1] for x in vals),
                "l": min(x[2] for x in vals),
                "c": vals[-1][3],
                "v": sum(x[4] for x in vals)
            })

        if len(candles) < 100:
            raise ValueError(f"Only {len(candles)} complete 4h candles")

        path = OUT / f"{symbol}_4h.json"
        path.write_text(json.dumps(candles, separators=(",",":")), encoding="utf-8")
        success.append({"symbol":symbol, "candles":len(candles)})
        print(f"PASS {symbol}: {len(candles)} 4h candles")

    except Exception as e:
        failed.append({"symbol":symbol, "error":str(e)})
        print(f"SKIP {symbol}: {e}")

    time.sleep(0.15)

manifest = {
    "source": API,
    "timeframe": "4h",
    "aggregation": "four consecutive complete 1h candles",
    "requested_symbols": len(symbols),
    "success": success,
    "failed": failed
}
(OUT.parent / "manifest.json").write_text(
    json.dumps(manifest, indent=2), encoding="utf-8"
)

print(f"DOWNLOAD COMPLETE: {len(success)} success, {len(failed)} failed")
if not success:
    raise SystemExit("No usable Wallex USDT data downloaded")
