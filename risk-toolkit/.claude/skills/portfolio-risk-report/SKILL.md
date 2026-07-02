---
name: portfolio-risk-report
description: Use when asked to compute or print a risk report for a portfolio or set of assets — load prices, build returns, aggregate into a Portfolio, and report VaR/CVaR/volatility/drawdown. There is no CLI/reporting layer yet, so this defines the standard pipeline to hand-run.
---

# Portfolio risk report

There's no reporting/CLI layer in this repo yet (`docs/architecture.md` lists
it as future work), so "give me a risk report" means composing the existing
pieces in the standard order. Always follow this pipeline rather than
inventing a new one:

```python
from risk_toolkit.data import load_price_series, compute_returns
from risk_toolkit.metrics import (
    historical_var, historical_cvar, parametric_var,
    realized_volatility, max_drawdown,
)
from risk_toolkit.portfolio import Portfolio

# 1. Load one price series per asset (data/raw/<asset>.csv or wherever it lives)
prices = {name: load_price_series(path) for name, path in asset_paths.items()}

# 2. Convert each to returns, then assemble into one DataFrame (outer-join on date,
#    since compute_returns() drops the first row of each series independently)
returns = pd.DataFrame({name: compute_returns(p) for name, p in prices.items()})

# 3. Aggregate with fixed weights (must sum to 1.0, keys must match returns.columns)
portfolio = Portfolio(returns, weights=weights)
port_returns = portfolio.portfolio_returns

# 4. Report metrics at the portfolio level
historical_var(port_returns, confidence=0.95)
historical_cvar(port_returns, confidence=0.95)
parametric_var(port_returns, confidence=0.95)
realized_volatility(port_returns)
# max_drawdown() needs a *price* series, not returns — reconstruct a synthetic
# NAV series from port_returns: (1 + port_returns).cumprod()
max_drawdown((1 + port_returns).cumprod())
```

## How to deliver it

- **One-off question** ("what's the VaR of this portfolio?") — run the
  pipeline directly (e.g. via a short inline script or the IDE code
  execution tool), print the numbers, don't leave files behind.
- **Recurring/reusable ask** ("I want to keep re-running this") — write it as
  a real script under a new top-level `scripts/` directory (create it if it
  doesn't exist), e.g. `scripts/portfolio_risk_report.py`, structured as a
  `main()` with the asset paths/weights as parameters at the top or as
  simple argparse flags. Don't add a dependency on a CLI framework beyond
  argparse without asking — `requirements.txt`/`pyproject.toml` only have
  pandas/numpy/scipy/pytest today.

## Gotchas

- `load_price_series` expects columns named `date`/`price` by default —
  pass `date_col=`/`price_col=` overrides for differently-shaped CSVs
  instead of renaming columns yourself.
- `compute_returns` drops the first (NaN) row of *each* series before you
  combine them into a DataFrame — if asset histories start on different
  dates, align/reindex before building `Portfolio`, since `Portfolio`
  does no date alignment itself (it just does `returns[list(weights)]`).
- `Portfolio.__init__` raises `ValueError` if weights don't sum to 1.0
  (tolerance `1e-6`) or reference a column not in `returns` — surface that
  error rather than silently normalizing weights.
- Report VaR/CVaR as the positive loss-magnitude convention the functions
  already use (`historical_var` returns a positive number for a loss); don't
  flip the sign when presenting results.
