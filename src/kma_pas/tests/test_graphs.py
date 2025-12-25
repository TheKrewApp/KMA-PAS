import pandas as pd
import numpy as np
import matplotlib
import matplotlib.pyplot as plt
from pandas._testing import Series
from kma_pas.graphs import (
    setup_plots,
    plot_bar,
    plot_pie,
    plot_hist,
    plot_line,
    plot_scatter,
    plot_box,
    plot_distribution,
    plot_poly,
)

matplotlib.use("Agg")


def test_setup_plots():
    """Test setup_plots function."""
    fig, axes = setup_plots(1, 1, (8, 6))
    assert fig is not None
    assert axes is not None
    plt.close(fig)


def test_setup_plots_multiple():
    """Test setup_plots with multiple subplots."""
    fig, axes = setup_plots(2, 2, (10, 8))
    assert fig is not None
    assert axes is not None
    assert len(axes) == 2
    assert len(axes[0]) == 2
    plt.close(fig)


def test_plot_bar_basic():
    """Test plot_bar with basic data."""
    fig, ax = plt.subplots(1, 1)
    labels = ["A", "B", "C"]
    values = pd.Series([10, 20, 15])
    plot_bar(ax, labels, values, title="Test Bar", xlabel="X", ylabel="Y")
    assert ax.get_title() == "Test Bar"
    assert ax.get_xlabel() == "X"
    assert ax.get_ylabel() == "Y"
    plt.close(fig)


def test_plot_bar_with_values():
    """Test plot_bar with value labels."""
    fig, ax = plt.subplots(1, 1)
    labels = ["A", "B"]
    values = [10, 20]
    plot_bar(ax, labels, values, show_values=True)
    plt.close(fig)


def test_plot_bar_with_na():
    """Test plot_bar with NA values."""
    fig, ax = plt.subplots(1, 1)
    labels = ["A", "B", "C"]
    values = pd.Series([10, np.nan, 15])
    plot_bar(ax, labels, values)
    plt.close(fig)


def test_plot_pie_basic():
    """Test plot_pie with basic data."""
    fig, ax = plt.subplots(1, 1)
    labels = ["A", "B", "C"]
    values = pd.Series([30, 50, 20])
    plot_pie(ax, labels, values, title="Test Pie", colors=["red", "blue", "green"])
    assert ax.get_title() == "Test Pie"
    plt.close(fig)


def test_plot_pie_with_values():
    """Test plot_pie with absolute values."""
    fig, ax = plt.subplots(1, 1)
    labels = ["A", "B"]
    values = [40, 60]
    plot_pie(ax, labels, values, show_values=True, colors=["red", "blue"])
    plt.close(fig)


def test_plot_pie_custom_colors():
    """Test plot_pie with custom colors."""
    fig, ax = plt.subplots(1, 1)
    labels = ["A", "B"]
    values = pd.Series([50, 50])
    plot_pie(ax, labels, values, colors=["red", "blue"])
    plt.close(fig)


def test_plot_hist_basic():
    """Test plot_hist with basic data."""
    fig, ax = plt.subplots(1, 1)
    data = pd.Series([1, 2, 2, 3, 3, 3, 4, 4, 5])
    plot_hist(ax, data, breaks=5, title="Test Histogram", xlabel="Value")
    assert ax.get_title() == "Test Histogram"
    assert ax.get_xlabel() == "Value"
    plt.close(fig)


def test_plot_hist_with_na():
    """Test plot_hist with NA values."""
    fig, ax = plt.subplots(1, 1)
    data = pd.Series([1, np.nan, 2, 3, np.nan, 4])
    plot_hist(ax, data, breaks=3)
    plt.close(fig)


def test_plot_hist_custom_breaks():
    """Test plot_hist with custom break_type."""
    fig, ax = plt.subplots(1, 1)
    data = pd.Series([1, 2, 3, 4, 5, 6])
    plot_hist(ax, data, breaks=4, break_type="sturges")
    plt.close(fig)


def test_plot_line_basic():
    """Test plot_line with basic data."""
    fig, ax = plt.subplots(1, 1)
    x = pd.Series([1, 2, 3, 4])
    y = pd.Series([2, 4, 6, 8])
    plot_line(ax, x, y, title="Test Line", xlabel="X", ylabel="Y")
    assert ax.get_title() == "Test Line"
    plt.close(fig)


