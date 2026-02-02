from typing import List, Literal, Protocol, Tuple, Union, Sequence, Any, cast
from matplotlib.axes import Axes
from matplotlib.figure import Figure
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from kma_pas.internal import clean_series
from kma_pas.utilities import hist

"""
Module to create common types of graphs using pandas and matplotlib.

functions:
- plot_bar: Create a bar graph (supports grouped/stacked with DataFrame input).
- plot_pie: Create a pie chart.
- plot_hist: Create a histogram (supports multiple series with DataFrame).
- plot_line: Create a line graph.
- plot_scatter: Create a scatter plot.
- plot_box: Create a box plot (single or multiple, accepts DataFrame from pivot).
- plot_dist: Create a distribution plot.
- plot_poly: Create a frequency polygon.
- plot_qq: Create a Q-Q plot for normality testing.
- plot_pmf: Plot probability mass function for discrete distributions.
- plot_cdf: Plot cumulative distribution function for discrete distributions.
- plot_heatmap: Create a heatmap for matrix data (correlation, contingency tables).
- abline: Add reference lines to plots (horizontal, vertical, slope/intercept, or regression lines).
""" 


# ==================================================
# Interface for plotting functions
# ==================================================
class PlotFunction(Protocol):
    def __call__(
        self,
        ax: Axes,
        values: pd.Series | pd.DataFrame | Sequence[Union[int, float]],
        title: str,
        xlabel: str,
        ylabel: str,
        color: str | List[str] = "",
        *args: Any,
        **kwargs: Any,
    ) -> None: ...


# ==================================================
# Plotting utility functions
# ==================================================

# Predefined color palettes for automatic color selection
_COLOR_PALETTES = [
    # 1-3 colors
    ["#3498db"],
    ["#3498db", "#e74c3c"],
    ["#3498db", "#e74c3c", "#2ecc71"],
    # 4-6 colors
    ["#3498db", "#e74c3c", "#2ecc71", "#f39c12"],
    ["#3498db", "#e74c3c", "#2ecc71", "#f39c12", "#9b59b6"],
    ["#3498db", "#e74c3c", "#2ecc71", "#f39c12", "#9b59b6", "#1abc9c"],
    # 7-10 colors
    ["#3498db", "#e74c3c", "#2ecc71", "#f39c12", "#9b59b6", "#1abc9c", "#34495e"],
    [
        "#3498db",
        "#e74c3c",
        "#2ecc71",
        "#f39c12",
        "#9b59b6",
        "#1abc9c",
        "#34495e",
        "#e67e22",
    ],
    [
        "#3498db",
        "#e74c3c",
        "#2ecc71",
        "#f39c12",
        "#9b59b6",
        "#1abc9c",
        "#34495e",
        "#e67e22",
        "#95a5a6",
    ],
    [
        "#3498db",
        "#e74c3c",
        "#2ecc71",
        "#f39c12",
        "#9b59b6",
        "#1abc9c",
        "#34495e",
        "#e67e22",
        "#95a5a6",
        "#c0392b",
    ],
]


def _get_auto_colors(n: int) -> List[str]:
    """Get predefined colors for n categories.

    Args:
        n: Number of colors needed

    Returns:
        List of color hex codes
    """
    if n <= 0:
        return []
    elif n <= 10:
        return _COLOR_PALETTES[n - 1]
    else:
        # For more than 10 colors, use matplotlib's tab20 colormap
        import matplotlib.cm as cm

        cmap = cm.get_cmap("tab20")
        return [cmap(i / n) for i in range(n)]


def setup_plots(
    nrows: int = 1,
    ncols: int = 1,
    figsize: Tuple[int, int] = (10, 6),
    maximize: bool = True,
    experimental: bool = False,
    gap: float = 50,
) -> Tuple[Figure, Tuple]:
    """Setup the plotting environment and create figure with subplots.

    Args:
        nrows (int, optional): Number of subplot rows. Default: 1
        ncols (int, optional): Number of subplot columns. Default: 1
        figsize (Tuple[int, int], optional): Figure size as (width, height) in inches. Default: (10, 6)
        maximize (bool, optional): If True, attempts to maximize the window (GUI backends only). Default: True
        experimental (bool, optional): If True, allows grids larger than 3x3. Default: False
        gap (float, optional): Gap between subplots in millimeters. Default: 10

    Returns:
        Tuple[Figure, Axes]:
            - Figure: Matplotlib figure object
            - Axes: Matplotlib axes object(s). Returns:
                - Single Axes if nrows=1 and ncols=1
                - 1D array of Axes if nrows=1 or ncols=1 (but not both)
                - 2D array of Axes if nrows>1 and ncols>1

    Example:
        ```python
        # Single plot
        fig, ax = setup_plots()
        plot_bar(ax, values, labels=labels)
        ```

        ```python
        # Multiple plots in grid
        fig, axes = setup_plots(nrows=2, ncols=2, figsize=(12, 10))
        plot_hist(axes[0, 0], data1)
        plot_scatter(axes[0, 1], data2)
        ```

        ```python
        # With custom gap between plots (15mm)
        fig, axes = setup_plots(nrows=4, ncols=2, gap=15, experimental=True)
        ```
    """
    if not experimental:
        if nrows > 3 or ncols > 3:
            raise ValueError(
                "setup_plots: nrows and ncols should not exceed 3 in stable mode. "
                "Set experimental=True to override."
            )

    fig, axes = plt.subplots(nrows, ncols, figsize=figsize)

    # Apply gap using tight_layout with padding (convert mm to inches: 1 inch = 25.4 mm)
    # Vertical gap is 1.5x horizontal gap to account for title/label space
    if nrows > 1 or ncols > 1:
        gap_inches = gap / 25.4
        fig.tight_layout(h_pad=gap_inches * 1.5, w_pad=gap_inches)
    if maximize:
        manager = plt.get_current_fig_manager()
        if manager is not None:
            backend = plt.get_backend().lower()
            mgr = cast(Any, manager)
            try:
                if "tk" in backend:
                    mgr.window.attributes("-zoomed", True)
                elif "qt" in backend:
                    mgr.window.showMaximized()
                elif "wx" in backend:
                    mgr.frame.Maximize(True)
                else:
                    try:
                        mgr.resize(*mgr.window.maxsize())
                    except:
                        pass
            except Exception:
                pass
    return fig, axes



def show_plots():
    """Display all created plots in a window.
    
    Call this function after creating all plots to display them.
    Blocks execution until the plot window is closed.

    Returns:
        None

    Example:
        ```python
        fig, ax = setup_plots()
        plot_hist(ax, data)
        show_plots()  # Opens plot window
        ```
    """
    plt.show()


# ==================================================
# Plotting functions
# ==================================================


