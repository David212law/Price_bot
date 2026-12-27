import csv
from pathlib import Path
from decimal import Decimal

from nautilus_trader.model.data import Bar, BarType
from nautilus_trader.model.identifiers import InstrumentId
from nautilus_trader.model.instruments import CryptoPerpetual
from nautilus_trader.model.objects import Currency, Price, Quantity
from nautilus_trader.model.identifiers import Symbol
from nautilus_trader.persistence.catalog import ParquetDataCatalog

SOURCE = Path("research/engine_benchmark/BTC_USDT-4h.csv")
CATALOG_PATH = Path("research/engine_benchmark/nautilus_catalog")

instrument_id = InstrumentId.from_str("BTCUSDT-PERP.ASTER")
bar_type = BarType.from_str(
    "BTCUSDT-PERP.ASTER-4-HOUR-LAST-EXTERNAL"
)

instrument = CryptoPerpetual(
    instrument_id=instrument_id,
    raw_symbol=Symbol("BTCUSDT"),
    base_currency=Currency.from_str("BTC"),
    quote_currency=Currency.from_str("USDT"),
    settlement_currency=Currency.from_str("USDT"),
    is_inverse=False,
    price_precision=1,
    size_precision=3,
    price_increment=Price.from_str("0.1"),
    size_increment=Quantity.from_str("0.001"),
    ts_event=0,
    ts_init=0,
)

bars = []
with SOURCE.open() as f:
    for row in csv.DictReader(f):
        from datetime import datetime
        from datetime import timezone

        dt = datetime.strptime(
            row["date"], "%Y-%m-%dT%H:%M:%SZ"
        ).replace(tzinfo=timezone.utc)

        start_ns = int(dt.timestamp() * 1_000_000_000)
        end_ns = start_ns + 4 * 60 * 60 * 1_000_000_000

        bars.append(Bar(
            bar_type=bar_type,
            open=Price.from_str(row["open"]),
            high=Price.from_str(row["high"]),
            low=Price.from_str(row["low"]),
            close=Price.from_str(row["close"]),
            volume=Quantity.from_str(row["volume"]),
            ts_event=start_ns,
            ts_init=end_ns,
        ))

assert len(bars) == 5000
assert all(bars[i].ts_init <= bars[i+1].ts_init for i in range(len(bars)-1))

CATALOG_PATH.mkdir(parents=True, exist_ok=True)
catalog = ParquetDataCatalog(str(CATALOG_PATH))
catalog.write_instruments([instrument])
catalog.write_bars(bars)

loaded = catalog.query_bars(
    bar_types=[bar_type],
)
assert len(loaded) == 5000

print("NAUTILUS CATALOG OK")
print("Bars:", len(loaded))
print("Instrument:", instrument_id)
print("Catalog:", CATALOG_PATH)
