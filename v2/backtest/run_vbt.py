"""
V2 Backtest — استفاده از vectorbt به عنوان ابزار استاندارد.
بدون کد اضافی. فقط دیتا، سیگنال، و اجرای پورتفولیو.
"""
import json
import os
import pandas as pd
import vectorbt as vbt

def load_data():
    with open('data/wallex_tmn_all.json', 'r') as f:
        raw = json.load(f)
    
    # فقط نمادهای مهم و اصلی بازار
    priority = ['BTCTMN', 'ETHTMN', 'BNBTMN', 'SOLTMN', 'XRPTMN', 'ADATMN', 'DOGETMN']
    df_dict = {}
    
    for symbol in priority:
        if symbol in raw:
            data = raw[symbol]
            if isinstance(data, dict):
                prices = [float(x) for _, x in sorted(data.items())]
            else:
                prices = [float(x) for x in data]
            df_dict[symbol] = prices[-500:] # ۵۰۰ روز اخیر
    
    return pd.DataFrame(df_dict).ffill().bfill()

def run():
    os.makedirs('v2/backtest/results', exist_ok=True)
    df = load_data()
    print(f"Loaded {len(df.columns)} symbols, {len(df)} days.")
    
    # تعریف استراتژی: تقاطع میانگین‌های ۲۰ و ۵۰ روزه
    fast_ma = vbt.MA.run(df, 20).ma
    slow_ma = vbt.MA.run(df, 50).ma
    
    entries = fast_ma.vbt.crossed_above(slow_ma)
    exits = fast_ma.vbt.crossed_below(slow_ma)
    
    # اجرای پورتفولیو استاندارد vectorbt (با کارمزد 0.6%)
    pf = vbt.Portfolio.from_signals(
        df, entries, exits, 
        init_cash=10000, 
        fees=0.006, 
        freq='1D'
    )
    
    # استخراج خروجی‌ها
    results = []
    for sym in df.columns:
        stats = pf[sym].stats()
        results.append({
            'symbol': sym,
            'total_return_pct': round(stats['Total Return [%]'], 2),
            'sharpe': round(stats['Sharpe Ratio'], 2),
            'max_dd_pct': round(stats['Max Drawdown [%]'], 2),
            'trades': stats['Total Trades'],
            'bh_return_pct': round((df[sym].iloc[-1] / df[sym].iloc[0] - 1) * 100, 2)
        })
    
    res_df = pd.DataFrame(results)
    res_df.to_csv('v2/backtest/results/vbt_results.csv', index=False)
    
    print("\n" + "="*60)
    print(res_df.to_string(index=False))
    print("="*60)

if __name__ == "__main__":
    run()
