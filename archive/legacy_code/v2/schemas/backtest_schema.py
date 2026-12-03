"""
Data Contract for Backtest Layer.
هر خروجی بک‌تست باید دقیقا این ساختار را داشته باشد و هش شود.
"""
from pydantic import BaseModel, Field
from typing import List

class StrategyResult(BaseModel):
    strategy_name: str
    market: str = Field(..., description="TMN, USDT, or GLOBAL")
    total_return_pct: float
    sharpe_ratio: float
    max_drawdown_pct: float
    total_trades: int
    fee_applied: float
    bh_return_pct: float = Field(..., description="Buy & Hold return in the same window")

class BacktestOutput(BaseModel):
    run_date: str
    window_start: str
    window_end: str
    results: List[StrategyResult]
