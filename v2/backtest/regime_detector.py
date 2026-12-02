"""hmmlearn regime detection + hysteresis (thin wrappers)."""
import numpy as np
import pandas as pd
from hmmlearn import hmm


def detect_regimes(df, n_components=3):
    btc = df['BTCTMN'] if 'BTCTMN' in df.columns else df.iloc[:, 0]
    log_ret = np.log(btc / btc.shift(1)).fillna(0)
    volatility = log_ret.rolling(20).std().fillna(0)
    features = np.column_stack([log_ret.values, volatility.values])

    model = hmm.GaussianHMM(n_components=n_components, covariance_type="full",
                             n_iter=100, random_state=42)
    model.fit(features)
    states = model.predict(features)

    state_returns = {s: log_ret.values[states == s].mean()
                     for s in range(n_components) if (states == s).sum() > 0}
    sorted_states = sorted(state_returns, key=state_returns.get, reverse=True)

    mapping = {}
    if len(sorted_states) >= 1: mapping[sorted_states[0]] = 'BULL'
    if len(sorted_states) >= 2: mapping[sorted_states[-1]] = 'BEAR'
    for s in sorted_states: mapping.setdefault(s, 'RANGE')

    return pd.Series([mapping[s] for s in states], index=btc.index)


def apply_hysteresis(regime, min_days=7):
    """رژیم فقط بعد از N روز متوالی عوض می‌شود."""
    result = regime.copy()
    current = regime.iloc[0]
    pending, count = None, 0
    for i in range(1, len(regime)):
        s = regime.iloc[i]
        if s == current:
            pending, count = None, 0
        elif s == pending:
            count += 1
            if count >= min_days:
                current, pending, count = s, None, 0
        else:
            pending, count = s, 1
        result.iloc[i] = current
    return result
