"""Drawdown metrics."""

from __future__ import annotations

import pandas as pd


def drawdown_series(prices: pd.Series) -> pd.Series:
    """Percentage decline from the running peak, at every point in time."""
    running_max = prices.cummax()
    return prices / running_max - 1.0


def max_drawdown(prices: pd.Series) -> float:
    """Maximum peak-to-trough decline, returned as a negative fraction."""
    return float(drawdown_series(prices).min())
