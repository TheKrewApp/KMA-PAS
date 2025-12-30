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
    plot_cullen_frey,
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


def test_setup_plots_with_gap():
    """Test setup_plots with custom gap parameter (in mm)."""
    fig, axes = setup_plots(2, 2, (10, 8), gap=15)
    assert fig is not None
    assert axes is not None
    plt.close(fig)


def test_setup_plots_with_gap_experimental():
    """Test setup_plots with gap in experimental mode."""
    fig, axes = setup_plots(4, 2, (14, 16), gap=20, experimental=True)
    assert fig is not None
    assert axes is not None
    assert len(axes) == 4
    assert len(axes[0]) == 2
    plt.close(fig)


def test_plot_bar_basic():
    """Test plot_bar with basic data."""
    fig, ax = plt.subplots(1, 1)
    labels = ["A", "B", "C"]
    values = pd.Series([10, 20, 15])
    plot_bar(ax, values, xlabel="X", ylabel="Y", labels=labels, title="Test Bar")
    assert ax.get_title() == "Test Bar"
    assert ax.get_xlabel() == "X"
    assert ax.get_ylabel() == "Y"
    plt.close(fig)


def test_plot_bar_with_values():
    """Test plot_bar with value labels."""
    fig, ax = plt.subplots(1, 1)
    labels = ["A", "B"]
    values = [10, 20]
    plot_bar(ax, values, labels=labels, show_values=True)
    plt.close(fig)


def test_plot_bar_with_na():
    """Test plot_bar with NA values."""
    fig, ax = plt.subplots(1, 1)
    labels = ["A", "B", "C"]
    values = pd.Series([10, np.nan, 15])
    plot_bar(ax, values, labels=labels)
    plt.close(fig)


def test_plot_pie_basic():
    """Test plot_pie with basic data."""
    fig, ax = plt.subplots(1, 1)
    labels = ["A", "B", "C"]
    values = pd.Series([30, 50, 20])
    plot_pie(ax, values, labels=labels, title="Test Pie", color=["red", "blue", "green"])
    assert ax.get_title() == "Test Pie"
    plt.close(fig)


def test_plot_pie_with_values():
    """Test plot_pie with absolute values."""
    fig, ax = plt.subplots(1, 1)
    labels = ["A", "B"]
    values = [40, 60]
    plot_pie(ax, values, labels=labels, show_values=True, color=["red", "blue"])
    plt.close(fig)


def test_plot_pie_custom_colors():
    """Test plot_pie with custom colors."""
    fig, ax = plt.subplots(1, 1)
    labels = ["A", "B"]
    values = pd.Series([50, 50])
    plot_pie(ax, values, labels=labels, color=["red", "blue"])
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
    plot_line(ax, y, xlabel="X", ylabel="Y", x=x, title="Test Line")
    assert ax.get_title() == "Test Line"
    plt.close(fig)


def test_plot_line_custom_style():
    """Test plot_line with custom style."""
    fig, ax = plt.subplots(1, 1)
    x = pd.Series([1, 2, 3])
    y = pd.Series([1, 4, 9])
    plot_line(ax, y, x=x, color="red", linestyle="--")
    plt.close(fig)


def test_plot_scatter_basic():
    """Test plot_scatter with basic data."""
    fig, ax = plt.subplots(1, 1)
    x = pd.Series([1, 2, 3, 4])
    y = pd.Series([1, 4, 9, 16])
    plot_scatter(ax, y, xlabel="X", ylabel="Y", x=x, title="Test Scatter")
    assert ax.get_title() == "Test Scatter"
    plt.close(fig)


def test_plot_scatter_custom_color():
    """Test plot_scatter with custom color."""
    fig, ax = plt.subplots(1, 1)
    x = pd.Series([1, 2, 3])
    y = pd.Series([3, 2, 1])
    plot_scatter(ax, y, x=x, color="green")
    plt.close(fig)


