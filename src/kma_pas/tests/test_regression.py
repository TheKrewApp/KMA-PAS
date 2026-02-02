"""Tests for linear regression functions (regression.py)."""

import pytest
import numpy as np
import pandas as pd
from scipy import stats

from kma_pas.regression import lm, LinearModel, _parse_formula


# ============================================================================
# Formula Parsing Tests
# ============================================================================

def test_parse_formula_simple():
    """Test parsing simple formula."""
    response, predictors = _parse_formula("y ~ x")
    assert response == "y"
    assert predictors == "x"


def test_parse_formula_multiple_predictors():
    """Test parsing formula with multiple predictors."""
    response, predictors = _parse_formula("weight ~ height + age")
    assert response == "weight"
    assert predictors == "height + age"


def test_parse_formula_with_spaces():
    """Test parsing formula with extra spaces."""
    response, predictors = _parse_formula("  y  ~  x1 + x2  ")
    assert response == "y"
    assert predictors == "x1 + x2"


def test_parse_formula_invalid_no_tilde():
    """Test parsing invalid formula without tilde."""
    with pytest.raises(ValueError, match="must contain '~'"):
        _parse_formula("y = x")


def test_parse_formula_invalid_multiple_tildes():
    """Test parsing invalid formula with multiple tildes."""
    with pytest.raises(ValueError, match="exactly one '~'"):
        _parse_formula("y ~ x ~ z")


# ============================================================================
# Simple Linear Regression Tests (One Predictor)
# ============================================================================

def test_lm_simple_perfect_fit():
    """Test lm with perfect linear relationship."""
    # y = 2 + 3*x (perfect fit)
    x = pd.Series([1, 2, 3, 4, 5], name="x")
    y = pd.Series([5, 8, 11, 14, 17], name="y")

    model = lm(x=x, y=y)

    # Check coefficients
    np.testing.assert_allclose(model.coefficients[0], 2.0, rtol=1e-10)  # intercept
    np.testing.assert_allclose(model.coefficients[1], 3.0, rtol=1e-10)  # slope

    # Check R-squared (should be 1.0 for perfect fit)
    assert model.r_squared == pytest.approx(1.0, abs=1e-10)

    # Check residuals are essentially zero
    np.testing.assert_allclose(model.residuals, 0.0, atol=1e-10)


def test_lm_simple_with_noise():
    """Test lm with noisy data."""
    np.random.seed(42)
    x = np.arange(1, 101)
    y = 2 + 3 * x + np.random.normal(0, 5, 100)

    model = lm(x=pd.Series(x), y=pd.Series(y))

    # Coefficients should be close to true values
    assert model.coefficients[0] == pytest.approx(2.0, abs=2.0)  # intercept
    assert model.coefficients[1] == pytest.approx(3.0, abs=0.2)  # slope

    # R-squared should be high for strong linear relationship
    assert model.r_squared > 0.95


def test_lm_formula_interface():
    """Test lm using formula interface."""
    df = pd.DataFrame({
        "height": [160, 165, 170, 175, 180],
        "weight": [55, 60, 65, 70, 75]
    })

    model = lm("weight ~ height", data=df)

    # Check that model was fitted
    assert len(model.coefficients) == 2
    assert model.response_name == "weight"
    assert "height" in model.terms

    # Weight increases with height
    assert model.coefficients[1] > 0


def test_lm_formula_vs_direct():
    """Test that formula and direct interfaces give same results."""
    df = pd.DataFrame({
        "x": [1, 2, 3, 4, 5],
        "y": [2, 4, 5, 4, 5]
    })

    model1 = lm("y ~ x", data=df)
    model2 = lm(x=df["x"], y=df["y"])

    # Should give identical coefficients
    np.testing.assert_allclose(model1.coefficients, model2.coefficients)
    np.testing.assert_allclose(model1.residuals, model2.residuals)
    np.testing.assert_allclose(model1.r_squared, model2.r_squared)


# ============================================================================
# Multiple Linear Regression Tests
# ============================================================================