def test_plot_line_custom_style():
    """Test plot_line with custom style."""
    fig, ax = plt.subplots(1, 1)
    x = pd.Series([1, 2, 3])
    y = pd.Series([1, 4, 9])
    plot_line(ax, x, y, color="red", linestyle="--")
    plt.close(fig)


def test_plot_scatter_basic():
    """Test plot_scatter with basic data."""
    fig, ax = plt.subplots(1, 1)
    x = pd.Series([1, 2, 3, 4])
    y = pd.Series([1, 4, 9, 16])
    plot_scatter(ax, x, y, title="Test Scatter", xlabel="X", ylabel="Y")
    assert ax.get_title() == "Test Scatter"
    plt.close(fig)


def test_plot_scatter_custom_color():
    """Test plot_scatter with custom color."""
    fig, ax = plt.subplots(1, 1)
    x = pd.Series([1, 2, 3])
    y = pd.Series([3, 2, 1])
    plot_scatter(ax, x, y, color="green")
    plt.close(fig)


def test_plot_box_basic():
    """Test plot_box with basic data."""
    fig, ax = plt.subplots(1, 1)
    data = pd.Series([1, 2, 3, 4, 5, 6, 7, 8, 9])
    plot_box(ax, data, title="Test Box", ylabel="Values")
    assert ax.get_title() == "Test Box"
    plt.close(fig)


def test_plot_box_with_na():
    """Test plot_box with NA values."""
    fig, ax = plt.subplots(1, 1)
    data = pd.Series([1, np.nan, 2, 3, np.nan, 4, 5])
    plot_box(ax, data)
    plt.close(fig)


def test_plot_box_with_desc():
    """Test plot_box with descriptive statistics displayed."""
    fig, ax = plt.subplots(1, 1)
    data = pd.Series([1, 2, 3, 4, 5, 6, 7, 8, 9])
    plot_box(ax, data, show_desc=True)
    # Should display min, Q1, median, Q3, max on the plot
    plt.close(fig)


def test_plot_distribution_basic():
    """Test plot_distribution with basic data."""
    fig, ax = plt.subplots(1, 1)
    data = pd.Series(np.random.randn(100))
    plot_distribution(ax, data, bins=20, title="Test Distribution")
    assert ax.get_title() == "Test Distribution"
    plt.close(fig)


def test_plot_distribution_custom_params():
    """Test plot_distribution with custom parameters."""
    fig, ax = plt.subplots(1, 1)
    data = pd.Series([1, 2, 2, 3, 3, 3, 4, 4, 5])
    plot_distribution(ax, data, bins=5, color="purple", edgecolor="yellow")
    plt.close(fig)


def test_plot_poly_basic():
    """Test plot_frequency_polygon with basic data."""
    fig, ax = plt.subplots(1, 1)
    labels = ["A", "B", "C", "D"]
    values = pd.Series([10, 20, 15, 25])
    plot_poly(ax, labels, values, title="Test Polygon", xlabel="X", ylabel="Y")
    assert ax.get_title() == "Test Polygon"
    plt.close(fig)


def test_plot_poly_with_na():
    """Test plot_frequency_polygon with NA values."""
    fig, ax = plt.subplots(1, 1)
    labels = ["A", "B", "C", "D", "E"]
    values = pd.Series([10, None, None, 15, 20])
    plot_poly(ax, labels, values)
    # Should plot line from A to D to E, skipping B and C
    plt.close(fig)


def test_plot_poly_all_labels_shown():
    """Test plot_poly shows all labels including None positions."""
    fig, ax = plt.subplots(1, 1)
    labels = [1, 2, 3, 4, 5]
    values = pd.Series([10, None, None, 15, 20])
    plot_poly(ax, labels, values)
    # All x positions should exist, even for None values
    plt.close(fig)


def test_plot_poly_custom_style():
    """Test plot_frequency_polygon with custom style."""
    fig, ax = plt.subplots(1, 1)
    labels = [1, 2, 3]
    values = pd.Series([5, 10, 5])
    plot_poly(ax, labels, values, color="red", stem_color="blue", marker="o")
    plt.close(fig)