def plot_bar(
    ax: Axes,
    values: pd.Series | pd.DataFrame | Sequence[Union[int, float]],
    xlabel: str = "Categories",
    ylabel: str = "Frequency",
    color: str | List[str] = "",
    labels: Sequence[Union[str, int]] = [],
    title: str = "Bar Graph",
    edgecolor: str = "black",
    show_values: bool = False,
    stacked: bool = False,
    rotated: int = 0,
    width: float = 0.8,
    horizontal: bool = False,
):
    """Create a bar graph with single or grouped/stacked bars.

    Args:
        ax (Axes): Matplotlib axes object to draw the plot on
        values (pd.Series | pd.DataFrame | Sequence): 
            - pd.Series or list: Creates a simple bar chart with one bar per value
            - pd.DataFrame: Creates grouped or stacked bars (one group per row, one series per column)
        xlabel (str, optional): Label for the x-axis. Default: "Categories"
        ylabel (str, optional): Label for the y-axis. Default: "Frequency"
        color (str | List[str], optional):
            - Single color string (e.g., "red", `#FF0000`): All bars use this color
            - List of colors: Each bar/series gets a different color
            - Empty string "": Automatically selects colors from palette (default)
        labels (Sequence[str | int], optional): Custom labels for categories on x-axis. 
            If empty, uses indices
        title (str, optional): Title of the plot. Default: "Bar Graph"
        edgecolor (str, optional): Color of bar edges. Default: "black"
        show_values (bool, optional): If True, displays values on top of bars. Default: False
        stacked (bool, optional): If True and values is DataFrame, creates stacked bars. Default: False
        rotated (int, optional): Rotation angle for x-axis labels in degrees. Default: 0
        width (float, optional): Width of bars (0.0 to 1.0). Default: 0.8
        horizontal (bool, optional): If True, creates horizontal bars. Default: False

    Returns:
        None: Modifies the axes object in place

    Example:
        ```python
        fig, ax = plt.subplots()
        values = pd.Series([10, 20, 15, 25])
        labels = ['A', 'B', 'C', 'D']
        plot_bar(ax, values, labels=labels, title="Sales by Category", color="skyblue")
        ```
        
        ```python
        # Grouped bars with DataFrame
        df = pd.DataFrame({'Q1': [10, 20], 'Q2': [15, 25]}, index=['Product A', 'Product B'])
        plot_bar(ax, df, title="Quarterly Sales")
        ```
    """
    # Handle DataFrame for multiple series (grouped or stacked bars)
    if isinstance(values, pd.DataFrame):
        df = values.copy()
        if labels is not None and len(labels) > 0:
            df.index = labels

        # Auto-select colors if color is empty string
        if color == "":
            n_cols = len(df.columns)
            colors = _get_auto_colors(n_cols)
        else:
            colors = color if isinstance(color, list) else [color]

        kind = "barh" if horizontal else "bar"
        df.plot(
            kind=kind,
            ax=ax,
            color=colors if colors and len(colors) > 0 else None,
            edgecolor=edgecolor,
            width=width,
            rot=rotated,
            stacked=stacked,
        )
        ax.set_title(title)
        ax.set_xlabel(xlabel if not horizontal else ylabel)
        ax.set_ylabel(ylabel if not horizontal else xlabel)
        return

    # Single series handling
    if isinstance(values, pd.Series):
        values_list = values.tolist()
    else:
        values_list = list(values)

    labels_list = (
        list(labels)
        if labels is not None and len(labels) > 0
        else list(range(len(values_list)))
    )

    # Filter out None/NA from both simultaneously
    clean_pairs = [(l, v) for l, v in zip(labels_list, values_list) if pd.notna(v)]

    if not clean_pairs:
        ax.text(0.5, 0.5, "No data", ha="center", va="center", transform=ax.transAxes)
        return

    clean_labels, clean_values = zip(*clean_pairs)
    clean_labels = [str(x) if pd.notna(x) else "NA" for x in clean_labels]

    # Auto-select colors if color is empty string
    if color == "":
        n_bars = len(clean_values)
        colors = _get_auto_colors(n_bars)
    else:
        colors = color if isinstance(color, list) else [color]

    # Use pandas plot method
    df = pd.Series(clean_values, index=clean_labels)
    kind = "barh" if horizontal else "bar"
    # Only pass color if it's meaningful
    plot_kwargs = {
        "kind": kind,
        "ax": ax,
        "edgecolor": edgecolor,
        "width": width,
        "rot": rotated,
    }
    if colors and len(colors) > 0:
        plot_kwargs["color"] = colors if len(colors) > 1 else colors[0]
    df.plot(**plot_kwargs)

    if show_values:
        for i, v in enumerate(clean_values):
            if horizontal:
                ax.text(v + max(clean_values) * 0.01, i, str(v), ha="left", va="center")
            else:
                ax.text(
                    i, v + max(clean_values) * 0.01, str(v), ha="center", va="bottom"
                )
    ax.set_title(title)
    ax.set_xlabel(xlabel if not horizontal else ylabel)
    ax.set_ylabel(ylabel if not horizontal else xlabel)


def plot_pie(
    ax: Axes,
    values: pd.Series | Sequence[Union[int, float]],
    color: str | List[str] = "",
    labels: Sequence[Union[str, int]] = [],
    title: str = "Pie Chart",
    edgecolor: str = "black",
    show_values: bool = False,
    precision: int = 1,
):
    """Create a pie chart showing proportions of categorical data.

    Args:
        ax (Axes): Matplotlib axes object to draw the plot on
        values (pd.Series | Sequence): Values for each pie slice (will be converted to percentages)
        xlabel (str, optional): X-axis label (not typically used for pie charts). Default: ""
        ylabel (str, optional): Y-axis label (not typically used for pie charts). Default: ""
        color (str | List[str], optional):
            - Single color: Not recommended for pie charts
            - List of colors: Each slice gets a different color
            - Empty string "": Automatically selects colors from palette (default)
        labels (Sequence[str | int], optional): Labels for each slice. If empty, uses indices
        title (str, optional): Title of the plot. Default: ""
        edgecolor (str, optional): Color of slice edges. Default: "black"
        show_values (bool, optional): If True, displays percentages in labels. Default: False
        precision (int, optional): Decimal places for percentage values. Default: 1

    Returns:
        None: Modifies the axes object in place

    Example:
        ```python
        fig, ax = plt.subplots()
        values = pd.Series([30, 50, 20])
        labels = ['Category A', 'Category B', 'Category C']
        plot_pie(ax, values, labels=labels, title="Market Share", show_values=True)
        ```
    """
    clean_values = clean_series(values)
    # Convert labels to strings and handle NA values
    base_labels = (
        [str(x) if pd.notna(x) else "NA" for x in labels]
        if labels is not None and len(labels) > 0
        else [str(i) for i in range(len(clean_values))]
    )

    # Auto-select colors if color is empty string
    if color == "":
        n_slices = len(clean_values)
        colors = _get_auto_colors(n_slices)
    else:
        colors = color if isinstance(color, list) else []

    # Add percentages to labels if requested
    if show_values:
        total = sum(clean_values)
        percentages = [round((val / total * 100), precision) for val in clean_values]
        formatted_labels = [
            f"{label} ({pct}%)" for label, pct in zip(base_labels, percentages)
        ]
    else:
        formatted_labels = base_labels

    # Use matplotlib directly - pandas pie has issues with color parameter
    ax.pie(
        clean_values,
        labels=formatted_labels,
        colors=colors if colors and len(colors) > 0 else None,
        wedgeprops={"edgecolor": edgecolor},
    )
    ax.set_title(title)


def plot_hist(
    ax: Axes,
    values: pd.Series | pd.DataFrame | Sequence[Union[int, float]],
    xlabel: str = "Values",
    ylabel: str = "Frequency",
    color: str | List[str] = "blue",
    title: str = "Histogram",
    edgecolor: str = "black",
    alpha: float = 0.7,
    breaks: int | str = "Sturges",
    break_type: str = "pretty",
    show_values: bool = False,
    density: bool = False,
    percentiles: List[float] | None = None,
    show_mean: bool = False,
):
    """Create a histogram showing the distribution of continuous data.

    Args:
        ax (Axes): Matplotlib axes object to draw the plot on
        values (pd.Series | pd.DataFrame | Sequence): Raw data values to bin into histogram.
            If DataFrame, uses first column only
        xlabel (str, optional): Label for the x-axis. Default: "Values"
        ylabel (str, optional): Label for the y-axis. Default: "Frequency"
        color (str | List[str], optional): Color for histogram bars. Default: "blue"
        title (str, optional): Title of the plot. Default: "Histogram"
        edgecolor (str, optional): Color of bar edges. Default: "black"
        alpha (float, optional): Transparency level (0.0-1.0). Default: 0.7
        breaks (int | str, optional): Number of bins or binning method. Default: "Sturges"
            - int: Fixed number of bins
            - "Sturges": Sturges' formula (default, like R)
            - "Scott": Scott's rule
            - "FD": Freedman-Diaconis rule
            - "Rice": Rice rule
            - "Sqrt": Square root rule
        break_type (str, optional): Binning strategy. Default: "pretty"
            - "pretty": Nice round numbers (like R)
            - "uniform": Exact data range
        show_values (bool, optional): If True, displays counts on top of bars. Default: False
        density (bool, optional): If True, plots probability density instead of frequency.
            This makes the histogram compatible with density curves from dnorm().
            Area under histogram = 1. Default: False
        percentiles (List[float], optional): List of percentiles to mark on the plot (e.g., [2.5, 97.5] for 95% CI).
            Draws red dashed vertical lines at the specified percentiles. Default: None
        show_mean (bool, optional): If True, draws a navy solid vertical line at the mean.
            Useful for bootstrap distributions. Default: False

    Returns:
        None: Modifies the axes object in place

    Example:
        ```python
        fig, ax = plt.subplots()
        data = pd.Series([1, 2, 2, 3, 3, 3, 4, 4, 5])
        plot_hist(ax, data, breaks=5, title="Data Distribution", xlabel="Value")
        ```
        
        ```python
        # With density for overlaying normal curve
        plot_hist(ax, data, density=True)
        x = seq(min(data), max(data), by=0.1)
        y = dnorm(x, mean(data), sd(data))
        plot_line(ax, y, x=x, color='red')
        ```
        
        ```py
        # Bootstrap distribution with confidence intervals
        plot_hist(ax, bootstrap_means, percentiles=[2.5, 97.5], show_mean=True,
                  title='Bootstrap Distribution', color='honeydew')
        ```
    """
    if values is None:
        raise ValueError("Values must be provided for histogram plotting")

    # Convert to Series if needed
    if isinstance(values, pd.DataFrame):
        values = values.iloc[:, 0]
    elif not isinstance(values, pd.Series):
        values = pd.Series(values)

    # Get histogram data as DataFrame
    hist_data = hist(values, breaks=breaks, break_type=break_type)

    # Extract columns (remove NaN row)
    hist_clean = hist_data.dropna()
    bin_edges = hist_data["breaks"].values  # All edges (including last)
    counts = hist_clean["counts"].values  # Counts (without NaN)

    # Calculate bin widths from consecutive edges
    bin_widths = np.diff(bin_edges)

    # Convert to density if requested (like R's freq=FALSE)
    if density:
        # Density = count / (total * bin_width)
        # Area of each bar = density * bin_width
        # Total area = sum(density * bin_width) = 1
        total = counts.sum()
        heights = counts / (total * bin_widths)
        ylabel_default = "Density"
    else:
        heights = counts
        ylabel_default = "Frequency"

    hist_color = (
        color if isinstance(color, str) else (color[0] if color else "lightblue")
    )

    # Plot bars using bin edges (use bin_edges[:-1] for left edges)
    ax.bar(
        bin_edges[:-1],
        heights,
        width=bin_widths,
        align="edge",
        color=hist_color,
        edgecolor=edgecolor,
        alpha=alpha,
    )

    # Show values on top of bars if requested
    if show_values:
        for i, height in enumerate(heights):
            if height > 0:  # Only show non-zero values
                x_pos = bin_edges[i] + bin_widths[i] / 2  # Center of bar
                y_pos = height
                if density:
                    ax.text(x_pos, y_pos, f"{height:.3f}", ha="center", va="bottom", fontsize=9)
                else:
                    ax.text(x_pos, y_pos, str(int(height)), ha="center", va="bottom", fontsize=9)

    # Draw percentile lines if requested
    if percentiles is not None:
        percentile_values = np.percentile(values.dropna(), percentiles)
        for pct, val in zip(percentiles, percentile_values):
            ax.axvline(val, color='red', linewidth=2, linestyle='--', 
                      label=f'{pct}% = {val:.2f}')
    
    # Draw mean line if requested
    if show_mean:
        from kma_pas.descriptive import mean as kma_mean
        mean_val = kma_mean(values.dropna())
        ax.axvline(mean_val, color='navy', linewidth=3, 
                  label=f'Průměr = {mean_val:.2f}')
    
    # Add legend if percentiles or mean were drawn
    if percentiles is not None or show_mean:
        ax.legend()

    # Set x-axis ticks to match bin edges for clarity
    ax.set_xticks(bin_edges)

    ax.set_title(title)
    ax.set_xlabel(xlabel)
    # Use default ylabel if user didn't specify
    if ylabel == "Frequency" and density:
        ax.set_ylabel(ylabel_default)
    else:
        ax.set_ylabel(ylabel)
    return