def test_lm_multiple_predictors():
    """Test lm with multiple predictors."""
    np.random.seed(42)
    df = pd.DataFrame({
        "x1": [1, 2, 3, 4, 5, 6],
        "x2": [1, 3, 2, 5, 4, 7]  # Not perfectly collinear with x1
    })
    # y depends on both x1 and x2: y = 1 + 2*x1 + 3*x2 + noise
    df["y"] = 1 + 2*df["x1"] + 3*df["x2"] + np.random.normal(0, 0.1, 6)

    model = lm("y ~ x1 + x2", data=df)

    # Should have 3 coefficients (intercept + 2 slopes)
    assert len(model.coefficients) == 3
    assert "x1" in model.terms
    assert "x2" in model.terms


def test_lm_multiple_predictors_direct():
    """Test lm with multiple predictors using direct interface."""
    np.random.seed(123)
    x = pd.DataFrame({
        "x1": [1, 2, 3, 4, 5],
        "x2": [2, 1, 4, 3, 5]  # Not perfectly collinear with x1
    })
    # y depends on both x1 and x2
    y = pd.Series(1 + 2*x["x1"] + 1.5*x["x2"] + np.random.normal(0, 0.1, 5))

    model = lm(x=x, y=y)

    assert len(model.coefficients) == 3  # intercept + 2 predictors


# ============================================================================
# Model Properties Tests
# ============================================================================

def test_lm_degrees_of_freedom():
    """Test that degrees of freedom are calculated correctly."""
    x = pd.Series(range(10))
    y = pd.Series(range(10))

    model = lm(x=x, y=y)

    # df_residual = n - p (n=10, p=2 for intercept + slope)
    assert model.df_residual == 8
    assert model.rank == 2
    assert model.df_model == 1


def test_lm_residuals_sum_to_zero():
    """Test that residuals sum to approximately zero."""
    np.random.seed(42)
    x = pd.Series(np.random.randn(50))
    y = pd.Series(2 + 3 * x + np.random.randn(50))

    model = lm(x=x, y=y)

    # Residuals should sum to near zero (property of OLS)
    assert np.sum(model.residuals) == pytest.approx(0, abs=1e-10)


def test_lm_fitted_values():
    """Test that fitted values are calculated correctly."""
    x = pd.Series([1, 2, 3, 4, 5])
    y = pd.Series([2, 4, 5, 4, 5])

    model = lm(x=x, y=y)

    # Manually calculate expected fitted values
    expected_fitted = model.coefficients[0] + model.coefficients[1] * x.values
    np.testing.assert_allclose(model.fitted_values, expected_fitted)


# ============================================================================
# Prediction Tests
# ============================================================================

def test_lm_predict_no_newdata():
    """Test prediction on original data."""
    x = pd.Series([1, 2, 3, 4, 5])
    y = pd.Series([2, 4, 5, 4, 5])

    model = lm(x=x, y=y)
    predictions = model.predict()

    # Should return fitted values
    np.testing.assert_allclose(predictions, model.fitted_values)


def test_lm_predict_with_newdata():
    """Test prediction on new data."""
    x = pd.Series([1, 2, 3, 4, 5])
    y = pd.Series([2, 4, 6, 8, 10])

    model = lm(x=x, y=y)

    # Predict for new x values
    new_x = pd.Series([6, 7, 8])
    predictions = model.predict(new_x)

    # Manual calculation: y = intercept + slope * x
    expected = model.coefficients[0] + model.coefficients[1] * new_x.values
    np.testing.assert_allclose(predictions, expected)


def test_lm_predict_confidence_interval():
    """Test prediction with confidence interval."""
    x = pd.Series([1, 2, 3, 4, 5])
    y = pd.Series([2, 4, 6, 8, 10])

    model = lm(x=x, y=y)
    result = model.predict(interval="confidence", level=0.95)

    # Should return DataFrame with fit, lwr, upr
    assert isinstance(result, pd.DataFrame)
    assert "fit" in result.columns
    assert "lwr" in result.columns
    assert "upr" in result.columns

    # lwr should be less than fit, fit less than upr
    assert np.all(result["lwr"] <= result["fit"])
    assert np.all(result["fit"] <= result["upr"])


def test_lm_predict_prediction_interval():
    """Test prediction with prediction interval."""
    x = pd.Series([1, 2, 3, 4, 5])
    y = pd.Series([2, 4, 6, 8, 10])

    model = lm(x=x, y=y)
    result = model.predict(interval="prediction", level=0.95)

    # Prediction intervals should be wider than confidence intervals
    conf = model.predict(interval="confidence", level=0.95)

    assert np.all(result["upr"] - result["lwr"] >= conf["upr"] - conf["lwr"])


