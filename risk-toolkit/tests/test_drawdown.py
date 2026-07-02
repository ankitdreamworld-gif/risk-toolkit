from risk_toolkit.metrics.drawdown import drawdown_series, max_drawdown


def test_drawdown_series_never_positive(price_series):
    dd = drawdown_series(price_series)
    assert (dd <= 1e-9).all()


def test_max_drawdown_is_non_positive(price_series):
    assert max_drawdown(price_series) <= 0
