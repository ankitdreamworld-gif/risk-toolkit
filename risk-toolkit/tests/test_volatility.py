from risk_toolkit.metrics.volatility import realized_volatility, rolling_volatility


def test_realized_volatility_positive(return_series):
    vol = realized_volatility(return_series)
    assert vol > 0


def test_rolling_volatility_length(return_series):
    window = 21
    rolling = rolling_volatility(return_series, window=window)
    assert len(rolling) == len(return_series) - window + 1