def plot_line(
    ax: Axes,
    values: pd.Series | pd.DataFrame | Sequence[Union[int, float]],
    xlabel: str = "",
    ylabel: str = "",
    color: str | List[str] = "blue",
    x: List[Union[int, float]] | pd.Series | None = None,
    title: str = "",
    linestyle: str = "-",
    fill: str | None = None,
    fill_alpha: float = 0.3,
):
    """Create a line graph connecting data points.

    Args:
        ax (Axes): Matplotlib axes object to draw the plot on
        values (pd.Series | pd.DataFrame | Sequence):
            - If x parameter provided: y-values for the line
            - pd.DataFrame with 2 columns: First column = x, second column = y
            - pd.Series: y-values, uses indices as x-values
        xlabel (str, optional): Label for the x-axis. If empty, preserves existing label. Default: ""
        ylabel (str, optional): Label for the y-axis. If empty, preserves existing label. Default: ""
        color (str | List[str], optional): Line color. Default: "blue"
        x (pd.Series | List, optional): X-values for the line. If None, derives from values. Default: None
        title (str, optional): Title of the plot. If empty, preserves existing title. Default: ""
        linestyle (str, optional): Line style ('-', '--', '-.', ':'). Default: "-"
        fill (str, optional): Fill color for area under the curve. If None, no fill. Default: None
        fill_alpha (float, optional): Transparency of fill (0.0-1.0). Default: 0.3

    Returns:
        None: Modifies the axes object in place. Preserves existing labels if not explicitly provided.

    Example:
        ```python
        fig, ax = plt.subplots()
        x = pd.Series([1, 2, 3, 4, 5])
        y = pd.Series([2, 4, 6, 8, 10])
        plot_line(ax, y, x=x, title="Linear Growth", xlabel="Time", ylabel="Value")
        ```

        ```python
        # Overlay on existing plot without changing labels
        plot_line(ax, y2, x=x, color="red")  # Labels preserved
        ```

        ```python
        # Fill area under curve (e.g., for probability density)
        x = seq(150, 170, by=0.5)
        y = dnorm(x, mean=180, sd=7)
        plot_line(ax, y, x=x, fill="blue")
        ```
    """
    # Save current labels to preserve them if not explicitly provided
    current_title = ax.get_title()
    current_xlabel = ax.get_xlabel()
    current_ylabel = ax.get_ylabel()
    
    # Handle different input formats
    if x is not None:
        # Old style: x and y provided separately (values is actually y)
        clean_x = clean_series(x)
        clean_y = clean_series(values)
    elif isinstance(values, pd.DataFrame) and len(values.columns) >= 2:
        # DataFrame with x in first column, y in second
        clean_x = clean_series(values.iloc[:, 0])
        clean_y = clean_series(values.iloc[:, 1])
    else:
        # Single series: use index as x
        clean_y = clean_series(values)
        clean_x = pd.Series(range(len(clean_y)))

    # Use pandas plot method
    plot_color = color if isinstance(color, str) else (color[0] if color else "blue")
    df = pd.Series(clean_y.values, index=clean_x.values)
    df.plot(kind="line", ax=ax, color=plot_color, linestyle=linestyle, legend=False)

    # Fill area under curve if requested
    if fill is not None:
        ax.fill_between(clean_x.values, clean_y.values, alpha=fill_alpha, color=fill)

    # Set labels only if explicitly provided, otherwise restore previous
    ax.set_title(title if title else current_title)
    ax.set_xlabel(xlabel if xlabel else current_xlabel)
    ax.set_ylabel(ylabel if ylabel else current_ylabel)


def plot_scatter(
    ax: Axes,
    values: pd.Series | pd.DataFrame | Sequence[Union[int, float]],
    xlabel: str = "",
    ylabel: str = "",
    color: str | List[str] = "blue",
    x: List[int] | pd.Series | None = None,
    title: str = "",
    size: Union[int, List[int], pd.Series, None] = None,
    alpha: float = 0.6,
):
    """Create a scatter plot showing the relationship between two variables.

    Args:
        ax (Axes): Matplotlib axes object to draw the plot on
        values (pd.Series | pd.DataFrame | Sequence):
            - If x parameter provided: y-values for the scatter points
            - pd.DataFrame with 2 columns: First column = x, second column = y
            - pd.DataFrame (crosstab): Index = x, columns = y, values = frequencies/sizes
            - pd.Series: y-values, uses indices as x-values
        xlabel (str, optional): Label for the x-axis. If empty, preserves existing label. Default: ""
        ylabel (str, optional): Label for the y-axis. If empty, preserves existing label. Default: ""
        color (str | List[str], optional): Marker color. Default: "blue"
        x (pd.Series | List, optional): X-values for the scatter points. If None, derives from values. Default: None
        title (str, optional): Title of the plot. If empty, preserves existing title. Default: ""
        size (int | List | pd.Series, optional): Marker sizes. If None, uses default size. Default: None
        alpha (float, optional): Transparency of points (0.0-1.0). Lower values make overlapping points visible. Default: 0.6

    Returns:
        None: Modifies the axes object in place. Preserves existing labels if not explicitly provided.

    Example:
        ```python
        # Simple scatter
        fig, ax = plt.subplots()
        x = pd.Series([1, 2, 3, 4, 5])
        y = pd.Series([2.1, 3.9, 6.2, 7.8, 10.1])
        plot_scatter(ax, y, x=x, title="Correlation Plot")
        ```
        
        ```python
        # From crosstab (frequency table)
        t = crosstab(depth, table)
        plot_scatter(ax, t)  # Plots depth vs table with size = frequency
        ```
    """
    # Save current labels to preserve them if not explicitly provided
    current_title = ax.get_title()
    current_xlabel = ax.get_xlabel()
    current_ylabel = ax.get_ylabel()
    
    # Handle different input formats
    if x is not None:
        # Old style: x and y provided separately (values is actually y)
        clean_x = clean_series(x)
        clean_y = clean_series(values)
        sizes = size if size is not None else 50
    elif isinstance(values, pd.DataFrame):
        # Check if it's a crosstab (multi-column with numeric index/columns)
        if len(values.columns) > 2:
            # Likely a crosstab - unstack to create scatter points
            # Index = x values, Columns = y values, Cell values = frequencies/sizes
            x_vals = []
            y_vals = []
            size_vals = []
            
            for idx in values.index:
                for col in values.columns:
                    freq = values.loc[idx, col]
                    if pd.notna(freq) and freq > 0:  # Only plot non-zero frequencies
                        x_vals.append(idx)
                        y_vals.append(col)
                        size_vals.append(freq)
            
            clean_x = pd.Series(x_vals)
            clean_y = pd.Series(y_vals)
            # Scale sizes for better visualization (frequency * scaling factor)
            sizes = [s * 10 for s in size_vals] if size_vals else 50
            
            # Set default labels from DataFrame if not provided
            if not xlabel and hasattr(values.index, 'name') and values.index.name:
                xlabel = values.index.name
            if not ylabel and hasattr(values.columns, 'name') and values.columns.name:
                ylabel = values.columns.name
        else:
            # DataFrame with 2 columns: use as x and y
            clean_x = clean_series(values.iloc[:, 0])
            clean_y = clean_series(values.iloc[:, 1])
            sizes = size if size is not None else 50
    else:
        # Single series: use index as x
        clean_y = clean_series(values)
        clean_x = pd.Series(range(len(clean_y)))
        sizes = size if size is not None else 50

    # Use matplotlib scatter directly for more control
    plot_color = color if isinstance(color, str) else (color[0] if color else "blue")
    ax.scatter(clean_x, clean_y, s=sizes, c=plot_color, alpha=alpha, edgecolors='black', linewidth=0.5)
    
    # Set labels only if explicitly provided, otherwise restore previous
    ax.set_title(title if title else current_title)
    ax.set_xlabel(xlabel if xlabel else current_xlabel)
    ax.set_ylabel(ylabel if ylabel else current_ylabel)


