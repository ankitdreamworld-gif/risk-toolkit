"""Comprehensive tests for risk_toolkit.metrics.pnl.daily_pnl."""

import math

import pytest

from risk_toolkit.metrics.pnl import daily_pnl


# ---------------------------------------------------------------------------
# Correctness: price/quantity combinations
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    "yesterday_price, today_price, quantity, expected",
    [
        (100.0, 105.0, 10, 50.0),  # long, price up -> gain
        (100.0, 95.0, 10, -50.0),  # long, price down -> loss
        (100.0, 95.0, -10, 50.0),  # short, price down -> gain
        (100.0, 105.0, -10, -50.0),  # short, price up -> loss
        (100.0, 100.0, 10, 0.0),  # flat price -> zero pnl
        (100.0, 105.0, 0, 0.0),  # zero quantity -> zero pnl
        (0.0, 0.0, 10, 0.0),  # both prices zero (edge of allowed domain)
        (0.0, 10.0, 5, 50.0),  # yesterday price zero
        (100.5, 102.75, 4, 9.0),  # fractional prices
        (100.0, 105.0, 2.5, 12.5),  # fractional quantity
        (1_000_000.0, 1_000_500.0, 1_000, 500_000.0),  # large numbers
        (100, 105, 10, 50.0),  # all-int inputs still work
    ],
    ids=[
        "long-gain",
        "long-loss",
        "short-gain",
        "short-loss",
        "flat-price",
        "zero-quantity",
        "both-prices-zero",
        "yesterday-price-zero",
        "fractional-prices",
        "fractional-quantity",
        "large-numbers",
        "int-inputs",
    ],
)
def test_daily_pnl_computes_expected_value(yesterday_price, today_price, quantity, expected):
    assert daily_pnl(yesterday_price, today_price, quantity) == pytest.approx(expected)


def test_daily_pnl_floating_point_precision():
    result = daily_pnl(yesterday_price=0.1, today_price=0.2, quantity=3)
    assert result == pytest.approx(0.3, rel=1e-9)


def test_daily_pnl_accepts_keyword_arguments():
    assert daily_pnl(yesterday_price=50.0, today_price=52.0, quantity=100) == 200.0


# ---------------------------------------------------------------------------
# Type validation: each parameter rejects non-numeric / bool values
# ---------------------------------------------------------------------------

NON_NUMERIC_VALUES = ["100", None, [100], {"a": 1}, (1, 2), 1 + 2j, b"100"]
BOOL_VALUES = [True, False]


@pytest.mark.parametrize("bad_value", NON_NUMERIC_VALUES, ids=[type(v).__name__ for v in NON_NUMERIC_VALUES])
def test_daily_pnl_rejects_non_numeric_yesterday_price(bad_value):
    with pytest.raises(TypeError, match="yesterday_price"):
        daily_pnl(bad_value, 100.0, 10)


@pytest.mark.parametrize("bad_value", NON_NUMERIC_VALUES, ids=[type(v).__name__ for v in NON_NUMERIC_VALUES])
def test_daily_pnl_rejects_non_numeric_today_price(bad_value):
    with pytest.raises(TypeError, match="today_price"):
        daily_pnl(100.0, bad_value, 10)


@pytest.mark.parametrize("bad_value", NON_NUMERIC_VALUES, ids=[type(v).__name__ for v in NON_NUMERIC_VALUES])
def test_daily_pnl_rejects_non_numeric_quantity(bad_value):
    with pytest.raises(TypeError, match="quantity"):
        daily_pnl(100.0, 105.0, bad_value)


@pytest.mark.parametrize("bad_value", BOOL_VALUES)
def test_daily_pnl_rejects_bool_yesterday_price(bad_value):
    with pytest.raises(TypeError, match="yesterday_price"):
        daily_pnl(bad_value, 100.0, 10)


@pytest.mark.parametrize("bad_value", BOOL_VALUES)
def test_daily_pnl_rejects_bool_today_price(bad_value):
    with pytest.raises(TypeError, match="today_price"):
        daily_pnl(100.0, bad_value, 10)


@pytest.mark.parametrize("bad_value", BOOL_VALUES)
def test_daily_pnl_rejects_bool_quantity(bad_value):
    with pytest.raises(TypeError, match="quantity"):
        daily_pnl(100.0, 105.0, bad_value)


# ---------------------------------------------------------------------------
# Finiteness validation: NaN / +inf / -inf rejected for every parameter
# ---------------------------------------------------------------------------

NON_FINITE_VALUES = [math.nan, math.inf, -math.inf]
NON_FINITE_IDS = ["nan", "inf", "-inf"]


@pytest.mark.parametrize("bad_value", NON_FINITE_VALUES, ids=NON_FINITE_IDS)
def test_daily_pnl_rejects_non_finite_yesterday_price(bad_value):
    with pytest.raises(ValueError, match="yesterday_price"):
        daily_pnl(bad_value, 100.0, 10)


@pytest.mark.parametrize("bad_value", NON_FINITE_VALUES, ids=NON_FINITE_IDS)
def test_daily_pnl_rejects_non_finite_today_price(bad_value):
    with pytest.raises(ValueError, match="today_price"):
        daily_pnl(100.0, bad_value, 10)


@pytest.mark.parametrize("bad_value", NON_FINITE_VALUES, ids=NON_FINITE_IDS)
def test_daily_pnl_rejects_non_finite_quantity(bad_value):
    with pytest.raises(ValueError, match="quantity"):
        daily_pnl(100.0, 105.0, bad_value)


# ---------------------------------------------------------------------------
# Sign validation: prices must be non-negative; quantity may be negative
# ---------------------------------------------------------------------------


def test_daily_pnl_rejects_negative_yesterday_price():
    with pytest.raises(ValueError, match="yesterday_price"):
        daily_pnl(-100.0, 105.0, 10)


def test_daily_pnl_rejects_negative_today_price():
    with pytest.raises(ValueError, match="today_price"):
        daily_pnl(100.0, -105.0, 10)


def test_daily_pnl_allows_negative_quantity():
    # Negative quantity represents a short position and is valid.
    assert daily_pnl(100.0, 105.0, -10) == -50.0


def test_daily_pnl_type_error_takes_precedence_over_value_error():
    # A non-numeric yesterday_price should raise TypeError even if
    # other arguments are also invalid.
    with pytest.raises(TypeError):
        daily_pnl("bad", -100.0, math.nan)
