"""Volatility metrics."""

from __future__ import annotations

import numpy as np
import pandas as pd

TRADING_DAYS_PER_YEAR = 252


def realized_volatility(returns: pd.Series, annualize: bool = True) -> float:
    """Standard deviation of returns, optionally annualized."""
    vol = returns.std(ddof=1)
    if annualize:
        vol *= np.sqrt(TRADING_DAYS_PER_YEAR)
    return float(vol)


def rolling_volatility(
    returns: pd.Series, window: int = 21, annualize: bool = True
) -> pd.Series:
    """Rolling standard deviation of returns over a given window."""
    vol = returns.rolling(window).std(ddof=1)
    if annualize:
        vol *= np.sqrt(TRADING_DAYS_PER_YEAR)
    return vol.dropna()
