"""
اولین تست صادقانه: SMA Cross روی ۵ نماد برتر TMN.
- FractionalBacktest (برای قیمت‌های بزرگ مثل BTC)
- datetime index
- کارمزد واقعی دوطرفه (0.006)
- Buy & Hold برای مقایسه
"""
import json
import pandas as pd
import numpy as np
from backtesting import Strategy
from backtesting.lib import crossover, FractionalBacktest
import os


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


def load_prices(symbol, days=500):
    with open('data/wallex_tmn_all.json', 'r') as f:
        raw = json.load(f)

    data = raw[symbol]

    if isinstance(data, dict):
        items = sorted(data.items(), key=lambda kv: kv[0])
        prices = [float(x) for _, x in items]
    elif isinstance(data, list):
        prices = [float(x) for x in data]
    else:
        raise ValueError(f"Unsupported type for {symbol}")

    if len(prices) < 100:
        raise ValueError(f"Not enough data for {symbol}: {len(prices)}")

    return prices[-days:]


def make_df(prices):
    df = pd.DataFrame({
        'Open': prices,
        'High': prices,
        'Low': prices,
        'Close': prices,
        'Volume': [1000.0] * len(prices),
    })
    # datetime index (فرضی، فقط برای backtesting.py)
    df.index = pd.date_range(end='2026-11-28', periods=len(df), freq='D')
    df.index.name = 'Date'
    return df


def run_one(symbol):
    prices = load_prices(symbol)
    df = make_df(prices)

    # FractionalBacktest: اجازه خرید کسری از واحد رو می‌ده
    bt = FractionalBacktest(
        df,
        SmaCross,
        cash=10000,
        commission=0.006,
        exclusive_orders=True,
    )
    stats = bt.run()

    bh_return = (df['Close'].iloc[-1] / df['Close'].iloc[0] - 1) * 100

    return {
        'symbol': symbol,
        'strategy': 'SMA_20_50',
        'total_return_pct': round(float(stats['Return [%]']), 2),
        'sharpe_ratio': round(float(stats['Sharpe Ratio']), 2) if not pd.isna(stats['Sharpe Ratio']) else None,
        'max_drawdown_pct': round(float(stats['Max. Drawdown [%]']), 2),
        'total_trades': int(stats['# Trades']),
        'fee_applied': 0.006,
        'bh_return_pct': round(float(bh_return), 2),
    }


def run():
    os.makedirs('v2/backtest/results', exist_ok=True)

    # پیدا کردن ۵ نماد برتر
    with open('data/wallex_tmn_all.json', 'r') as f:
        raw = json.load(f)

    candidates = []
    for k, v in raw.items():
        try:
            n = len(v)
            if n >= 500:
                candidates.append((k, n))
        except Exception:
            continue

    candidates.sort(key=lambda x: -x[1])
    top5 = [k for k, _ in candidates[:5]]

    print(f"🎯 Testing {len(top5)} symbols: {top5}\n")

    results = []
    for symbol in top5:
        try:
            r = run_one(symbol)
            results.append(r)
            edge = r['total_return_pct'] - r['bh_return_pct']
            icon = "🟢" if edge > 0 else "🔴"
            print(f"{icon} {symbol:15s}  "
                  f"Strategy={r['total_return_pct']:+7.2f}%  "
                  f"B&H={r['bh_return_pct']:+7.2f}%  "
                  f"Edge={edge:+7.2f}%  "
                  f"Trades={r['total_trades']}")
        except Exception as e:
            print(f"❌ {symbol:15s}  {e}")

    with open('v2/backtest/results/sma_results.json', 'w') as f:
        json.dump(results, f, indent=2)

    # خلاصه
    if results:
        print("\n" + "=" * 70)
        print("📊 SUMMARY")
        print("=" * 70)
        wins = sum(1 for r in results if r['total_return_pct'] > r['bh_return_pct'])
        avg_edge = sum(r['total_return_pct'] - r['bh_return_pct'] for r in results) / len(results)
        print(f"  Symbols tested  : {len(results)}")
        print(f"  Beat B&H        : {wins}/{len(results)}")
        print(f"  Avg Edge        : {avg_edge:+.2f}%")
        print("=" * 70)


if __name__ == "__main__":
    run()
