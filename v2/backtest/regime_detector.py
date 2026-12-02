"""Regime detection: MA50 deviation (شفاف، ابزارمحور)."""
import numpy as np
import pandas as pd


def detect_regimes(df, threshold=0.03):
    """
    BULL: قیمت بیش از ۳٪ بالای MA50 (روند صعودی قوی)
    BEAR: قیمت بیش از ۳٪ زیر MA50 (روند نزولی قوی)
    RANGE: بقیه (نوسان)
    """
    btc = df['BTCTMN'] if 'BTCTMN' in df.columns else df.iloc[:, 0]
    ma50 = btc.rolling(50).mean()
    deviation = (btc - ma50) / ma50

    regime = pd.Series('RANGE', index=btc.index)
    regime[deviation > threshold] = 'BULL'
    regime[deviation < -threshold] = 'BEAR'
    return regime
