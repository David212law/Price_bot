"""
اولین تست صادقانه: SMA Cross روی دیتای TMN.
- backtesting.py (اعتبارسنجی دقیق)
- کارمزد واقعی دوطرفه (0.006)
- محاسبه Buy & Hold
- پشتیبانی از ساختار list و dict
"""
import json
import pandas as pd
import numpy as np
from backtesting import Backtest, Strategy
from backtesting.lib import crossover
import os


# ─── استراتژی: SMA Cross ───
class SmaCross(Strategy):
    n1 = 20
    n2 = 50

    def init(self):
        self.sma1 = self.I(
            lambda x: pd.Series(x).rolling(self.n1).mean(), self.data.Close
        )
        self.sma2 = self.I(
            lambda x: pd.Series(x).rolling(self.n2).mean(), self.data.Close
        )

    def next(self):
        if crossover(self.sma1, self.sma2):
            self.buy()
        elif crossover(self.sma2, self.sma1):
            self.position.close()


# ─── بارگذاری دیتا (list یا dict) ───
def get_data(symbol='BTCTMN', days=500):
    with open('data/wallex_tmn_all.json', 'r') as f:
        raw = json.load(f)

    if symbol not in raw:
        raise ValueError(f"Symbol {symbol} not found in data")

    data = raw[symbol]

    # حالت ۱: دیکشنری {"timestamp": price, ...}
    if isinstance(data, dict):
        items = sorted(data.items(), key=lambda kv: kv[0])
        prices = [float(x) for _, x in items]
    # حالت ۲: لیست [price1, price2, ...]
    elif isinstance(data, list):
        prices = [float(x) for x in data]
    else:
        raise ValueError(f"Unsupported data type for {symbol}: {type(data)}")

    if len(prices) < days:
        print(f"⚠️  Only {len(prices)} prices available, using all")
        days = len(prices)

    prices = prices[-days:]

    df = pd.DataFrame({
        'Open': prices,
        'High': prices,
        'Low': prices,
        'Close': prices,
        'Volume': [1000.0] * len(prices)
    })
    return df


def run():
    os.makedirs('v2/backtest/results', exist_ok=True)

    # اگه BTCTMN نبود، اولین نماد لیست رو بگیر
    symbol = 'BTCTMN'
    try:
        df = get_data(symbol)
    except (ValueError, KeyError):
        # fallback: اولین نماد با دیتای کافی
        with open('data/wallex_tmn_all.json', 'r') as f:
            raw = json.load(f)
        for k, v in raw.items():
            try:
                length = len(v)
                if length > 500:
                    symbol = k
                    print(f"⚠️  BTCTMN not found, using {symbol}")
                    df = get_data(symbol)
                    break
            except Exception:
                continue

    print(f"✅ Loaded {symbol}: {len(df)} candles")

    # اجرای بک‌تست
    bt = Backtest(
        df,
        SmaCross,
        cash=10000,
        commission=0.006,   # 0.6% کارمزد والکس
        exclusive_orders=True,
    )
    stats = bt.run()

    # محاسبه Buy & Hold
    bh_return = (df['Close'].iloc[-1] / df['Close'].iloc[0] - 1) * 100

    # خروجی
    result = {
        'symbol': symbol,
        'strategy': 'SMA_20_50',
        'total_return_pct': round(stats['Return [%]'], 2),
        'sharpe_ratio': round(stats['Sharpe Ratio'], 2),
        'max_drawdown_pct': round(stats['Max. Drawdown [%]'], 2),
        'total_trades': int(stats['# Trades']),
        'fee_applied': 0.006,
        'bh_return_pct': round(bh_return, 2)
    }

    with open('v2/backtest/results/sma_result.json', 'w') as f:
        json.dump(result, f, indent=2)

    print("\n" + "=" * 50)
    print(f"📊 {symbol} — SMA 20/50")
    print("=" * 50)
    print(f"  Strategy Return : {result['total_return_pct']}%")
    print(f"  Buy & Hold      : {result['bh_return_pct']}%")
    print(f"  Sharpe          : {result['sharpe_ratio']}")
    print(f"  Max Drawdown    : {result['max_drawdown_pct']}%")
    print(f"  Trades          : {result['total_trades']}")
    print("=" * 50)


if __name__ == "__main__":
    run()