# ============================================================================
# Confidence Interval Tests
# ============================================================================

def test_lm_confint():
    """Test confidence intervals for coefficients."""
    np.random.seed(42)
    x = pd.Series(np.arange(1, 51))
    y = pd.Series(2 + 3 * x + np.random.normal(0, 2, 50))

    model = lm(x=x, y=y)
    ci = model.confint(level=0.95)

    # Should return DataFrame with two columns (lower and upper bounds)
    assert isinstance(ci, pd.DataFrame)
    assert ci.shape[0] == 2  # Two coefficients
    assert ci.shape[1] == 2  # Lower and upper bounds

    # True coefficient (3) should likely be in the interval for slope
    assert ci.iloc[1, 0] <= 3 <= ci.iloc[1, 1]


def test_lm_confint_different_levels():
    """Test confidence intervals at different levels."""
    x = pd.Series([1, 2, 3, 4, 5])
    y = pd.Series([2, 4, 6, 8, 10])

    model = lm(x=x, y=y)

    ci_90 = model.confint(level=0.90)
    ci_95 = model.confint(level=0.95)
    ci_99 = model.confint(level=0.99)

    # Higher confidence level = wider interval
    width_90 = ci_90.iloc[1, 1] - ci_90.iloc[1, 0]
    width_95 = ci_95.iloc[1, 1] - ci_95.iloc[1, 0]
    width_99 = ci_99.iloc[1, 1] - ci_99.iloc[1, 0]

    assert width_90 < width_95 < width_99


# ============================================================================
# Summary Output Tests
# ============================================================================

def test_lm_summary(capsys):
    """Test summary output."""
    x = pd.Series([1, 2, 3, 4, 5], name="height")
    y = pd.Series([2, 4, 6, 8, 10], name="weight")

    model = lm(x=x, y=y)
    model.summary()

    # Check that summary was printed
    captured = capsys.readouterr()
    assert "Call:" in captured.out
    assert "Coefficients:" in captured.out
    assert "R-squared" in captured.out
    assert "F-statistic" in captured.out


def test_lm_summary_shows_significance(capsys):
    """Test that summary shows significance stars."""
    np.random.seed(42)
    x = pd.Series(np.arange(1, 101))
    y = pd.Series(2 + 3 * x + np.random.normal(0, 1, 100))

    model = lm(x=x, y=y)
    model.summary()

    captured = capsys.readouterr()
    # Should show significance codes
    assert "***" in captured.out or "**" in captured.out or "*" in captured.out
    assert "Signif. codes:" in captured.out


# ============================================================================
# Edge Cases and Error Handling
# ============================================================================

def test_lm_with_nan_values():
    """Test lm handles NaN values correctly."""
    x = pd.Series([1, 2, np.nan, 4, 5])
    y = pd.Series([2, 4, 6, np.nan, 10])

    model = lm(x=x, y=y)

    # Should fit using only complete cases (3 observations)
    assert len(model.fitted_values) == 3
    assert len(model.residuals) == 3


def test_lm_all_nan():
    """Test lm raises error when all values are NaN."""
    x = pd.Series([np.nan, np.nan, np.nan])
    y = pd.Series([np.nan, np.nan, np.nan])

    with pytest.raises(ValueError, match="No valid observations"):
        lm(x=x, y=y)


def test_lm_invalid_formula():
    """Test lm raises error for invalid formula."""
    df = pd.DataFrame({"x": [1, 2, 3], "y": [2, 4, 6]})

    with pytest.raises(ValueError, match="must contain '~'"):
        lm("y = x", data=df)


def test_lm_missing_variable_in_data():
    """Test lm raises error when variable not in data."""
    df = pd.DataFrame({"x": [1, 2, 3], "y": [2, 4, 6]})

    with pytest.raises(ValueError, match="not found in data"):
        lm("y ~ z", data=df)


def test_lm_no_arguments():
    """Test lm raises error when no arguments provided."""
    with pytest.raises(ValueError, match="Must provide either"):
        lm()


