---
name: add-data-source
description: Use when adding a new way to load market data into risk_toolkit (e.g. a database, vendor API, Parquet/S3 files) alongside the existing CSV loader in src/risk_toolkit/data/loader.py.
---

# Add a new data source

`src/risk_toolkit/data/` is the only layer allowed to touch raw I/O. Every
metric and the `Portfolio` class downstream expects plain `pandas.Series`
(prices, indexed by date) or `pandas.DataFrame` (multi-asset returns,
one column per asset) — a new data source must produce exactly those shapes
so it's a drop-in replacement for `load_price_series`.

## Steps

1. **Add a new function or module** next to `loader.py` in
   `src/risk_toolkit/data/` (e.g. `data/vendor_api.py`, or a new function
   in `loader.py` if it's a small variant like reading Parquet instead of
   CSV, or a convenience wrapper like `load_return_series` that composes
   `load_price_series` + `compute_returns`). Match `load_price_series`'s
   contract:
   - Returns a date-sorted `pd.Series` of prices, indexed by date (for a
     single asset), or a `pd.DataFrame` with one column per asset (for
     multi-asset sources feeding `Portfolio`).
   - Accepts `path: str | Path` (or connection/credentials for a DB/API)
     plus column-name overrides the way `load_price_series(path, date_col=,
     price_col=)` does, if applicable.
   - No NaN-filling or metric computation here — leave return calculation to
     `compute_returns()` and validation to the metric functions.

2. **Re-export it** from `src/risk_toolkit/data/__init__.py`, alongside
   `load_price_series` and `compute_returns`, and add it to `__all__`.

3. **Test with synthetic data**, not a live DB/API call. Follow the pattern
   of the existing fixtures in `tests/conftest.py` (deterministic
   `np.random.default_rng(seed=...)` series) — for a DB/API source, mock the
   client/connection so the test never leaves the machine.

4. If the source needs new dependencies (a DB driver, an API SDK), add them
   to both `pyproject.toml` `[project.dependencies]` (or a new optional-deps
   group if it's not always needed) and `requirements.txt` to keep them in
   sync.

5. `docs/architecture.md` already documents "new data sources" as an
   extension point — no need to edit it unless the new source changes the
   shape contract (e.g. introduces intraday/tick data instead of daily
   prices), which is worth flagging explicitly there.
