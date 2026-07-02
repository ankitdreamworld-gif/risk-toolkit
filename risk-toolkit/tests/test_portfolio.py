import pandas as pd
import pytest

from risk_toolkit.portfolio.portfolio import Portfolio


def test_portfolio_returns_weighted_average():
    returns = pd.DataFrame(
        {
            "A": [0.01, 0.02, -0.01],
            "B": [0.00, 0.01, 0.03],
        }
    )
    portfolio = Portfolio(returns, weights={"A": 0.5, "B": 0.5})
    expected = returns.mean(axis=1)
    pd.testing.assert_series_equal(
        portfolio.portfolio_returns, expected, check_names=False
    )


def test_portfolio_rejects_bad_weights():
    returns = pd.DataFrame({"A": [0.01], "B": [0.02]})
    with pytest.raises(ValueError):
        Portfolio(returns, weights={"A": 0.5, "B": 0.6})