def test_lm_only_formula():
    """Test lm raises error when only formula provided."""
    with pytest.raises(ValueError, match="Must provide either"):
        lm(formula="y ~ x")


def test_lm_collinear_predictors():
    """Test lm handles collinear predictors."""
    # x2 = 2 * x1 (perfect collinearity)
    df = pd.DataFrame({
        "y": [1, 2, 3, 4, 5],
        "x1": [1, 2, 3, 4, 5],
        "x2": [2, 4, 6, 8, 10]
    })

    # Should raise error due to singular matrix
    with pytest.raises(ValueError, match="singular"):
        lm("y ~ x1 + x2", data=df)


# ============================================================================
# Comparison with Known Results
# ============================================================================

def test_lm_against_scipy():
    """Test lm results match scipy.stats.linregress for simple regression."""
    np.random.seed(42)
    x = np.arange(1, 51)
    y = 2 + 3 * x + np.random.normal(0, 2, 50)

    # Our implementation
    model = lm(x=pd.Series(x), y=pd.Series(y))

    # Scipy implementation
    scipy_result = stats.linregress(x, y)

    # Compare coefficients
    assert model.coefficients[0] == pytest.approx(scipy_result.intercept, rel=1e-10)
    assert model.coefficients[1] == pytest.approx(scipy_result.slope, rel=1e-10)
    assert model.r_squared == pytest.approx(scipy_result.rvalue**2, rel=1e-10)


def test_lm_r_squared_bounds():
    """Test that R-squared is always between 0 and 1."""
    np.random.seed(42)

    for _ in range(10):
        x = pd.Series(np.random.randn(30))
        y = pd.Series(np.random.randn(30))

        model = lm(x=x, y=y)

        assert 0 <= model.r_squared <= 1


# ============================================================================
# LinearModel Object Tests
# ============================================================================

def test_linear_model_repr():
    """Test LinearModel string representation."""
    x = pd.Series([1, 2, 3])
    y = pd.Series([2, 4, 6])

    model = lm(x=x, y=y)

    repr_str = repr(model)
    assert "LinearModel" in repr_str
    assert "coefficients" in repr_str


def test_linear_model_attributes():
    """Test LinearModel has all expected attributes."""
    x = pd.Series([1, 2, 3, 4, 5])
    y = pd.Series([2, 4, 6, 8, 10])

    model = lm(x=x, y=y)

    # Check all expected attributes exist
    assert hasattr(model, "coefficients")
    assert hasattr(model, "residuals")
    assert hasattr(model, "fitted_values")
    assert hasattr(model, "r_squared")
    assert hasattr(model, "adj_r_squared")
    assert hasattr(model, "residual_std_error")
    assert hasattr(model, "terms")
    assert hasattr(model, "df_residual")
    assert hasattr(model, "rank")
    assert hasattr(model, "std_errors")
    assert hasattr(model, "t_values")
    assert hasattr(model, "p_values")
    assert hasattr(model, "f_statistic")
    assert hasattr(model, "f_pvalue")


# ============================================================================
# Statistical Properties Tests
# ============================================================================

def test_lm_f_statistic_significance():
    """Test F-statistic for significant relationship."""
    np.random.seed(42)
    # Strong linear relationship
    x = pd.Series(np.arange(1, 101))
    y = pd.Series(2 + 3 * x + np.random.normal(0, 1, 100))

    model = lm(x=x, y=y)

    # F-statistic should be significant
    assert model.f_pvalue < 0.05
    assert model.f_statistic > 1


def test_lm_t_statistics():
    """Test t-statistics for coefficients."""
    np.random.seed(42)
    x = pd.Series(np.arange(1, 51))
    y = pd.Series(2 + 3 * x + np.random.normal(0, 1, 50))

    model = lm(x=x, y=y)

    # Slope should be significantly different from zero
    assert model.p_values[1] < 0.05
    assert abs(model.t_values[1]) > 2  # Roughly |t| > 2 for significance


def test_lm_adjusted_r_squared():
    """Test adjusted R-squared is less than or equal to R-squared."""
    np.random.seed(42)
    x = pd.Series(np.random.randn(30))
    y = pd.Series(np.random.randn(30))

    model = lm(x=x, y=y)

    # Adjusted R-squared should be <= R-squared
    assert model.adj_r_squared <= model.r_squared