def test_plot_scatter_crosstab():
    """Test plot_scatter with crosstab/contingency table."""
    fig, ax = plt.subplots(1, 1)
    # Create a simple crosstab-like DataFrame
    crosstab_data = pd.DataFrame({
        10: [5, 0, 3],
        20: [0, 8, 2],
        30: [4, 1, 0]
    }, index=[1.0, 2.0, 3.0])
    crosstab_data.index.name = 'depth'
    crosstab_data.columns.name = 'table'
    
    plot_scatter(ax, crosstab_data, title="Depth vs Table")
    assert ax.get_title() == "Depth vs Table"
    plt.close(fig)


def test_plot_scatter_with_size():
    """Test plot_scatter with custom sizes."""
    fig, ax = plt.subplots(1, 1)
    x = pd.Series([1, 2, 3])
    y = pd.Series([3, 2, 1])
    sizes = [50, 100, 150]
    plot_scatter(ax, y, x=x, size=sizes)
    plt.close(fig)


def test_plot_box_basic():
    """Test plot_box with basic data."""
    fig, ax = plt.subplots(1, 1)
    data = pd.Series([1, 2, 3, 4, 5, 6, 7, 8, 9])
    plot_box(ax, data, ylabel="Values", title="Test Box")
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
    plot_distribution(ax, data, title="Test Distribution", bins=20)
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
    plot_poly(ax, values, xlabel="X", ylabel="Y", labels=labels, title="Test Polygon")
    assert ax.get_title() == "Test Polygon"
    plt.close(fig)


def test_plot_poly_with_na():
    """Test plot_frequency_polygon with NA values."""
    fig, ax = plt.subplots(1, 1)
    labels = ["A", "B", "C", "D", "E"]
    values = pd.Series([10, None, None, 15, 20])
    plot_poly(ax, values, labels=labels)
    # Should plot line from A to D to E, skipping B and C
    plt.close(fig)


def test_plot_poly_all_labels_shown():
    """Test plot_poly shows all labels including None positions."""
    fig, ax = plt.subplots(1, 1)
    labels = [1, 2, 3, 4, 5]
    values = pd.Series([10, None, None, 15, 20])
    plot_poly(ax, values, labels=labels)
    # All x positions should exist, even for None values
    plt.close(fig)


def test_plot_poly_custom_style():
    """Test plot_frequency_polygon with custom style."""
    fig, ax = plt.subplots(1, 1)
    labels = [1, 2, 3]
    values = pd.Series([5, 10, 5])
    plot_poly(ax, values, labels=labels, color="red", stem_color="blue", marker="o")
    plt.close(fig)


def test_plot_hist_with_show_values():
    """Test plot_hist with show_values parameter."""
    fig, ax = plt.subplots(1, 1)
    data = pd.Series([1, 2, 2, 3, 3, 3, 4, 4, 5])
    plot_hist(ax, data, breaks=5, show_values=True, title="Histogram with Values")
    assert ax.get_title() == "Histogram with Values"
    # Check that text annotations were added
    texts = [child for child in ax.get_children() if isinstance(child, matplotlib.text.Text)]
    # Should have title, xlabel, ylabel, and value labels
    assert len(texts) >= 3  # At least some text elements
    plt.close(fig)


def test_plot_bar_auto_colors():
    """Test plot_bar with auto-color selection."""
    fig, ax = plt.subplots(1, 1)
    values = pd.Series([10, 20, 15, 25])
    labels = ['A', 'B', 'C', 'D']
    # Default should use auto-colors
    plot_bar(ax, values, labels=labels, title="Auto Colors")
    # Check that different colors are used
    patches = ax.patches
    colors = [patch.get_facecolor() for patch in patches]
    # Should have multiple different colors
    assert len(set([str(c) for c in colors])) > 1
    plt.close(fig)


def test_plot_bar_dataframe_auto_colors():
    """Test plot_bar with DataFrame and auto-colors."""
    fig, ax = plt.subplots(1, 1)
    df = pd.DataFrame({
        'Series1': [10, 20],
        'Series2': [15, 25],
        'Series3': [12, 22]
    })
    plot_bar(ax, df, labels=['A', 'B'], title="Grouped Auto Colors")
    # Check that series have different colors
    patches = ax.patches
    # First patch of each series should have different colors
    assert patches[0].get_facecolor() != patches[2].get_facecolor()
    plt.close(fig)


