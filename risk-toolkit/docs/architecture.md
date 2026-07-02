# Architecture

## Layout

The package uses a `src/` layout so the installable code (`src/risk_toolkit/`)
is never accidentally importable from the repo root via a relative path —
tests exercise the package the same way an external consumer would.

```
risk_toolkit/
├── data/        # loading raw prices, converting to returns
├── metrics/     # pure functions: VaR, volatility, drawdown
└── portfolio/   # combines multiple asset return series into one
```

## Layering

Data flows in one direction: `data` → `metrics` / `portfolio` → (future)
reporting or CLI layers. `metrics` functions are pure (Series/DataFrame in,
float/Series out) and have no knowledge of where the data came from, which
keeps them trivial to unit test with synthetic fixtures instead of real
market data.

## Extension points

- New risk metrics go in `src/risk_toolkit/metrics/` as a new module, then
  get re-exported from `metrics/__init__.py`.
- New data sources (a database, a vendor API) go in `src/risk_toolkit/data/`
  as alternatives to `loader.py`, as long as they return the same
  `pandas.Series`/`DataFrame` shapes the metrics functions expect.
- Multi-asset, multi-strategy aggregation belongs in `portfolio/`.