def plot_box(
    ax: Axes,
    values: pd.Series | pd.DataFrame | Sequence[int | float],
    xlabel: str = "Values",
    ylabel: str = "Frequency",
    color: str | List[str] = "yellow",
    range: Tuple[float, float] | float | int = 1.5,
    title: str = "Box Plot",
    edgecolor: str = "orange",
    labels: List[str] = [],
    show_desc: bool = False,
):
    """Create a box plot (box-and-whisker diagram) for visualizing data distribution.

    Args:
        ax (Axes): Matplotlib axes object to draw the plot on
        values (pd.Series | pd.DataFrame | Sequence):
            - pd.Series or list: Creates a single box plot
            - pd.DataFrame: Creates multiple box plots (one per column)
            - List of Series: Creates multiple box plots (one per series)
        xlabel (str, optional): Label for the x-axis. Default: "Values"
        ylabel (str, optional): Label for the y-axis. Default: "Frequency"
        color (str | List[str], optional):
            - Single color: All boxes use this color
            - List of colors: Each box gets a different color
            Default: "yellow"
        range (float | int, optional): Whisker length as multiple of IQR. Default: 1.5 (like R)
            - 1.5: Standard (shows outliers beyond 1.5*IQR)
            - Higher values: Fewer outliers shown
        title (str, optional): Title of the plot. Default: "Box Plot"
        edgecolor (str, optional): Color of box edges. Default: "orange"
        labels (List[str], optional): Labels for each box plot. Default: []
        show_desc (bool, optional): If True, displays descriptive statistics (min, Q1, median, Q3, max) 
            on the plot. Default: False

    Returns:
        None: Modifies the axes object in place

    Example:
        ```python
        fig, ax = plt.subplots()
        data = pd.Series([1, 2, 3, 4, 5, 6, 7, 8, 9])
        plot_box(ax, data, title="Data Distribution", ylabel="Values")
        ```
        
        ```python
        # Multiple box plots from DataFrame
        df = pd.DataFrame({'Group A': [1, 2, 3], 'Group B': [4, 5, 6]})
        plot_box(ax, df, title="Group Comparison", show_desc=True)
        ```
    """
    # Determine face colors to use
    facecolors = color if isinstance(color, list) else []

    # Handle DataFrame directly (e.g., from pivot)
    if isinstance(values, pd.DataFrame):
        values.plot(kind="box", ax=ax, whis=range, patch_artist=True)

        # Apply colors to each box
        if facecolors and hasattr(ax, "artists"):
            for patch, col in zip(ax.artists, facecolors):
                patch.set_facecolor(col)
                patch.set_edgecolor(edgecolor)
        elif hasattr(ax, "artists"):
            for patch in ax.artists:
                patch.set_facecolor(color)
                patch.set_edgecolor(edgecolor)

        # Show descriptive stats for DataFrame
        if show_desc:
            for i, col in enumerate(values.columns):
                col_data = values[col].dropna()
                if len(col_data) > 0:
                    stats = {
                        "min": col_data.min(),
                        "Q1": col_data.quantile(0.25),
                        "median": col_data.median(),
                        "Q3": col_data.quantile(0.75),
                        "max": col_data.max(),
                    }
                    x_pos = i + 1
                    for stat_name, stat_val in stats.items():
                        ax.text(
                            x_pos + 0.15, stat_val, stat_name, fontsize=8, va="center"
                        )

    # Handle single series vs multiple series
    elif isinstance(values, pd.Series) or (
        isinstance(values, list)
        and len(values) > 0
        and not isinstance(values[0], pd.Series)
    ):
        # Single box plot
        clean_data = clean_series(values)
        # Use pandas plot method
        df = pd.DataFrame({"data": clean_data})
        color_dict = {
            "boxes": color,
            "whiskers": edgecolor,
            "medians": edgecolor,
            "caps": edgecolor,
        }
        df.plot(kind="box", ax=ax, whis=range, color=color_dict, patch_artist=True)

        # Show descriptive stats for single series
        if show_desc:
            stats = {
                "min": clean_data.min(),
                "Q1": clean_data.quantile(0.25),
                "median": clean_data.median(),
                "Q3": clean_data.quantile(0.75),
                "max": clean_data.max(),
            }
            x_pos = 1
            for stat_name, stat_val in stats.items():
                ax.text(x_pos + 0.15, stat_val, stat_name, fontsize=8, va="center")
    else:
        # Multiple box plots from list of Series
        clean_data_dict = {
            labels[i] if labels and i < len(labels) else f"Box {i+1}": clean_series(d)
            for i, d in enumerate(values)
        }
        df = pd.DataFrame(clean_data_dict)

        color_dict = {
            "boxes": color,
            "whiskers": edgecolor,
            "medians": edgecolor,
            "caps": edgecolor,
        }
        bp = df.plot(
            kind="box", ax=ax, whis=range, patch_artist=True, return_type="dict"
        )

        # Apply colors to each box if using matplotlib return
        if facecolors and hasattr(ax, "artists"):
            for patch, col in zip(ax.artists, facecolors):
                patch.set_facecolor(col)
                patch.set_edgecolor(edgecolor)
        elif hasattr(ax, "artists"):
            for patch in ax.artists:
                patch.set_facecolor(color)
                patch.set_edgecolor(edgecolor)

        # Show descriptive stats for multiple series
        if show_desc:
            for i, col in enumerate(df.columns):
                col_data = df[col].dropna()
                if len(col_data) > 0:
                    stats = {
                        "min": col_data.min(),
                        "Q1": col_data.quantile(0.25),
                        "median": col_data.median(),
                        "Q3": col_data.quantile(0.75),
                        "max": col_data.max(),
                    }
                    x_pos = i + 1
                    for stat_name, stat_val in stats.items():
                        ax.text(
                            x_pos + 0.15, stat_val, stat_name, fontsize=8, va="center"
                        )

    ax.set_title(title)
    ax.set_ylabel(ylabel)
    if xlabel:
        ax.set_xlabel(xlabel)