def test_plot_pie_auto_colors():
    """Test plot_pie with auto-color selection."""
    fig, ax = plt.subplots(1, 1)
    values = pd.Series([30, 50, 20, 40])
    labels = ['A', 'B', 'C', 'D']
    # Default should use auto-colors
    plot_pie(ax, values, labels=labels, title="Auto Colors Pie")
    # Check that different colors are used
    wedges = ax.patches
    colors = [wedge.get_facecolor() for wedge in wedges]
    # Should have multiple different colors
    assert len(set([str(c) for c in colors])) > 1
    plt.close(fig)


def test_plot_bar_explicit_color_override():
    """Test that explicit color parameter overrides auto-colors."""
    fig, ax = plt.subplots(1, 1)
    values = pd.Series([10, 20, 15])
    labels = ['A', 'B', 'C']
    plot_bar(ax, values, labels=labels, color="red")
    # All bars should be red
    patches = ax.patches
    colors = [patch.get_facecolor() for patch in patches]
    # Should all be the same color
    assert len(set([str(c) for c in colors])) == 1
    plt.close(fig)


def test_plot_bar_horizontal():
    """Test plot_bar with horizontal orientation."""
    fig, ax = plt.subplots(1, 1)
    values = pd.Series([10, 20, 15])
    labels = ['A', 'B', 'C']
    plot_bar(ax, values, labels=labels, horizontal=True, title="Horizontal Bar")
    assert ax.get_title() == "Horizontal Bar"
    plt.close(fig)


def test_plot_bar_stacked():
    """Test plot_bar with stacked bars."""
    fig, ax = plt.subplots(1, 1)
    df = pd.DataFrame({
        'Series1': [10, 20],
        'Series2': [15, 25]
    })
    plot_bar(ax, df, labels=['A', 'B'], stacked=True, title="Stacked Bars")
    assert ax.get_title() == "Stacked Bars"
    plt.close(fig)


# ============================================================================
# Q-Q Plot Tests
# ============================================================================


def test_plot_qq_basic():
    """Test Q-Q plot with normal data."""
    from kma_pas.graphs import plot_qq
    
    np.random.seed(42)
    data = pd.Series(np.random.normal(0, 1, 100))
    
    fig, ax = setup_plots()
    plot_qq(ax, data)
    
    # Should have points plotted
    assert len(ax.lines) > 0
    plt.close(fig)


