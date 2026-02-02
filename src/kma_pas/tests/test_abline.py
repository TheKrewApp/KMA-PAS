"""Tests for abline function (graphs.py)."""

import pytest
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from kma_pas.graphs import abline, setup_plots, plot_scatter
from kma_pas.regression import lm


# ============================================================================
# Basic abline Tests
# ============================================================================

def test_abline_horizontal():
    """Test horizontal line."""
    _, ax = setup_plots()
    line = abline(ax, h=5, color="blue")

    assert line is not None
    # Check that it's a horizontal line (axhline returns Line2D)
    # Just verify the line was created and is blue
    assert line.get_color() == "blue"


def test_abline_vertical():
    """Test vertical line."""
    _, ax = setup_plots()
    line = abline(ax, v=3, color="green")

    assert line is not None
    # Check that it's a vertical line (axvline returns Line2D)
    # Just verify the line was created and is green
    assert line.get_color() == "green"


def test_abline_slope_intercept():
    """Test line with slope and intercept."""
    _, ax = setup_plots()
    ax.set_xlim(0, 10)

    # y = 2 + 3*x
    line = abline(ax, a=2, b=3)

    assert line is not None
    x_data = line.get_xdata()
    y_data = line.get_ydata()

    # Check that it follows y = a + b*x
    for x, y in zip(x_data, y_data):
        assert y == pytest.approx(2 + 3*x)


def test_abline_with_model():
    """Test abline with LinearModel object."""
    # Create data and fit model
    df = pd.DataFrame({
        "x": [1, 2, 3, 4, 5],
        "y": [2, 4, 6, 8, 10]
    })
    model = lm("y ~ x", data=df)

    # Create plot
    _, ax = setup_plots()
    plot_scatter(ax, df["y"], x=df["x"])

    # Add regression line
    line = abline(ax, model=model)

    assert line is not None
    x_data = line.get_xdata()
    y_data = line.get_ydata()

    # Check that line follows model coefficients
    intercept = model.coefficients[0]
    slope = model.coefficients[1]

    for x, y in zip(x_data, y_data):
        assert y == pytest.approx(intercept + slope * x)


# ============================================================================
# Parameter Tests
# ============================================================================

def test_abline_custom_style():
    """Test abline with custom styling."""
    _, ax = setup_plots()

    line = abline(
        ax,
        h=5,
        color="purple",
        linestyle="--",
        linewidth=2.5,
        alpha=0.5,
        label="Reference"
    )

    assert line is not None
    assert line.get_color() == "purple"
    assert line.get_linestyle() == "--"
    assert line.get_linewidth() == 2.5
    assert line.get_alpha() == 0.5
    assert line.get_label() == "Reference"


# ============================================================================
# Error Handling Tests
# ============================================================================

def test_abline_no_parameters():
    """Test that error is raised when no parameters provided."""
    _, ax = setup_plots()

    with pytest.raises(ValueError, match="Must specify one of"):
        abline(ax)


def test_abline_multiple_specifications():
    """Test that error is raised when multiple specifications provided."""
    _, ax = setup_plots()

    with pytest.raises(ValueError, match="Specify only one of"):
        abline(ax, h=5, v=3)

    with pytest.raises(ValueError, match="Specify only one of"):
        abline(ax, a=1, b=2, h=5)


def test_abline_missing_slope():
    """Test that error is raised when intercept provided without slope."""
    _, ax = setup_plots()

    with pytest.raises(ValueError, match="Must specify one of"):
        abline(ax, a=2)


def test_abline_missing_intercept():
    """Test that error is raised when slope provided without intercept."""
    _, ax = setup_plots()

    with pytest.raises(ValueError, match="Must specify one of"):
        abline(ax, b=3)


def test_abline_invalid_model_type():
    """Test that error is raised for invalid model type."""
    _, ax = setup_plots()

    with pytest.raises(TypeError, match="must be a LinearModel object"):
        abline(ax, model="not a model")


def test_abline_multiple_regression_model():
    """Test that error is raised for multiple regression model."""
    # Create multiple regression model
    df = pd.DataFrame({
        "y": [1, 2, 3, 4, 5],
        "x1": [1, 2, 3, 4, 5],
        "x2": [2, 1, 3, 2, 4]
    })
    model = lm("y ~ x1 + x2", data=df)

    _, ax = setup_plots()

    with pytest.raises(ValueError, match="simple linear regression"):
        abline(ax, model=model)


# ============================================================================
# Integration Tests
# ============================================================================

def test_abline_multiple_lines():
    """Test adding multiple lines to same plot."""
    _, ax = setup_plots()
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)

    line1 = abline(ax, h=5, color="red")
    line2 = abline(ax, v=3, color="blue")
    line3 = abline(ax, a=0, b=1, color="green")

    assert line1 is not None
    assert line2 is not None
    assert line3 is not None


def test_abline_with_scatter_plot():
    """Test abline integration with scatter plot."""
    df = pd.DataFrame({
        "x": [1, 2, 3, 4, 5],
        "y": [2.1, 3.9, 6.2, 7.8, 10.1]
    })

    _, ax = setup_plots()
    plot_scatter(ax, df["y"], x=df["x"], xlabel="X", ylabel="Y")

    # Fit model and add line
    model = lm("y ~ x", data=df)
    line = abline(ax, model=model, color="red", label="Regression Line")

    assert line is not None
    assert ax.get_xlabel() == "X"
    assert ax.get_ylabel() == "Y"


def test_abline_preserves_axis_limits():
    """Test that abline doesn't change axis limits."""
    _, ax = setup_plots()

    # Set specific limits
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 50)

    original_xlim = ax.get_xlim()
    original_ylim = ax.get_ylim()

    # Add line
    abline(ax, a=5, b=0.5)

    # Limits should be unchanged
    assert ax.get_xlim() == original_xlim
    assert ax.get_ylim() == original_ylim


def test_abline_real_world_example():
    """Test abline with realistic regression scenario."""
    # Create realistic data
    np.random.seed(42)
    x = np.linspace(0, 10, 50)
    y = 3 + 2*x + np.random.normal(0, 2, 50)

    df = pd.DataFrame({"x": x, "y": y})

    # Fit model
    model = lm("y ~ x", data=df)

    # Create plot
    _, ax = setup_plots()
    plot_scatter(ax, df["y"], x=df["x"], xlabel="X", ylabel="Y",
                 title="Regression Example")

    # Add regression line
    line = abline(ax, model=model, color="red", label="Fitted Line")

    # Add reference lines
    abline(ax, h=0, color="gray", linestyle="--", alpha=0.5)
    abline(ax, v=5, color="gray", linestyle="--", alpha=0.5)

    assert line is not None
    assert ax.get_title() == "Regression Example"


def test_abline_zero_slope():
    """Test abline with zero slope (horizontal through intercept)."""
    _, ax = setup_plots()
    ax.set_xlim(0, 10)

    line = abline(ax, a=5, b=0)

    assert line is not None
    y_data = line.get_ydata()
    # All y values should be the intercept (5)
    assert np.all(np.array(y_data) == pytest.approx(5))


def test_abline_negative_slope():
    """Test abline with negative slope."""
    _, ax = setup_plots()
    ax.set_xlim(0, 10)

    # y = 10 - 2*x
    line = abline(ax, a=10, b=-2)

    assert line is not None
    x_data = line.get_xdata()
    y_data = line.get_ydata()

    # Check that slope is negative
    assert y_data[1] < y_data[0]  # y decreases as x increases

    # Check exact values
    for x, y in zip(x_data, y_data):
        assert y == pytest.approx(10 - 2*x)
