"""
اولین تست صادقانه: SMA Cross + RSI روی دیتای TMN.
- استفاده از backtesting.py (اعتبارسنجی دقیق، سفارش در کندل بعدی)
- کارمزد واقعی دوطرفه (0.006)
- محاسبه Buy & Hold در همان بازه
"""
import json
import pandas as pd
import numpy as np
from backtesting import Backtest, Strategy
from backtesting.lib import crossover
import os

# ─── استراتژی ۱: SMA Cross ───
class SmaCross(Strategy):
    n1 = 20
    n2 = 50
    def init(self):
        self.sma1 = self.I(lambda x: pd.Series(x).rolling(self.n1).mean(), self.data.Close)
        self.sma2 = self.I(lambda x: pd.Series(x).rolling(self.n2).mean(), self.data.Close)
    def next(self):
        if crossover(self.sma1, self.sma2):
            self.buy()
        elif crossover(self.sma2, self.sma1):
            self.position.close()

# ─── بارگذاری دیتا ───
def get_data(symbol='BTCTMN', days=500):
    with open('data/wallex_tmn_all.json', 'r') as f:
        raw = json.load(f)
    prices = raw[symbol][-days:]
    df = pd.DataFrame({
        'Open': prices, 'High': prices, 'Low': prices, 'Close': prices, 'Volume': [1000]*len(prices)
    })
    return df

def run():
    os.makedirs('v2/backtest/results', exist_ok=True)
    symbol = 'BTCTMN'
    df = get_data(symbol)
    
    # اجرای بک‌تست
    bt = Backtest(df, SmaCross, cash=10000, commission=0.006, exclusive_orders=True)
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
        'total_trades': stats['# Trades'],
        'fee_applied': 0.006,
        'bh_return_pct': round(bh_return, 2)
    }
    
    with open('v2/backtest/results/sma_result.json', 'w') as f:
        json.dump(result, f, indent=2)
        
    print(f"✅ Result for {symbol}: Return={result['total_return_pct']}%, B&H={result['bh_return_pct']}%")
    print(f"Sharpe: {result['sharpe_ratio']}, Drawdown: {result['max_drawdown_pct']}%")

if __name__ == "__main__":
    run()
