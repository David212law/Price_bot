"""Execution metadata adapter for recovered strategy functions.

A list subclass preserves the legacy closed-trade interface while exposing
open-position state to paper execution and portfolio engines.
"""
class StrategyResults(list):
    def __init__(self, trades=(), open_position=None):
        super().__init__(trades or ())
        self.open_position = dict(open_position) if isinstance(open_position, dict) else None


class FundingResults(dict):
    """Backward-compatible daily-return mapping with explicit funding position events."""
    def __init__(self, daily_returns=None, events=(), open_position=None):
        super().__init__(daily_returns or {})
        self.events = list(events or ())
        self.open_position = dict(open_position) if isinstance(open_position, dict) else None
