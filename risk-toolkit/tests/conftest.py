"""Shared pytest fixtures for the risk_toolkit test suite."""

import numpy as np
import pandas as pd
import pytest


@pytest.fixture
def price_series() -> pd.Series:
    """A deterministic synthetic price series for reproducible tests."""
    dates = pd.date_range("2024-01-01", periods=100, freq="B")
    rng = np.random.default_rng(seed=42)
    daily_returns = rng.normal(loc=0.0003, scale=0.01, size=len(dates))
    prices = 100 * (1 + pd.Series(daily_returns, index=dates)).cumprod()
    return prices


@pytest.fixture
def return_series(price_series) -> pd.Series:
    """Simple returns derived from `price_series`."""
    return price_series.pct_change().dropna()
