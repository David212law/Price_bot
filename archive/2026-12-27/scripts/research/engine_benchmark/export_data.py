import csv
import json
from pathlib import Path
from datetime import datetime, timezone

SOURCE = Path("recovered_data/aster/BTCUSDT_4h.json")
OUTPUT = Path("research/engine_benchmark/BTC_USDT-4h.csv")

data = json.loads(SOURCE.read_text())
required = {"t", "o", "h", "l", "c", "v"}

assert len(data) == 5000
assert all(required <= row.keys() for row in data)
assert all(data[i]["t"] < data[i+1]["t"] for i in range(len(data)-1))

OUTPUT.parent.mkdir(parents=True, exist_ok=True)

with OUTPUT.open("w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["date", "open", "high", "low", "close", "volume"])
    for row in data:
        date = datetime.fromtimestamp(
            row["t"] / 1000, tz=timezone.utc
        ).strftime("%Y-%m-%dT%H:%M:%SZ")
        writer.writerow([
            date, row["o"], row["h"], row["l"], row["c"], row["v"]
        ])

print("EXPORT OK")
print("Rows:", len(data))
print("Output:", OUTPUT)
print("First:", data[0]["t"])
print("Last:", data[-1]["t"])
