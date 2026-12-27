import json, csv
from pathlib import Path
from datetime import date

FILES = {
    "TMN": "data/wallex_tmn_all.json",
    "USDT": "data/wallex_usdt_all.json",
}
flags = []
summary = []

for market, filename in FILES.items():
    data = json.loads(Path(filename).read_text())
    market_flags = 0

    for symbol, series in data.items():
        points = sorted(
            (date.fromisoformat(d), float(v))
            for d, v in series.items()
            if float(v) > 0
        )
        if not points:
            continue

        values = [p for _, p in points]
        dates = [p[0] for p in points]

        for i in range(1, len(points)):
            day, price = points[i]
            prev_day, prev = points[i-1]
            change = price / prev - 1
            reasons = []

            if abs(change) > 0.50:
                reasons.append(f"daily_change_{change:+.1%}")

            gap = (day - prev_day).days
            if gap > 3:
                reasons.append(f"date_gap_{gap}_days")

            if reasons:
                flags.append([market, symbol, day.isoformat(),
                              prev, price, ";".join(reasons)])
                market_flags += 1

            if i >= 2:
                prior = points[i-2][1]
                if abs(prev / prior - 1) > 0.50 and abs(price / prior - 1) < 0.20:
                    flags.append([market, symbol, day.isoformat(),
                                  prior, price, "spike_then_revert"])
                    market_flags += 1

        run = 1
        for i in range(1, len(points)):
            if values[i] == values[i-1]:
                run += 1
            else:
                if run >= 3:
                    flags.append([market, symbol, dates[i-run].isoformat(),
                                  values[i-run], values[i-1],
                                  f"flat_price_{run}_observations"])
                    market_flags += 1
                run = 1
        if run >= 3:
            flags.append([market, symbol, dates[len(points)-run].isoformat(),
                          values[-run], values[-1],
                          f"flat_price_{run}_observations"])
            market_flags += 1

    summary.append((market, len(data), market_flags))

out = Path("reports/research") / f"wallex_quality_flags_{date.today().isoformat()}.csv"
with out.open("w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["market", "symbol", "date", "previous_price",
                "price", "flags"])
    w.writerows(flags)

print("WALLEX QUALITY AUDIT")
for market, symbols, count in summary:
    print(f"{market}: {symbols} symbols | {count} flags")
print("TOTAL FLAGS:", len(flags))
print("REPORT:", out)
print("RAW DATA: UNCHANGED")
