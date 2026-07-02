from risk_toolkit.metrics.var import historical_cvar, historical_var, parametric_var


def test_historical_var_is_positive(return_series):
    var = historical_var(return_series, confidence=0.95)
    assert var > 0


def test_parametric_var_is_positive(return_series):
    var = parametric_var(return_series, confidence=0.95)
    assert var > 0


def test_cvar_is_at_least_var(return_series):
    var = historical_var(return_series, confidence=0.95)
    cvar = historical_cvar(return_series, confidence=0.95)
    assert cvar >= var