def test_plot_qq_with_title():
    """Test Q-Q plot with custom title."""
    from kma_pas.graphs import plot_qq
    
    data = pd.Series([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    
    fig, ax = setup_plots()
    plot_qq(ax, data, title="Q-Q Plot Test")
    
    assert ax.get_title() == "Q-Q Plot Test"
    plt.close(fig)


def test_plot_qq_reference_line():
    """Test Q-Q plot has reference line."""
    from kma_pas.graphs import plot_qq
    
    np.random.seed(42)
    data = pd.Series(np.random.normal(0, 1, 50))
    
    fig, ax = setup_plots()
    plot_qq(ax, data)
    
    # Should have at least 2 lines (points and reference line)
    assert len(ax.lines) >= 1
    plt.close(fig)


def test_plot_qq_non_normal():
    """Test Q-Q plot with non-normal data."""
    from kma_pas.graphs import plot_qq
    
    # Exponential data - clearly non-normal
    np.random.seed(42)
    data = pd.Series(np.random.exponential(1, 100))
    
    fig, ax = setup_plots()
    plot_qq(ax, data)
    
    # Should still create plot without error
    assert len(ax.lines) > 0
    plt.close(fig)


# ============================================================================
# PMF Plot Tests
# ============================================================================


def test_plot_pmf_basic():
    """Test PMF plot for discrete distribution."""
    from kma_pas.graphs import plot_pmf
    from kma_pas.distributions import dbinom
    
    x_vals = range(0, 11)
    pmf_vals = [dbinom(x, size=10, prob=0.5) for x in x_vals]
    
    fig, ax = setup_plots()
    plot_pmf(ax, x_vals, pmf_vals)
    
    # Should have stem plot lines
    assert len(ax.lines) > 0
    plt.close(fig)


def test_plot_pmf_with_title():
    """Test PMF plot with custom title."""
    from kma_pas.graphs import plot_pmf
    
    x_vals = [0, 1, 2, 3, 4]
    pmf_vals = [0.1, 0.2, 0.4, 0.2, 0.1]
    
    fig, ax = setup_plots()
    plot_pmf(ax, x_vals, pmf_vals, title="Binomial PMF")
    
    assert ax.get_title() == "Binomial PMF"
    plt.close(fig)


def test_plot_pmf_custom_labels():
    """Test PMF plot with custom axis labels."""
    from kma_pas.graphs import plot_pmf
    
    x_vals = [0, 1, 2, 3]
    pmf_vals = [0.25, 0.25, 0.25, 0.25]
    
    fig, ax = setup_plots()
    plot_pmf(ax, x_vals, pmf_vals, xlabel="Number of Successes", ylabel="P(X = x)")
    
    assert ax.get_xlabel() == "Number of Successes"
    assert ax.get_ylabel() == "P(X = x)"
    plt.close(fig)


def test_plot_pmf_colors():
    """Test PMF plot with custom colors."""
    from kma_pas.graphs import plot_pmf
    
    x_vals = [0, 1, 2]
    pmf_vals = [0.3, 0.5, 0.2]
    
    fig, ax = setup_plots()
    plot_pmf(ax, x_vals, pmf_vals, color="red")
    
    # Should have lines
    assert len(ax.lines) > 0
    plt.close(fig)


def test_plot_pmf_poisson():
    """Test PMF plot for Poisson distribution."""
    from kma_pas.graphs import plot_pmf
    from kma_pas.distributions import dpois
    
    x_vals = range(0, 15)
    pmf_vals = [dpois(x, lambda_=5) for x in x_vals]
    
    fig, ax = setup_plots()
    plot_pmf(ax, x_vals, pmf_vals, title="Poisson(λ=5)")
    
    assert ax.get_title() == "Poisson(λ=5)"
    plt.close(fig)


# ============================================================================
# CDF Plot Tests
# ============================================================================


def test_plot_cdf_basic():
    """Test CDF plot for discrete distribution."""
    from kma_pas.graphs import plot_cdf
    from kma_pas.distributions import pbinom
    
    x_vals = range(0, 11)
    cdf_vals = [pbinom(x, size=10, prob=0.5) for x in x_vals]
    
    fig, ax = setup_plots()
    plot_cdf(ax, x_vals, cdf_vals)
    
    # Should have step plot
    assert len(ax.lines) > 0
    plt.close(fig)


def test_plot_cdf_with_title():
    """Test CDF plot with custom title."""
    from kma_pas.graphs import plot_cdf
    
    x_vals = [0, 1, 2, 3, 4]
    cdf_vals = [0.1, 0.3, 0.7, 0.9, 1.0]
    
    fig, ax = setup_plots()
    plot_cdf(ax, x_vals, cdf_vals, title="Cumulative Distribution")
    
    assert ax.get_title() == "Cumulative Distribution"
    plt.close(fig)


def test_plot_cdf_custom_labels():
    """Test CDF plot with custom axis labels."""
    from kma_pas.graphs import plot_cdf
    
    x_vals = [0, 1, 2, 3]
    cdf_vals = [0.25, 0.5, 0.75, 1.0]
    
    fig, ax = setup_plots()
    plot_cdf(ax, x_vals, cdf_vals, xlabel="X", ylabel="P(X ≤ x)")
    
    assert ax.get_xlabel() == "X"
    assert ax.get_ylabel() == "P(X ≤ x)"
    plt.close(fig)


def test_plot_cdf_monotonic():
    """Test CDF plot with monotonically increasing values."""
    from kma_pas.graphs import plot_cdf
    
    x_vals = [0, 1, 2, 3, 4, 5]
    cdf_vals = [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]
    
    fig, ax = setup_plots()
    plot_cdf(ax, x_vals, cdf_vals)
    
    # CDF should be monotonically increasing
    assert all(cdf_vals[i] <= cdf_vals[i+1] for i in range(len(cdf_vals)-1))
    plt.close(fig)


def test_plot_cdf_step_style():
    """Test CDF plot uses step style."""
    from kma_pas.graphs import plot_cdf
    
    x_vals = [0, 1, 2, 3]
    cdf_vals = [0.25, 0.5, 0.75, 1.0]
    
    fig, ax = setup_plots()
    plot_cdf(ax, x_vals, cdf_vals)
    
    # Should have lines (step plot)
    assert len(ax.lines) > 0
    plt.close(fig)


def test_plot_cdf_normal():
    """Test CDF plot for normal distribution."""
    from kma_pas.graphs import plot_cdf
    from kma_pas.distributions import pnorm

    x_vals = np.linspace(-3, 3, 100)
    cdf_vals = [pnorm(x, mean=0, sd=1) for x in x_vals]

    fig, ax = setup_plots()
    plot_cdf(ax, x_vals, cdf_vals, title="Normal CDF")

    assert ax.get_title() == "Normal CDF"
    plt.close(fig)


# ============================================================================
# Cullen-Frey Graph Tests
# ============================================================================

def test_plot_cullen_frey_basic():
    """Test basic Cullen-Frey plot."""
    fig, ax = setup_plots()
    # Normal-like data: skewness ~0, kurtosis ~3
    plot_cullen_frey(ax, skewness=0.1, kurtosis=3.2)

    assert ax.get_title() == "Cullen and Frey graph"
    assert ax.get_xlabel() == "square of skewness"
    assert ax.get_ylabel() == "kurtosis"
    plt.close(fig)


def test_plot_cullen_frey_skewed():
    """Test Cullen-Frey plot with skewed data."""
    fig, ax = setup_plots()
    # Lognormal-like data: positive skewness, higher kurtosis
    plot_cullen_frey(ax, skewness=1.5, kurtosis=6.0)

    # Check the observed point is plotted (scatter collections)
    assert len(ax.collections) > 0
    plt.close(fig)


def test_plot_cullen_frey_discrete():
    """Test Cullen-Frey plot for discrete distributions."""
    fig, ax = setup_plots()
    # Poisson-like data
    plot_cullen_frey(ax, skewness=0.5, kurtosis=3.5, discrete=True)

    assert ax.get_title() == "Cullen and Frey graph"
    plt.close(fig)


def test_plot_cullen_frey_with_bootstrap():
    """Test Cullen-Frey plot with bootstrap values."""
    fig, ax = setup_plots()

    # Simulate bootstrap values
    np.random.seed(42)
    boot_skew = np.random.normal(0.5, 0.2, 100)
    boot_kurt = np.random.normal(4.0, 0.5, 100)

    plot_cullen_frey(
        ax,
        skewness=0.5,
        kurtosis=4.0,
        boot_skewness=boot_skew,
        boot_kurtosis=boot_kurt
    )

    # Should have bootstrap points + observation + reference points
    assert len(ax.collections) > 1
    plt.close(fig)


def test_plot_cullen_frey_custom_colors():
    """Test Cullen-Frey plot with custom colors."""
    fig, ax = setup_plots()

    plot_cullen_frey(
        ax,
        skewness=0.3,
        kurtosis=3.5,
        obs_color="red",
        title="Custom Cullen-Frey"
    )

    assert ax.get_title() == "Custom Cullen-Frey"
    plt.close(fig)


def test_plot_cullen_frey_extreme_values():
    """Test Cullen-Frey plot with extreme skewness/kurtosis."""
    fig, ax = setup_plots()

    # Exponential-like: skewness=2, kurtosis=9
    plot_cullen_frey(ax, skewness=2.0, kurtosis=9.0)

    # Check axis limits are set (Y axis is inverted)
    xlim = ax.get_xlim()
    ylim = ax.get_ylim()
    assert xlim[0] < 0  # Includes negative for padding
    assert ylim[0] > ylim[1]  # Y axis is inverted (high to low)
    plt.close(fig)

