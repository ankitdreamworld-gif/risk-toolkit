# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

A quantitative risk analytics toolkit for hedge fund portfolios: Value-at-Risk,
volatility, drawdown, PnL, and multi-asset portfolio aggregation, built on
pandas/numpy/scipy.

## Commands

```bash
# Setup
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Run the full test suite
pytest

# Run a single test file / test
pytest tests/test_var.py
pytest tests/test_var.py::test_historical_var_basic
```

There is no separate install step needed to run tests: `pyproject.toml` sets
`pythonpath = ["src"]` under `[tool.pytest.ini_options]`, so `import risk_toolkit`
works directly against `src/` without an editable install.

## Architecture

Source lives under `src/risk_toolkit/` (src-layout — the package is not
importable from the repo root, only from an installed/pythonpath-configured
context, so tests exercise it the same way an external consumer would).

Data flows one direction: `data` → `metrics` / `portfolio` → (future) reporting/CLI.

- **`data/`** (`loader.py`) — `load_price_series()` reads a CSV into a
  date-sorted `pd.Series`; `compute_returns()` converts prices to simple or
  log returns. This is the only layer that touches raw I/O.
- **`metrics/`** — pure functions: `Series`/`DataFrame` in, `float`/`Series`
  out. No knowledge of where data came from, which is what makes them
  trivial to unit test with synthetic fixtures instead of real market data.
  - `var.py`: `historical_var`, `parametric_var`, `historical_cvar`
  - `volatility.py`: `realized_volatility`, `rolling_volatility`
    (annualized using `TRADING_DAYS_PER_YEAR = 252` by default)
  - `drawdown.py`: `drawdown_series`, `max_drawdown`
  - `pnl.py`: `daily_pnl` — the one function with strict input validation
    (raises `TypeError`/`ValueError` on non-numeric, NaN/inf, or negative
    prices), since PnL is usually the entry point for external/untrusted data.
- **`portfolio/`** (`portfolio.py`) — `Portfolio` class combines multiple
  asset return `Series` (as columns of a `DataFrame`) into one weighted
  return series via fixed weights. Weights must reference known asset
  columns and sum to 1.0 (validated in `__init__`).

Each subpackage re-exports its public API from `__init__.py`
(`metrics/__init__.py`, `data/__init__.py`, `portfolio/__init__.py`) — import
from the subpackage, not the individual module, e.g.
`from risk_toolkit.metrics import historical_var`.

### Extension points

- New risk metrics: add a module under `src/risk_toolkit/metrics/`, then
  re-export it from `metrics/__init__.py`.
- New data sources (DB, vendor API): add alongside `loader.py` in
  `src/risk_toolkit/data/`, as long as they return the same `pd.Series`/
  `pd.DataFrame` shapes the metrics functions expect.
- Multi-asset/multi-strategy aggregation belongs in `portfolio/`.

## Data directory

`data/raw/` and `data/processed/` are gitignored (contents only — `.gitkeep`
files preserve the folder structure). Don't expect sample data to be present
in a fresh checkout.

## Skills

`.claude/skills/` has project-specific skills for the most common recurring
tasks — invoke them (e.g. `/add-metric`) instead of improvising when the
task matches:

- `add-metric` — scaffold a new metrics function + re-export + test file.
- `add-data-source` — scaffold a new loader under `data/` + re-export.
- `portfolio-risk-report` — run the standard load → returns → Portfolio →
  VaR/CVaR/vol/drawdown pipeline (there's no CLI/reporting layer yet).
- `add-tests-for-metric` — backfill tests for an existing function, matching
  the property-style vs. exhaustive-validation test conventions already in
  `tests/`.
