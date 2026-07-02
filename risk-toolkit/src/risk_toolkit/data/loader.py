"""Utilities for loading and preparing market data."""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd


def load_price_series(
    path: str | Path, date_col: str = "date", price_col: str = "price"
) -> pd.Series:
    """Load a CSV of dated prices into a date-sorted pandas Series."""
    df = pd.read_csv(path, parse_dates=[date_col])
    df = df.sort_values(date_col)
    return df.set_index(date_col)[price_col]


def compute_returns(prices: pd.Series, method: str = "simple") -> pd.Series:
    """Convert a price series into a return series.

    `method` is "simple" for percentage change or "log" for log returns.
    """
    if method == "simple":
        returns = prices.pct_change()
    elif method == "log":
        returns = np.log(prices / prices.shift(1))
    else:
        raise ValueError(f"Unknown method: {method}")
    return returns.dropna()


def load_return_series(
    path: str | Path,
    date_col: str = "date",
    price_col: str = "price",
    method: str = "simple",
) -> pd.Series:
    """Load a CSV of dated prices directly into a return series.

    Convenience wrapper around `load_price_series` + `compute_returns` for
    the common case where the prices themselves aren't needed separately.
    """
    prices = load_price_series(path, date_col=date_col, price_col=price_col)
    return compute_returns(prices, method=method)
