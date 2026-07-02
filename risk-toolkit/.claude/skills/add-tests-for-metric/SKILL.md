---
name: add-tests-for-metric
description: Use when an existing function in risk_toolkit lacks test coverage and you want to add tests that match this project's conventions — property-style tests for pure metrics, exhaustive parametrized tests for functions with input validation.
---

# Add tests for an existing function

This repo uses two distinct test styles depending on what the function does.
Pick the one that matches, don't default to one for everything.

## Pure numeric metrics (VaR, volatility, drawdown, ...)

See `tests/test_var.py`, `tests/test_volatility.py`, `tests/test_drawdown.py`.
These are short and assert **properties**, not exact floating-point values:

- Sign/direction (e.g. `historical_var(...) > 0`, `max_drawdown(...) <= 0`)
- Relationships between functions (e.g. `historical_cvar >= historical_var`)
- Shape/length invariants for Series-returning functions (e.g.
  `len(rolling_volatility(returns, window=w)) == len(returns) - w + 1`)

Use the shared fixtures from `tests/conftest.py` (`price_series`,
`return_series`) instead of hand-rolling new synthetic data — they're
deterministic (`np.random.default_rng(seed=42)`) so tests are reproducible.
Only add a new fixture to `conftest.py` if the existing ones can't express
the case (e.g. you need a series with a known, engineered drawdown).

## Functions with real input validation (e.g. daily_pnl)

See `tests/test_pnl.py`. When a function validates types/finiteness/sign
(like `daily_pnl`'s `TypeError`/`ValueError` checks), test it exhaustively:

- A `@pytest.mark.parametrize` table of correctness cases with descriptive
  `ids=[...]` (long/short, gain/loss, zero, fractional, large numbers).
- A dedicated parametrized test per invalid input class (non-numeric types,
  bools — since `bool` is a `int` subclass in Python and needs an explicit
  reject —, NaN/inf, negative values), asserting both the exception type and
  that the message names the offending parameter (`match="yesterday_price"`).
- Precedence tests when multiple validations could fire (e.g. type error
  should win over value error — see
  `test_daily_pnl_type_error_takes_precedence_over_value_error`).

## Steps

1. Read the target function and classify it: pure metric vs. validated
   input function.
2. Create/extend `tests/test_<module>.py` matching the corresponding style
   above.
3. Run `pytest tests/test_<module>.py -v` and confirm new tests pass and
   actually fail if you temporarily break the implementation (sanity-check
   the test isn't vacuous).
4. Run the full `pytest` suite before finishing.