def plot_dist(
    ax: Axes,
    values: pd.Series | pd.DataFrame | Sequence[Union[int, float]],
    qdist: pd.Series | pd.DataFrame | Sequence[Union[int, float]],
    xlabel: str = "Theoretical Quantiles",
    ylabel: str = "Sample Quantiles",
    title: str = "Distribution Q-Q Plot",
    color: str | List[str] = "black",
    linecolor: str = "red",
    alpha: float = 0.6,
    show_bands: bool = True,
    band_alpha: float = 0.2,
):
    """Create a Q-Q plot comparing sample quantiles against theoretical distribution quantiles.

    Args:
        ax (Axes): Matplotlib axes object to draw the plot on
        values (pd.Series | pd.DataFrame | Sequence): Sample data values
        qdist (pd.Series | pd.DataFrame | Sequence): Theoretical quantiles from a distribution
            (e.g., from qnorm, qlnorm, qgamma, etc.)
        xlabel (str, optional): Label for the x-axis. Default: "Theoretical Quantiles"
        ylabel (str, optional): Label for the y-axis. Default: "Sample Quantiles"
        title (str, optional): Title of the plot. Default: "Distribution Q-Q Plot"
        color (str, optional): Color for the scatter points. Default: "black"
        linecolor (str, optional): Color for the reference line and bands. Default: "red"
        alpha (float, optional): Transparency for scatter points. Default: 0.6
        show_bands (bool, optional): If True, shows 95% confidence bands. Default: True
        band_alpha (float, optional): Transparency of confidence bands. Default: 0.2

    Returns:
        None: Modifies the axes object in place.

    Note:
        If the data follows the theoretical distribution, points will fall along the
        diagonal reference line (y = x) and within the confidence bands.

    Example:
        ```python
        from kma_pas import qnorm, fit_dist

        # Get fitted parameters
        res = fit_dist(data)
        params = res[res["dist_name"] == "norm"]["params"].iloc[0]

        # Calculate theoretical quantiles
        n = len(data)
        p = (np.arange(1, n + 1) - 0.5) / n
        theo = qnorm(p, **params)

        # Create Q-Q plot
        fig, ax = plt.subplots()
        plot_dist(ax, data, theo, title="Normal Q-Q Plot")
        ```
    """
    from scipy.stats import norm

    clean_data = clean_series(values)
    sdata = np.sort(clean_data)
    qdist_arr = np.array(qdist)
    n = len(sdata)

    # Calculate min/max across both axes
    min_val = min(qdist_arr.min(), sdata.min())
    max_val = max(qdist_arr.max(), sdata.max())

    # Add 5% buffer zone on each side
    range_val = max_val - min_val
    buffer = range_val * 0.15
    max_val -= buffer

    # Plot confidence bands
    if show_bands:
        # Calculate positions (probabilities) for each point
        # Using Blom's approximation: (i - 3/8) / (n + 1/4)
        positions = (np.arange(1, n + 1) - 0.375) / (n + 0.25)

        # Standard error approximation for Q-Q plot
        # SE ≈ sqrt(p(1-p)/n) / φ(Φ^(-1)(p))
        z_scores = norm.ppf(positions)
        se = np.sqrt(positions * (1 - positions) / n) / norm.pdf(z_scores)

        # Scale by standard deviation of data
        se_scaled = se * sdata.std()

        # Extrapolate SE to the full range using linear extrapolation
        # This continues the natural widening curve at the tails

        # Left edge extrapolation (SE grows as we go further left)
        slope_left = (se_scaled[1] - se_scaled[0]) / (qdist_arr[1] - qdist_arr[0])
        se_min = se_scaled[0] + slope_left * (min_val - qdist_arr[0])

        # Right edge extrapolation (SE grows as we go further right)
        slope_right = (se_scaled[-1] - se_scaled[-2]) / (qdist_arr[-1] - qdist_arr[-2])
        se_max = se_scaled[-1] + slope_right * (max_val - qdist_arr[-1])

        # Create extended arrays
        x_band = np.concatenate([[min_val], qdist_arr, [max_val]])
        se_extended = np.concatenate([[se_min], se_scaled, [se_max]])

        # 95% confidence bands around the diagonal (y = x)
        upper_band = x_band + 1.96 * se_extended
        lower_band = x_band - 1.96 * se_extended

        # Plot the bands
        ax.fill_between(x_band, lower_band, upper_band,
                        color=linecolor, alpha=band_alpha, zorder=1)

    # Plot scatter points
    plot_scatter(ax=ax, x=qdist_arr, values=sdata, color=color, alpha=alpha)

    # Plot reference line (y = x)
    plot_line(ax=ax, x=[min_val, max_val], values=[min_val, max_val], color=linecolor)  

    if title:
        ax.set_title(title)
    if xlabel:
        ax.set_xlabel(xlabel)
    if ylabel:
        ax.set_ylabel(ylabel)


def plot_poly(
    ax: Axes,
    values: pd.Series | pd.DataFrame | Sequence[Union[int, float]],
    xlabel: str = "Categories",
    ylabel: str = "Frequency",
    color: str | List[str] = "",
    labels: Sequence[Union[str, int]] = [],
    title: str = "Frequency Polygon",
    stem_color: str = "black",
    marker: str = " ",
):
    """Create a frequency polygon showing frequency distribution with connected lines.

    Args:
        ax (Axes): Matplotlib axes object to draw the plot on
        values (pd.Series | pd.DataFrame | Sequence): Frequency values for each category.
            If DataFrame, uses first column only
        xlabel (str, optional): Label for the x-axis. Default: "Categories"
        ylabel (str, optional): Label for the y-axis. Default: "Frequency"
        color (str | List[str], optional):
            - Single color: Line uses this color
            - Empty string "": Uses default blue color (default)
        labels (Sequence[str | int], optional): Labels for categories on x-axis. 
            If empty, uses indices. Default: []
        title (str, optional): Title of the plot. Default: "Frequency Polygon"
        stem_color (str, optional): Color of vertical stems from points to baseline. Default: "black"
        marker (str, optional): Marker style for data points (' ', 'o', '^', 's', etc.). 
            Default: " " (no marker)

    Returns:
        None: Modifies the axes object in place

    Note:
        Missing values (None/NaN) in the data create gaps in the line but maintain
        their position on the x-axis for proper category spacing.

    Example:
        ```python
        fig, ax = plt.subplots()
        labels = ['A', 'B', 'C', 'D', 'E']
        values = pd.Series([10, 20, 15, 25, 18])
        plot_poly(ax, values, labels=labels, title="Frequency Distribution", marker='o')
        ```
    """
    # Convert to lists
    if isinstance(values, pd.Series):
        values_list = values.tolist()
    elif isinstance(values, pd.DataFrame):
        values_list = values.iloc[:, 0].tolist()
    else:
        values_list = list(values)

    labels_list = (
        list(labels)
        if labels is not None and len(labels) > 0
        else list(range(len(values_list)))
    )

    # Handle color - if empty string, use default blue
    if color == "":
        plot_color = "blue"
    elif isinstance(color, str):
        plot_color = color
    else:
        plot_color = color[0] if color else "blue"

    # Convert labels to strings
    str_labels = [str(x) if pd.notna(x) else "NA" for x in labels_list]

    # Check if there's any valid data
    if all(pd.isna(v) for v in values_list):
        ax.text(0.5, 0.5, "No data", ha="center", va="center", transform=ax.transAxes)
        return

    # Create numeric x positions for all labels
    x_positions = np.arange(len(values_list))

    # Get only non-None values and their positions for line plotting
    valid_indices = [i for i, v in enumerate(values_list) if pd.notna(v)]
    valid_x = [x_positions[i] for i in valid_indices]
    valid_y = [values_list[i] for i in valid_indices]

    # Plot line connecting only non-None values
    if valid_x:
        ax.plot(valid_x, valid_y, color=plot_color, marker=marker)

    # Plot stems only for non-None values
    if valid_x:
        ax.stem(valid_x, valid_y, linefmt=stem_color, markerfmt=" ", basefmt=" ")

    # Show min, max, and evenly spaced labels in between
    n_labels = len(str_labels)
    if n_labels <= 10:
        tick_positions = range(n_labels)
    else:
        # Determine number of intermediate ticks (excluding min and max)
        n_ticks = min(8, n_labels - 2)  # Up to 8 intermediate ticks
        step = (n_labels - 1) / (n_ticks + 1)
        tick_positions = (
            [0] + [int(round(i * step)) for i in range(1, n_ticks + 1)] + [n_labels - 1]
        )
        # Remove duplicates and sort
        tick_positions = sorted(set(tick_positions))

    ax.set_xticks(tick_positions)
    ax.set_xticklabels([str_labels[i] for i in tick_positions])
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)


# ==================================================
# Q-Q Plot for normality testing
# ==================================================

