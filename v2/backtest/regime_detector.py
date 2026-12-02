"""Thin wrapper around hmmlearn for regime detection.
ابزار: hmmlearn (بدون تغییر)."""
import numpy as np
import pandas as pd
from hmmlearn import hmm


def detect_regimes(df, n_components=3):
    """تشخیص ۳ رژیم روی همه‌ی داده (نه فقط بخشی)."""
    btc = df['BTCTMN'] if 'BTCTMN' in df.columns else df.iloc[:, 0]

    log_ret = np.log(btc / btc.shift(1)).fillna(0)
    volatility = log_ret.rolling(20).std().fillna(0)
    features = np.column_stack([log_ret.values, volatility.values])

    model = hmm.GaussianHMM(
        n_components=n_components,
        covariance_type="full",
        n_iter=100,
        random_state=42,
    )
    model.fit(features)
    states = model.predict(features)

    # Map state → regime name based on mean log return
    state_returns = {
        s: log_ret.values[states == s].mean()
        for s in range(n_components)
        if (states == s).sum() > 0
    }
    sorted_states = sorted(state_returns, key=state_returns.get, reverse=True)

    if len(sorted_states) == 3:
        mapping = {
            sorted_states[0]: 'BULL',
            sorted_states[1]: 'RANGE',
            sorted_states[2]: 'BEAR',
        }
    else:
        mapping = {s: 'RANGE' for s in sorted_states}

    return pd.Series(
        [mapping.get(s, 'RANGE') for s in states],
        index=btc.index,
    )
