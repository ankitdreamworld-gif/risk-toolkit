# Risk Toolkit

Quantitative risk analytics toolkit for hedge fund portfolios: Value-at-Risk,
volatility, drawdown, and portfolio-level aggregation.

## Project layout

```
risk-toolkit/
├── src/risk_toolkit/     # installable package
│   ├── data/              # loading prices, computing returns
│   ├── metrics/           # VaR, volatility, drawdown
│   └── portfolio/         # multi-asset portfolio aggregation
├── tests/                 # pytest test suite
├── docs/                  # architecture notes
├── data/
│   ├── raw/                # untouched source data (gitignored)
│   └── processed/          # cleaned/derived data (gitignored)
├── requirements.txt
├── pyproject.toml
└── .gitignore
```

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Usage

```python
from risk_toolkit.data import load_price_series, compute_returns
from risk_toolkit.metrics import historical_var, historical_cvar, realized_volatility, max_drawdown

prices = load_price_series("data/raw/spx.csv")
returns = compute_returns(prices)

historical_var(returns, confidence=0.95)
historical_cvar(returns, confidence=0.95)
realized_volatility(returns)
max_drawdown(prices)
```

## Testing

```bash
pytest
```

`pyproject.toml` configures pytest with `pythonpath = ["src"]`, so tests can
`import risk_toolkit` directly without an editable install.