def plot_qq(
    ax: Axes,
    values: pd.Series | Sequence[Union[int, float]],
    dist: str = "norm",
    xlabel: str = "Theoretical Quantiles",
    ylabel: str = "Sample Quantiles",
    color: str = "#2c3e50",
    title: str | None = None,
    line_color: str = "#e74c3c",
    show_legend: bool = True,
    show_bands: bool = True,
    band_alpha: float = 0.2,
) -> None:
    """Create a Q-Q (Quantile-Quantile) plot to assess distribution fit.

    A Q-Q plot compares the quantiles of the sample data against the quantiles
    of a theoretical distribution. If the data follows the distribution,
    the points will approximately lie on a straight line.

    Args:
        ax (Axes): Matplotlib axes object to draw the plot on
        values (pd.Series | Sequence): Input data to test
        dist (str, optional): Distribution to compare against. Default: "norm"
            Available: "norm", "lognorm", "gamma", "expon", "weibull", "logistic", "uniform"
        xlabel (str, optional): Label for x-axis. Default: "Theoretical Quantiles"
        ylabel (str, optional): Label for y-axis. Default: "Sample Quantiles"
        color (str, optional): Color for data points. Default: `#2c3e50`
        title (str, optional): Plot title. Default: auto-generated from dist name
        line_color (str, optional): Color for reference line. Default: `#e74c3c`
        show_legend (bool, optional): If True, shows legend. Default: True
        show_bands (bool, optional): If True, shows confidence bands (only for norm). Default: True
        band_alpha (float, optional): Transparency of confidence bands. Default: 0.2

    Returns:
        None: Modifies the axes object in place

    Example:
        ```python
        # Test normality
        plot_qq(ax, data, dist="norm", title="Q-Q Normal")

        # Test lognormality
        plot_qq(ax, data, dist="lognorm", title="Q-Q Lognormal")

        # Compare multiple distributions
        fig, axes = setup_plots(nrows=2, ncols=2)
        for ax, d in zip(axes.flat, ["norm", "lognorm", "gamma", "expon"]):
            plot_qq(ax, data, dist=d)
        ```

    Interpretation:
        - Points on the line: Data follows the distribution
        - Points within bands: Acceptable deviation (norm only)
        - Systematic deviations: Data doesn't follow the distribution
    """
    from scipy import stats

    clean_data = clean_series(values)
    n = len(clean_data)

    # Distribution mapping
    dist_map = {
        "norm": (stats.norm, "Normální"),
        "lognorm": (stats.lognorm, "Lognormální"),
        "gamma": (stats.gamma, "Gamma"),
        "expon": (stats.expon, "Exponenciální"),
        "weibull": (stats.weibull_min, "Weibull"),
        "logistic": (stats.logistic, "Logistické"),
        "uniform": (stats.uniform, "Uniformní"),
    }

    if dist not in dist_map:
        raise ValueError(f"Unknown distribution '{dist}'. Available: {list(dist_map.keys())}")

    scipy_dist, dist_display_name = dist_map[dist]

    # Auto-generate title if not provided
    if title is None:
        title = f"Q-Q Plot: {dist_display_name}"

    # Fit distribution and get probplot data
    params = scipy_dist.fit(clean_data)
    (theoretical_quantiles, sample_quantiles), (slope, intercept, r) = stats.probplot(
        clean_data, dist=scipy_dist, sparams=params[:-2] if len(params) > 2 else (), plot=None
    )
    
    # Plot confidence bands (like R's qqplot)
    if show_bands:
        # Calculate standard error for each quantile
        # Using the approximation for normal Q-Q plot bands
        # Based on the quantile positions
        sorted_data = np.sort(clean_data)
        
        # Calculate positions (probabilities) for each point
        # Using Blom's approximation: (i - 3/8) / (n + 1/4)
        positions = (np.arange(1, n + 1) - 0.375) / (n + 0.25)
        
        # Standard error approximation for Q-Q plot
        # SE ≈ sqrt(p(1-p)/n) / φ(z_p) where φ is the PDF at theoretical quantile
        from scipy.stats import norm
        
        # Calculate standard errors
        se = np.sqrt(positions * (1 - positions) / n) / norm.pdf(theoretical_quantiles)
        
        # Scale by the slope to get SE in data units
        se_scaled = se * slope * clean_data.std()
        
        # Confidence bands (approximately 95% confidence)
        upper_band = slope * theoretical_quantiles + intercept + 1.96 * se_scaled
        lower_band = slope * theoretical_quantiles + intercept - 1.96 * se_scaled
        
        # Plot the bands
        ax.fill_between(theoretical_quantiles, lower_band, upper_band,
                        color=line_color, alpha=band_alpha, 
                        label='95% Confidence Band' if show_legend else None)
    
    # Plot the points
    ax.scatter(theoretical_quantiles, sample_quantiles, color=color, alpha=0.7, s=30,
               zorder=3, label='Sample Data' if show_legend and show_bands else None)
    
    # Plot the reference line
    # Use the full range of theoretical quantiles for the line
    line_x = np.array([theoretical_quantiles.min(), theoretical_quantiles.max()])
    line_y = slope * line_x + intercept
    ax.plot(line_x, line_y, color=line_color, linewidth=2, zorder=2,
            label=f"y = {slope:.2f}x + {intercept:.2f}" if show_legend else None)
    
    # Add grid for better readability
    ax.grid(True, alpha=0.3, linestyle='--', zorder=1)
    
    # Set labels and title
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.set_title(title)
    
    if show_legend:
        ax.legend()


# ==================================================
# Distribution plotting functions
# ==================================================

def plot_pmf(
    ax: Axes,
    x: Union[np.ndarray, List[int], pd.Series],
    values: Union[np.ndarray, List[float], pd.Series],
    xlabel: str = "x",
    ylabel: str = "P(X = x)",
    color: str = "green",
    title: str = "Probability Mass Function",
    marker_size: int = 8,
) -> None:
    """Plot probability mass function for discrete distributions (like R's plot with type='h').
    
    Creates a stem plot with points showing the probability mass at each value.
    Perfect for visualizing binomial, Poisson, geometric distributions, etc.
    
    Args:
        ax (Axes): Matplotlib axes object to draw the plot on
        x (np.ndarray | List[int] | pd.Series): x-values (discrete values)
        pmf_values (np.ndarray | List[float] | pd.Series): Probability mass at each x
        xlabel (str, optional): Label for x-axis. Default: "x"
        ylabel (str, optional): Label for y-axis. Default: "P(X = x)"
        color (str, optional): Color for stems and points. Default: "green"
        title (str, optional): Plot title. Default: "Probability Mass Function"
        marker_size (int, optional): Size of markers at each point. Default: 8
    
    Returns:
        None: Modifies the axes object in place
    
    Example:
        ```python
        from kma_pas import dbinom, plot_pmf, setup_plots, show_plots
        import numpy as np
        # Plot binomial PMF
        fig, ax = setup_plots()
        x = np.arange(0, 11)
        pmf = dbinom(x, size=10, prob=0.5)
        plot_pmf(ax, x, pmf, title="Bi(10, 0.5) PMF")
        show_plots()
        ```
    
    R equivalent:
        plot(0:10, dbinom(0:10, 10, 0.5), col=3, type="h")
        points(0:10, dbinom(0:10, 10, 0.5), col=3, pch=19)
    """
    # Convert to numpy arrays for consistent handling
    if isinstance(x, pd.Series):
        x_vals = x.values
    else:
        x_vals = np.array(x)
    
    if isinstance(values, pd.Series):
        pmf_vals = values.values
    else:
        pmf_vals = np.array(values)
    
    # Create stem plot (vertical lines from baseline to points)
    markerline, stemlines, baseline = ax.stem(x_vals, pmf_vals, linefmt=color, 
                                               markerfmt=' ', basefmt=' ')
    stemlines.set_linewidth(2)
    
    # Add points at the top of each stem
    ax.plot(x_vals, pmf_vals, 'o', color=color, markersize=marker_size, zorder=3)
    
    # Set labels and title
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.set_title(title)
    ax.set_ylim(bottom=0)
    
    # Add light grid
    ax.grid(True, alpha=0.3, linestyle='--', axis='y')


def plot_cdf(
    ax: Axes,
    x: Union[np.ndarray, List[int], pd.Series],
    values: Union[np.ndarray, List[float], pd.Series],
    xlabel: str = "x",
    ylabel: str = "P(X ≤ x)",
    color: str = "green",
    title: str = "Cumulative Distribution Function",
    marker_size: int = 6,
    show_steps: bool = True,
) -> None:
    """Plot cumulative distribution function for discrete distributions (like R's step plot).
    
    Creates a step plot showing the cumulative probability at each value,
    with optional vertical dotted lines connecting the steps.
    
    Args:
        ax (Axes): Matplotlib axes object to draw the plot on
        x (np.ndarray | List[int] | pd.Series): x-values (discrete values)
        cdf_values (np.ndarray | List[float] | pd.Series): Cumulative probability at each x
        xlabel (str, optional): Label for x-axis. Default: "x"
        ylabel (str, optional): Label for y-axis. Default: "P(X ≤ x)"
        color (str, optional): Color for lines and points. Default: "green"
        title (str, optional): Plot title. Default: "Cumulative Distribution Function"
        marker_size (int, optional): Size of markers at each point. Default: 6
        show_steps (bool, optional): If True, shows vertical dotted lines at jumps. Default: True
    
    Returns:
        None: Modifies the axes object in place
    
    Example:
        ```python
        from kma_pas import pbinom, plot_cdf, setup_plots, show_plots
        import numpy as np
        # Plot binomial CDF
        fig, ax = setup_plots()
        x = np.arange(0, 11)
        cdf = pbinom(x, size=10, prob=0.5)
        plot_cdf(ax, x, cdf, title="Bi(10, 0.5) CDF")
        show_plots()
        ```
    
    R equivalent:
        plot(0:10, pbinom(0:10, 10, 0.5), col=3, ylim=c(0,1), pch=20)
        for(i in 0:10) {
          lines(c(i-1,i), c(pbinom(i-1,10,0.5), pbinom(i-1,10,0.5)), col=3)
          lines(c(i,i), c(pbinom(i-1,10,0.5), pbinom(i,10,0.5)), col=3, lty=3)
        }
    """
    # Convert to numpy arrays for consistent handling
    if isinstance(x, pd.Series):
        x_vals = x.values
    else:
        x_vals = np.array(x)
    
    if isinstance(values, pd.Series):
        cdf_vals = values.values
    else:
        cdf_vals = np.array(values)
    
    # Plot points at each discrete value
    ax.plot(x_vals, cdf_vals, 'o', color=color, markersize=marker_size, zorder=3)
    
    # Draw horizontal lines and vertical jumps
    for i in range(len(x_vals)):
        # Horizontal line from previous point to current x
        if i > 0:
            ax.hlines(cdf_vals[i-1], x_vals[i-1], x_vals[i], colors=color, linewidth=1.5)
        
        # Vertical dotted line showing the jump at this point
        if show_steps:
            y_bottom = cdf_vals[i-1] if i > 0 else 0
            ax.vlines(x_vals[i], y_bottom, cdf_vals[i], colors=color, 
                     linestyles='dotted', linewidth=1.5)
    
    # Set labels and title
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.set_title(title)
    ax.set_ylim(0, 1)

    # Add light grid
    ax.grid(True, alpha=0.3, linestyle='--')


