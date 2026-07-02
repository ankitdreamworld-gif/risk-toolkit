"""Portfolio aggregation of multiple asset return series."""

from __future__ import annotations

import pandas as pd


class Portfolio:
    """A fixed-weight collection of assets, producing a combined return series."""

    def __init__(self, returns: pd.DataFrame, weights: dict[str, float]):
        missing = set(weights) - set(returns.columns)
        if missing:
            raise ValueError(f"Weights reference unknown assets: {missing}")
        if abs(sum(weights.values()) - 1.0) > 1e-6:
            raise ValueError("Portfolio weights must sum to 1.0")

        self.returns = returns[list(weights)]
        self.weights = pd.Series(weights)

    @property
    def portfolio_returns(self) -> pd.Series:
        """Weighted sum of asset returns for each period."""
        return self.returns.mul(self.weights, axis=1).sum(axis=1)
