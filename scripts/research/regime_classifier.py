"""Causal BTC regime classifier shared by research and paper execution."""
import importlib
import math
import sys
import types
from pathlib import Path

import numpy as np
import pandas as pd

ROOT=Path(__file__).resolve().parents[2]
LIB=ROOT/"recovered_strategies"/"library"
TREND_LOOKBACK=20
TREND_THRESHOLD=0.015
ADX_PERIOD=14
ADX_THRESHOLD=20.0
CRISIS_VOL=0.035
RANGE_LOW_VOL=0.008
MAX_GAP_MS=6*3600000

def _adx_function():
    if "strategies.library.indicators" not in sys.modules:
        pkg=sys.modules.get("strategies") or types.ModuleType("strategies")
        pkg.__path__=[str(ROOT/"recovered_strategies")]
        lib=sys.modules.get("strategies.library") or types.ModuleType("strategies.library")
        lib.__path__=[str(LIB)]
        sys.modules["strategies"]=pkg
        sys.modules["strategies.library"]=lib
    return importlib.import_module("strategies.library.indicators").adx

def classify_regimes(candles):
    """Use only information available at or before each closed candle."""
    if len(candles)<80: return {}
    close=np.asarray([float(x["c"]) for x in candles],dtype=float)
    times=np.asarray([int(x["t"]) for x in candles],dtype=np.int64)
    ret=np.zeros(len(close),dtype=float)
    ret[1:]=np.diff(np.log(close))
    vol=pd.Series(ret).rolling(20,min_periods=15).std().fillna(0).to_numpy()
    adx_values=_adx_function()(candles,ADX_PERIOD)
    # Adapt the missing-bar guard to the actual series interval. The old fixed
    # 6h limit silently classified every daily candle after the first as a gap.
    deltas=np.diff(times)
    positive=deltas[deltas>0]
    interval_ms=int(np.median(positive)) if len(positive) else 4*3600000
    max_gap_ms=max(90*60*1000,int(interval_ms*1.5))
    labels={}; stable=None; candidate=None; confirmations=0
    for i in range(60,len(candles)):
        if times[i]-times[i-1]>max_gap_ms:
            labels[int(times[i])]="TRANSITION"
            stable=None; candidate=None; confirmations=0
            continue
        trend=close[i-1]/close[i-TREND_LOOKBACK]-1 if close[i-TREND_LOOKBACK] else 0.0
        ma20=float(np.mean(close[i-20:i])); ma60=float(np.mean(close[i-60:i]))
        v=float(vol[i-1]); adx=float(adx_values[i-1]) if adx_values[i-1] is not None else 0.0
        if v>=CRISIS_VOL:
            raw="CRISIS_VOL"
        elif adx>=ADX_THRESHOLD and trend>=TREND_THRESHOLD and ma20>ma60:
            raw="TREND_UP"
        elif adx>=ADX_THRESHOLD and trend<=-TREND_THRESHOLD and ma20<ma60:
            raw="TREND_DOWN"
        elif v<RANGE_LOW_VOL:
            raw="RANGE_LOW"
        else:
            raw="RANGE_HIGH"
        if stable is None:
            if raw==candidate: confirmations+=1
            else: candidate=raw; confirmations=1
            if confirmations>=2:
                stable=raw; candidate=None; confirmations=0
            labels[int(times[i])]=stable or "TRANSITION"
        elif raw==stable:
            candidate=None; confirmations=0
            labels[int(times[i])]=stable
        else:
            if raw==candidate: confirmations+=1
            else: candidate=raw; confirmations=1
            if confirmations>=2:
                stable=raw; candidate=None; confirmations=0
                labels[int(times[i])]=stable
            else:
                labels[int(times[i])]="TRANSITION"
    return labels