# ==================================================
# Heatmap plotting
# ==================================================

def plot_heatmap(
    ax: Axes,
    values: pd.DataFrame | np.ndarray,
    xlabel: str = "",
    ylabel: str = "",
    title: str = "Heatmap",
    cmap: str = "YlOrRd",
    show_values: bool = True,
    fmt: str = ".2f",
    annot_size: int = 10,
    cbar: bool = True,
    cbar_label: str = "",
    xlabels: Sequence[str] | None = None,
    ylabels: Sequence[str] | None = None,
    vmin: float | None = None,
    vmax: float | None = None,
) -> None:
    """Create a heatmap visualization of matrix data.

    Displays a 2D matrix as colored cells, with optional value annotations.
    Useful for correlation matrices, contingency tables, and frequency tables.

    Args:
        ax (Axes): Matplotlib axes object to draw the plot on
        values (pd.DataFrame | np.ndarray): 2D data to visualize.
            - DataFrame: Uses index and columns as labels
            - np.ndarray: Uses numeric indices unless xlabels/ylabels provided
        xlabel (str, optional): Label for x-axis. Default: ""
        ylabel (str, optional): Label for y-axis. Default: ""
        title (str, optional): Plot title. Default: "Heatmap"
        cmap (str, optional): Colormap name (e.g., "YlOrRd", "Blues", "viridis", "coolwarm").
            Default: "YlOrRd"
        show_values (bool, optional): If True, displays values in each cell. Default: True
        fmt (str, optional): Format string for annotations (e.g., ".2f", "d", ".1%"). Default: ".2f"
        annot_size (int, optional): Font size for annotations. Default: 10
        cbar (bool, optional): If True, shows colorbar. Default: True
        cbar_label (str, optional): Label for colorbar. Default: ""
        xlabels (Sequence[str], optional): Custom labels for x-axis (columns). Default: None
        ylabels (Sequence[str], optional): Custom labels for y-axis (rows). Default: None
        vmin (float, optional): Minimum value for color scale. Default: None (auto)
        vmax (float, optional): Maximum value for color scale. Default: None (auto)

    Returns:
        None: Modifies the axes object in place

    Example:
        ```python
        # Correlation matrix
        fig, ax = setup_plots()
        corr = df[['x', 'y', 'z']].corr()
        plot_heatmap(ax, corr, title="Correlation Matrix", cmap="coolwarm", fmt=".2f")
        show_plots()
        ```

        ```python
        # Contingency table
        fig, ax = setup_plots()
        ct = pd.crosstab(df['category'], df['group'])
        plot_heatmap(ax, ct, title="Frequency Table", fmt="d", cmap="Blues")
        show_plots()
        ```

    R equivalent:
        heatmap(as.matrix(data), col=heat.colors(20))
    """
    # Convert to numpy array and extract labels
    if isinstance(values, pd.DataFrame):
        data = values.values
        if xlabels is None:
            xlabels = [str(c) for c in values.columns]
        if ylabels is None:
            ylabels = [str(i) for i in values.index]
    else:
        data = np.array(values)
        if xlabels is None:
            xlabels = [str(i) for i in range(data.shape[1])]
        if ylabels is None:
            ylabels = [str(i) for i in range(data.shape[0])]

    # Create heatmap
    im = ax.imshow(data, cmap=cmap, aspect='auto', vmin=vmin, vmax=vmax)

    # Add colorbar
    if cbar:
        cb = ax.figure.colorbar(im, ax=ax)
        if cbar_label:
            cb.set_label(cbar_label)

    # Set ticks and labels
    ax.set_xticks(np.arange(data.shape[1]))
    ax.set_yticks(np.arange(data.shape[0]))
    ax.set_xticklabels(xlabels)
    ax.set_yticklabels(ylabels)

    # Rotate x labels for better readability
    plt.setp(ax.get_xticklabels(), rotation=45, ha="right", rotation_mode="anchor")

    # Add value annotations
    if show_values:
        # Determine text color based on background
        thresh = (data.max() + data.min()) / 2 if vmax is None else (vmax + (vmin or data.min())) / 2
        for i in range(data.shape[0]):
            for j in range(data.shape[1]):
                val = data[i, j]
                # Use white text on dark cells, black on light cells
                text_color = "white" if val > thresh else "black"
                # Format the value
                if fmt == "d":
                    text = str(int(val))
                elif fmt.endswith("%"):
                    text = f"{val:{fmt}}"
                else:
                    text = f"{val:{fmt}}"
                ax.text(j, i, text, ha="center", va="center",
                       color=text_color, fontsize=annot_size)

    # Set labels and title
    if xlabel:
        ax.set_xlabel(xlabel)
    if ylabel:
        ax.set_ylabel(ylabel)
    ax.set_title(title)

# Cullen-Frey graph for distribution identification
# ==================================================

def plot_cullen_frey(
    ax: Axes,
    skewness: float,
    kurtosis: float,
    discrete: bool = False,
    boot_skewness: Union[List[float], np.ndarray, None] = None,
    boot_kurtosis: Union[List[float], np.ndarray, None] = None,
    title: str = "Cullen and Frey graph",
    obs_color: str = "red",
    boot_color: str = "orange",
) -> None:
    """Create a Cullen-Frey skewness-kurtosis plot for distribution identification.

    The Cullen-Frey graph plots squared skewness vs kurtosis to help identify
    which theoretical distribution best fits empirical data.

    Args:
        ax: Matplotlib axes object
        skewness: Sample skewness
        kurtosis: Sample kurtosis (Pearson's, not excess)
        discrete: If True, shows discrete distributions
        boot_skewness: Bootstrap skewness values
        boot_kurtosis: Bootstrap kurtosis values
        title: Plot title
        obs_color: Color for observed data point
        boot_color: Color for bootstrap points
    """
    
    # Plot bootstrap points first (background)
    if boot_skewness is not None and boot_kurtosis is not None:
        boot_skew_sq = np.array(boot_skewness) ** 2
        ax.scatter(boot_skew_sq, boot_kurtosis, alpha=0.4, s=20, c=boot_color,
                   label='bootstrap', zorder=1, edgecolors='none')

    if discrete:
        _plot_cullen_frey_discrete(ax)
    else:
        _plot_cullen_frey_continuous(ax)

    # Plot observed data point (on top)
    skew_sq = skewness ** 2
    ax.scatter(skew_sq, kurtosis, marker='o', s=250, c=obs_color,
               label='Empirical\ndata', edgecolors='black', linewidths=1.5, zorder=10)

    # Labels and formatting
    ax.set_xlabel('square of skewness', fontsize=11)
    ax.set_ylabel('kurtosis', fontsize=11)
    ax.set_title(title, fontsize=13, fontweight='bold')

    # Set axis limits (Y inverted: low kurtosis at top)
    ax.set_xlim(-0.1, 4.2)
    ax.set_ylim(11, 0.8)

    # Legend
    ax.legend(loc='upper right', fontsize=9, framealpha=0.9,
              title='Theoretical')
    ax.grid(True, alpha=0.2, linestyle='-', linewidth=0.5)


