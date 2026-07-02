"""Value-at-Risk (VaR) and Conditional VaR (Expected Shortfall) calculations."""

from __future__ import annotations

import numpy as np
import pandas as pd
from scipy import stats


def historical_var(returns: pd.Series, confidence: float = 0.95) -> float:
    """Empirical VaR: the loss magnitude not exceeded with `confidence` probability."""
    alpha = 1 - confidence
    return float(-np.percentile(returns, alpha * 100))


def parametric_var(returns: pd.Series, confidence: float = 0.95) -> float:
    """Parametric (variance-covariance) VaR assuming normally distributed returns."""
    mu = returns.mean()
    sigma = returns.std(ddof=1)
    z = stats.norm.ppf(1 - confidence)
    return float(-(mu + z * sigma))


def historical_cvar(returns: pd.Series, confidence: float = 0.95) -> float:
    """Historical Conditional VaR (Expected Shortfall): mean loss beyond the VaR threshold."""
    var = historical_var(returns, confidence)
    tail_losses = returns[returns <= -var]
    if tail_losses.empty:
        return var
    return float(-tail_losses.mean())
