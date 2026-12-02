"""Thin wrapper around hmmlearn.GaussianHMM for regime detection.
ابزار: hmmlearn (بدون تغییر). این فایل فقط اتصال است."""
import numpy as np
import pandas as pd
from hmmlearn import hmm


def detect_regimes(df, n_components=3, lookback=400):
    """تشخیص ۳ رژیم: BULL / RANGE / BEAR."""
    btc = df['BTCTMN'] if 'BTCTMN' in df.columns else df.iloc[:, 0]

    # Features: log return + volatility
    log_ret = np.log(btc / btc.shift(1)).fillna(0)
    volatility = log_ret.rolling(20).std().fillna(0)
    features = np.column_stack([log_ret.values, volatility.values])[-lookback:]

    # hmmlearn - استاندارد، بدون تغییر
    model = hmm.GaussianHMM(
        n_components=n_components,
        covariance_type="full",
        n_iter=100,
        random_state=42,
    )
    model.fit(features)
    states = model.predict(features)

    # Map states to regime names based on mean return
    state_returns = {}
    for s in range(n_components):
        if (states == s).sum() > 0:
            state_returns[s] = log_ret.values[-lookback:][states == s].mean()

    sorted_states = sorted(state_returns, key=state_returns.get, reverse=True)

    if len(sorted_states) == 3:
        mapping = {
            sorted_states[0]: 'BULL',
            sorted_states[1]: 'RANGE',
            sorted_states[2]: 'BEAR',
        }
    elif len(sorted_states) == 2:
        mapping = {sorted_states[0]: 'BULL', sorted_states[1]: 'BEAR'}
    else:
        mapping = {s: 'RANGE' for s in sorted_states}

    regime_names = [mapping.get(s, 'RANGE') for s in states]
    return pd.Series(regime_names, index=btc.index[-lookback:])