def _plot_cullen_frey_continuous(ax: Axes) -> None:
    """Plot theoretical continuous distributions."""

    # === Gamma line (simple linear relationship) ===
    # Gamma: skewness² = 4/k, kurtosis = 3 + 6/k = 3 + 1.5*skewness²
    gamma_x = np.linspace(0, 4.2, 100)
    gamma_y = 3 + 1.5 * gamma_x

    # === Beta distribution area (above gamma line = lower kurtosis) ===
    # Lower boundary: gamma line
    # Upper boundary: gamma_y - offset, where offset goes from 2 at x=0 to 3 at x=4.2
    offset = 2 + (gamma_x / 4.2)  # Linear interpolation from 2 to 3
    beta_upper = gamma_y - offset  # Above gamma (lower kurtosis)

    # Create polygon: gamma line forward, upper boundary backward
    fill_x = np.concatenate([gamma_x, gamma_x[::-1]])
    fill_y = np.concatenate([gamma_y, beta_upper[::-1]])
    ax.fill(fill_x, fill_y, alpha=0.25, color='lightblue', zorder=0)
    ax.text(2.0, 2.5, 'beta', fontsize=10, style='italic', ha='center')

    # Draw gamma line
    ax.plot(gamma_x, gamma_y, 'g--', linewidth=1.5, label='gamma', zorder=3)

    # === Lognormal line ===
    # Computed parametrically from sigma
    sigmas = np.linspace(0.001, 1.5, 300)
    ln_skew_sq = [0]  # Start at origin (normal)
    ln_kurt = [3]
    for sigma in sigmas:
        s2 = sigma ** 2
        es2 = np.exp(s2)
        skew = (es2 + 2) * np.sqrt(es2 - 1)
        kurt = np.exp(4*s2) + 2*np.exp(3*s2) + 3*np.exp(2*s2) - 3
        if skew**2 <= 4.5 and kurt <= 12:
            ln_skew_sq.append(skew ** 2)
            ln_kurt.append(kurt)

    ax.plot(ln_skew_sq, ln_kurt, 'b--', linewidth=1.5, label='lognormal', zorder=3)

    # === Reference points (with legend entries) ===
    # Normal: skewness=0, kurtosis=3
    ax.scatter(0, 3, marker='*', s=200, c='black',
               linewidths=0, zorder=5, label='normal')

    # Uniform: skewness=0, kurtosis=9/5=1.8
    ax.scatter(0, 1.8, marker='^', s=100, c='black',
               linewidths=0, zorder=5, label='uniform')

    # Exponential: skewness²=4, kurtosis=9
    ax.scatter(4, 9, marker='o', s=100, c='black',
               linewidths=0, zorder=5, label='exponential')

    # Logistic: skewness=0, kurtosis=4.2
    ax.scatter(0, 4.2, marker='D', s=80, c='black',
               linewidths=0, zorder=5, label='logistic')


def _plot_cullen_frey_discrete(ax: Axes) -> None:
    """Plot theoretical discrete distributions."""
    
    # === Poisson line ===
    lambdas = np.linspace(0.5, 50, 200)
    pois_skew_sq = (1 / np.sqrt(lambdas)) ** 2
    pois_kurt = 3 + 1 / lambdas
    
    mask = (pois_skew_sq <= 4.2) & (pois_kurt >= 0.8)
    ax.plot(pois_skew_sq[mask], pois_kurt[mask], 'b--', linewidth=1.5,
            label='Poisson', zorder=3)
    
    # === Negative binomial area ===
    nb_points = []
    for r in np.linspace(0.5, 30, 40):
        for p in np.linspace(0.05, 0.95, 40):
            try:
                skew = (2 - p) / np.sqrt(r * (1 - p))
                kurt = 3 + 6/r + p**2 / (r * (1 - p))
                if 0 <= skew**2 <= 4.2 and 0.8 <= kurt <= 11:
                    nb_points.append((skew**2, kurt))
            except (ZeroDivisionError, ValueError):
                pass
    
    if nb_points:
        nb_x, nb_y = zip(*nb_points)
        ax.scatter(nb_x, nb_y, alpha=0.08, s=8, c='gray', marker='s', zorder=0)
    
    ax.text(1.5, 5.5, 'negative binomial', fontsize=9, style='italic')
    
    # Normal reference
    ax.scatter(0, 3, marker='*', s=200, c='black', zorder=5)
    ax.text(0.15, 3, 'normal', fontsize=9, va='center')


def abline(
    ax: Axes,
    a: float | None = None,
    b: float | None = None,
    h: float | None = None,
    v: float | None = None,
    model = None,
    color: str = "red",
    linestyle: str = "-",
    linewidth: float = 1.5,
    alpha: float = 0.8,
    label: str | None = None,
    **kwargs
):
    """Add straight lines to a plot (like R's abline()).

    This function adds reference lines to an existing plot. You can specify:
    - A line with intercept and slope (a, b)
    - A horizontal line at y=h
    - A vertical line at x=v
    - A regression line from a LinearModel object

    Args:
        ax (Axes): Matplotlib axes object to draw the line on
        a (float, optional): Intercept of the line (used with b)
        b (float, optional): Slope of the line (used with a)
        h (float, optional): Y-value for horizontal line
        v (float, optional): X-value for vertical line
        model (LinearModel, optional): Linear model object (from lm()).
            If provided, draws the regression line using model coefficients.
            For simple regression only (one predictor).
        color (str, optional): Line color. Default: "red"
        linestyle (str, optional): Line style ('-', '--', '-.', ':'). Default: "-"
        linewidth (float, optional): Line width. Default: 1.5
        alpha (float, optional): Line transparency (0-1). Default: 0.8
        label (str, optional): Label for legend. Default: None
        **kwargs: Additional arguments passed to ax.axline() or ax.axhline()/axvline()

    Returns:
        The line object that was added to the plot

    Examples:
        ```python
        from kma_pas.graphs import setup_plots, plot_scatter, abline
        from kma_pas import lm
        import pandas as pd

        # Setup
        _, ax = setup_plots()
        df = pd.DataFrame({"x": [1, 2, 3, 4, 5], "y": [2, 4, 5, 4, 5]})
        plot_scatter(ax, df["y"], x=df["x"])

        # Add regression line from model
        model = lm("y ~ x", data=df)
        abline(ax, model=model, color="red")

        # Add horizontal reference line
        abline(ax, h=3, color="blue", linestyle="--")

        # Add line with slope=2, intercept=1
        abline(ax, a=1, b=2, color="green")
        ```

    R equivalent:
        abline(a, b)
        abline(h=value)
        abline(v=value)
        abline(lm_model)

    Note:
        - Exactly one of (a,b), h, v, or model must be specified
        - When using model, it must be a simple linear regression (one predictor)
    """
    # Count how many line specifications were provided
    specs_provided = sum([
        a is not None and b is not None,
        h is not None,
        v is not None,
        model is not None
    ])

    if specs_provided == 0:
        raise ValueError("Must specify one of: (a, b), h, v, or model")
    if specs_provided > 1:
        raise ValueError("Specify only one of: (a, b), h, v, or model")

    # Handle different line types
    if h is not None:
        # Horizontal line
        line = ax.axhline(
            y=h,
            color=color,
            linestyle=linestyle,
            linewidth=linewidth,
            alpha=alpha,
            label=label,
            **kwargs
        )
    elif v is not None:
        # Vertical line
        line = ax.axvline(
            x=v,
            color=color,
            linestyle=linestyle,
            linewidth=linewidth,
            alpha=alpha,
            label=label,
            **kwargs
        )
    elif model is not None:
        # Regression line from LinearModel
        try:
            # Import here to avoid circular dependency
            from kma_pas.regression import LinearModel

            if not isinstance(model, LinearModel):
                raise TypeError("model must be a LinearModel object (from lm())")

            # Check if simple regression
            if model._X.shape[1] != 2:
                raise ValueError(
                    "abline with model only works for simple linear regression (one predictor). "
                    "For multiple regression, use plot() method instead."
                )

            # Extract intercept and slope
            intercept = model.coefficients[0]
            slope = model.coefficients[1]

            # Get current axis limits
            xlim = ax.get_xlim()

            # Calculate y values at the limits
            y1 = intercept + slope * xlim[0]
            y2 = intercept + slope * xlim[1]

            # Draw line using two points
            line = ax.plot(
                xlim,
                [y1, y2],
                color=color,
                linestyle=linestyle,
                linewidth=linewidth,
                alpha=alpha,
                label=label,
                **kwargs
            )[0]

        except ImportError:
            raise ImportError("LinearModel not available. Install kma_pas.regression module.")

    else:
        # Line with intercept (a) and slope (b)
        if a is None or b is None:
            raise ValueError("Both a (intercept) and b (slope) must be provided")

        # Get current axis limits
        xlim = ax.get_xlim()

        # Calculate y values at the limits: y = a + b*x
        y1 = a + b * xlim[0]
        y2 = a + b * xlim[1]

        # Draw line using two points
        line = ax.plot(
            xlim,
            [y1, y2],
            color=color,
            linestyle=linestyle,
            linewidth=linewidth,
            alpha=alpha,
            label=label,
            **kwargs
        )[0]

    return line
