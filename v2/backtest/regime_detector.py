"""Regime detection: rule-based MA + ruptures (ابزار استاندارد)."""
import numpy as np
import pandas as pd
import ruptures as rpt


def detect_regimes(df):
    """رژیم: BULL (MA صعودی) / BEAR (MA نزولی) / RANGE (بقیه)."""
    btc = df['BTCTMN'] if 'BTCTMN' in df.columns else df.iloc[:, 0]

    ma20 = btc.rolling(20).mean()
    ma50 = btc.rolling(50).mean()

    regime = pd.Series('RANGE', index=btc.index)
    regime[(btc > ma20) & (ma20 > ma50)] = 'BULL'
    regime[(btc < ma20) & (ma20 < ma50)] = 'BEAR'

    # ruptures: علامت‌گذاری نقاط تغییر بزرگ به عنوان RANGE
    try:
        prices = btc.values.reshape(-1, 1)
        algo = rpt.Pelt(model="rbf").fit(prices)
        change_points = algo.predict(pen=10)
        for cp in change_points:
            if cp < len(regime):
                regime.iloc[max(0, cp - 2):min(len(regime), cp + 2)] = 'RANGE'
        print(f"📊 ruptures found {len(change_points)} change points")
    except Exception as e:
        print(f"⚠️ ruptures failed: {e}, using rule-based only")

    return regime
