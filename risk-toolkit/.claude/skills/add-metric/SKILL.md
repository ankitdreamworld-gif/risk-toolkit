---
name: add-metric
description: Use when adding a new risk metric to risk_toolkit (e.g. Sharpe ratio, beta, tracking error, skewness). Scaffolds a module under src/risk_toolkit/metrics/, re-exports it, and writes a matching pytest file.
---

# Add a new risk metric

This project keeps every metric as a **pure function**: `pandas.Series` /
`pandas.DataFrame` in, `float` / `Series` out, no I/O and no knowledge of
where the data came from (see `docs/architecture.md`). Follow that shape.

## Steps

1. **Pick the home module.** If the new metric is a close relative of an
   existing one (another VaR variant, another volatility measure), add it
   to the existing file (`var.py`, `volatility.py`, `drawdown.py`). Otherwise
   create a new file `src/risk_toolkit/metrics/<name>.py`.

2. **Write the function**, matching the existing style
   (`src/risk_toolkit/metrics/var.py`, `volatility.py`, `drawdown.py`):
   - `from __future__ import annotations` at the top.
   - One-line docstring stating what the number means, not restating the
     signature.
   - Only add the long `Args:`/`Returns:`/`Raises:` docstring style (see
     `pnl.py`) if the function does real input validation — most metrics
     don't need it since they operate on already-validated Series/DataFrame
     data.
   - Reuse constants like `TRADING_DAYS_PER_YEAR` from `volatility.py`
     instead of redefining them if annualizing.

3. **Re-export it** from `src/risk_toolkit/metrics/__init__.py`: add the
   import (grouped by source module, alphabetized) and add the name to
   `__all__` (kept alphabetically sorted).

4. **Write a test file** `tests/test_<name>.py`. For a pure numeric metric,
   keep it short and property-based like `tests/test_var.py` or
   `tests/test_volatility.py` — assert direction/bounds/shape, not exact
   floating point values, using the `price_series` / `return_series`
   fixtures from `tests/conftest.py`. Only reach for
   `@pytest.mark.parametrize` and exhaustive edge-case coverage (see
   `tests/test_pnl.py`) if the function has input validation logic worth
   exercising case-by-case.

5. **Run `pytest`** and confirm the new test passes and nothing else broke.

6. If the metric is genuinely new conceptual territory (not a variant of
   VaR/vol/drawdown), consider a short mention in `docs/architecture.md`'s
   extension points section — but don't touch it for routine additions.
