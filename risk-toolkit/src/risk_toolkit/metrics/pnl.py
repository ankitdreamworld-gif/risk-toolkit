"""Daily profit and loss (PnL) calculation."""

from __future__ import annotations

import math


def daily_pnl(yesterday_price: float, today_price: float, quantity: float) -> float:
    """Compute the daily profit and loss for a position.

    PnL = (today_price - yesterday_price) * quantity

    Args:
        yesterday_price: Prior day's price. Must be a finite, non-negative number.
        today_price: Today's price. Must be a finite, non-negative number.
        quantity: Position size (positive for long, negative for short).
            Must be a finite number.

    Returns:
        The daily PnL.

    Raises:
        TypeError: If any input is not an int or float.
        ValueError: If any input is NaN/infinite, or a price is negative.
    """
    for name, value in (
        ("yesterday_price", yesterday_price),
        ("today_price", today_price),
        ("quantity", quantity),
    ):
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise TypeError(f"{name} must be a number, got {type(value).__name__}")
        if math.isnan(value) or math.isinf(value):
            raise ValueError(f"{name} must be finite, got {value}")

    if yesterday_price < 0:
        raise ValueError(f"yesterday_price must be non-negative, got {yesterday_price}")
    if today_price < 0:
        raise ValueError(f"today_price must be non-negative, got {today_price}")

    return (today_price - yesterday_price) * quantity
