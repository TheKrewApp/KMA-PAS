from typing import List, Literal, Tuple, Union, Sequence, Any, cast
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
- plot_distribution: Create a distribution plot.
- plot_poly: Create a frequency polygon.
"""


def setup_plots(
    nrows: int = 1,
    ncols: int = 1,
    figsize: Tuple[int, int] = (10, 6),
    maximize: bool = True,
) -> Tuple[Figure, Tuple]:
    """Setup the plotting environment and return figure and axes."""
    fig, axes = plt.subplots(nrows, ncols, figsize=figsize)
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
    """Display all created plots."""
    plt.show()


def plot_bar(
    ax: Axes,
    labels: Sequence[Union[str, int]],
    values: pd.Series | pd.DataFrame | Sequence[Union[int, float]],
    title: str = "",
    xlabel: str = "",
    ylabel: str = "",
    colors: List[str] = [],
    edgecolor: str = "black",
    show_values: bool = False,
    stacked: bool = False,
    rotated: int = 0,
    width: float = 0.8,
    horizontal: bool = False,
):
    """Create a bar graph.

    Args:
        ax: Matplotlib axes to plot on
        labels: Labels for x-axis categories
        values: Single series/list for simple bar, or DataFrame for grouped/stacked bars
        title: Plot title
        xlabel: X-axis label
        ylabel: Y-axis label
        colors: List of colors for bars
        edgecolor: Edge color for bars
        show_values: Show values on top of bars
        stacked: Stack bars (only works with DataFrame values)
        rotated: Rotation angle for x-axis labels
        width: Bar width
        horizontal: Create horizontal bars instead of vertical
    """
    # Handle DataFrame for multiple series (grouped or stacked bars)
    if isinstance(values, pd.DataFrame):
        df = values.copy()
        df.index = labels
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

    labels_list = list(labels)

    # Filter out None/NA from both simultaneously
    clean_pairs = [(l, v) for l, v in zip(labels_list, values_list) if pd.notna(v)]

    if not clean_pairs:
        ax.text(0.5, 0.5, "No data", ha="center", va="center", transform=ax.transAxes)
        return

    clean_labels, clean_values = zip(*clean_pairs)
    clean_labels = [str(x) if pd.notna(x) else "NA" for x in clean_labels]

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
        plot_kwargs["color"] = colors[0]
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
    labels: Sequence[Union[str, int]],
    values: pd.Series | Sequence[Union[int, float]],
    title: str = "",
    colors: List[str] = [],
    edgecolor: str = "black",
    show_values: bool = False,
    precision: int = 1,
):
    """Create a pie chart."""
    clean_values = clean_series(values)
    # Convert labels to strings and handle NA values
    base_labels = [str(x) if pd.notna(x) else "NA" for x in labels]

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
    values: pd.Series,
    title: str = "",
    xlabel: str = "",
    ylabel: str = "Frequency",
    color: str | None = None,
    edgecolor: str = "black",
    alpha: float = 0.7,
    breaks: int = 6,
    break_type: str = "pretty",
):
    """Create a histogram.

    Args:
        ax: Matplotlib axes to plot on
        values: Single series/list or DataFrame for raw data
        breaks: Number of bins/subsections (default 6)
        break_type: Binning method - "auto", "sturges", "fd", "doane", "scott", "rice", "sqrt", "uniform", "pretty" (default "pretty")
        title: Plot title
        xlabel: X-axis label
        ylabel: Y-axis label
        color: Color for single histogram
        edgecolor: Edge color for bars
        alpha: Transparency level
    """
    if values is None:
        raise ValueError("Values must be provided for histogram plotting")

    counts, bin_edges = hist(values, breaks=breaks, break_type=break_type)

    if not isinstance(bin_edges, (list, np.ndarray, tuple)):
        raise ValueError("When counts are provided, bins must be an array of bin edges")

    edges_array = np.array(bin_edges)
    hist_color = color if color else "lightblue"

    # Plot bars using bin edges
    ax.bar(
        edges_array[:-1],
        counts,
        width=np.diff(edges_array),
        align="edge",
        color=hist_color,
        edgecolor=edgecolor,
        alpha=alpha,
    )
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    return


def plot_line(
    ax: Axes,
    x: List[Union[int, float]] | pd.Series,
    y: List[Union[int, float]] | pd.Series,
    title: str = "",
    xlabel: str = "",
    ylabel: str = "",
    color: str = "blue",
    linestyle: str = "-",
):
    """Create a line graph."""
    clean_x = clean_series(x)
    clean_y = clean_series(y)

    # Use pandas plot method
    df = pd.Series(clean_y.values, index=clean_x.values)
    df.plot(kind="line", ax=ax, color=color, linestyle=linestyle)
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)


def plot_scatter(
    ax: Axes,
    x: List[int] | pd.Series,
    y: List[int] | pd.Series,
    title: str = "",
    xlabel: str = "",
    ylabel: str = "",
    color: str = "blue",
):
    """Create a scatter plot."""
    clean_x = clean_series(x)
    clean_y = clean_series(y)

    # Use pandas plot method
    df = pd.DataFrame({"x": clean_x, "y": clean_y})
    df.plot(kind="scatter", x="x", y="y", ax=ax, color=color)
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)


def plot_box(
    ax: Axes,
    data: pd.Series | pd.DataFrame | Sequence[int | float],
    range: Tuple[float, float] | float | int = 1.5,
    title: str = "",
    ylabel: str = "",
    xlabel: str = "",
    facecolor: str = "yellow",
    facecolors: List[str] = [],
    edgecolor: str = "orange",
    labels: List[str] = [],
    show_desc: bool = False,
):
    """Create a box plot.

    Args:
        data: Single series, list of values, or DataFrame for multiple box plots
        range: Whisker length as multiple of IQR (default 1.5, like R's range)
        title: Plot title
        ylabel: Y-axis label
        xlabel: X-axis label
        facecolor: Default face color for single box or all boxes
        facecolors: List of face colors for each box plot (when data is a list/DataFrame)
        edgecolor: Edge color for boxes
        labels: Labels for each box plot (when data is a list)
        show_desc: Show descriptive statistics (min, Q1, median, Q3, max) on the plot
    """
    # Handle DataFrame directly (e.g., from pivot)
    if isinstance(data, pd.DataFrame):
        data.plot(kind="box", ax=ax, whis=range, patch_artist=True)

        # Apply colors to each box
        if facecolors and hasattr(ax, "artists"):
            for patch, col in zip(ax.artists, facecolors):
                patch.set_facecolor(col)
                patch.set_edgecolor(edgecolor)
        elif hasattr(ax, "artists"):
            for patch in ax.artists:
                patch.set_facecolor(facecolor)
                patch.set_edgecolor(edgecolor)
        
        # Show descriptive stats for DataFrame
        if show_desc:
            for i, col in enumerate(data.columns):
                col_data = data[col].dropna()
                if len(col_data) > 0:
                    stats = {
                        'min': col_data.min(),
                        'Q1': col_data.quantile(0.25),
                        'median': col_data.median(),
                        'Q3': col_data.quantile(0.75),
                        'max': col_data.max()
                    }
                    x_pos = i + 1
                    for stat_name, stat_val in stats.items():
                        ax.text(x_pos + 0.15, stat_val, stat_name, 
                               fontsize=8, va='center')

    # Handle single series vs multiple series
    elif isinstance(data, pd.Series) or (
        isinstance(data, list) and len(data) > 0 and not isinstance(data[0], pd.Series)
    ):
        # Single box plot
        clean_data = clean_series(data)
        # Use pandas plot method
        df = pd.DataFrame({"data": clean_data})
        color_dict = {
            "boxes": facecolor,
            "whiskers": edgecolor,
            "medians": edgecolor,
            "caps": edgecolor,
        }
        df.plot(kind="box", ax=ax, whis=range, color=color_dict, patch_artist=True)
        
        # Show descriptive stats for single series
        if show_desc:
            stats = {
                'min': clean_data.min(),
                'Q1': clean_data.quantile(0.25),
                'median': clean_data.median(),
                'Q3': clean_data.quantile(0.75),
                'max': clean_data.max()
            }
            x_pos = 1
            for stat_name, stat_val in stats.items():
                ax.text(x_pos + 0.15, stat_val, stat_name, 
                       fontsize=8, va='center')
    else:
        # Multiple box plots from list of Series
        clean_data_dict = {
            labels[i] if labels and i < len(labels) else f"Box {i+1}": clean_series(d)
            for i, d in enumerate(data)
        }
        df = pd.DataFrame(clean_data_dict)

        color_dict = {
            "boxes": facecolor,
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
                patch.set_facecolor(facecolor)
                patch.set_edgecolor(edgecolor)
        
        # Show descriptive stats for multiple series
        if show_desc:
            for i, col in enumerate(df.columns):
                col_data = df[col].dropna()
                if len(col_data) > 0:
                    stats = {
                        'min': col_data.min(),
                        'Q1': col_data.quantile(0.25),
                        'median': col_data.median(),
                        'Q3': col_data.quantile(0.75),
                        'max': col_data.max()
                    }
                    x_pos = i + 1
                    for stat_name, stat_val in stats.items():
                        ax.text(x_pos + 0.15, stat_val, stat_name, 
                               fontsize=8, va='center')

    ax.set_title(title)
    ax.set_ylabel(ylabel)
    if xlabel:
        ax.set_xlabel(xlabel)


def plot_distribution(
    ax: Axes,
    data: List[Union[int, float]] | pd.Series,
    bins: int = 10,
    title: str = "",
    xlabel: str = "",
    ylabel: str = "Density",
    color: str = "blue",
    edgecolor: str = "black",
):
    """Create a distribution plot."""
    clean_data = clean_series(data)

    # Use pandas plot method with density parameter
    clean_data.plot(
        kind="hist", ax=ax, bins=bins, density=True, color=color, edgecolor=edgecolor
    )
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)


def plot_poly(
    ax: Axes,
    labels: Sequence[Union[str, int]],
    values: pd.Series | Sequence[Union[int, float]],
    title: str = "",
    xlabel: str = "",
    ylabel: str = "",
    color: str = "blue",
    stem_color: str = "black",
    marker: str = " ",
):
    """Create a frequency polygon."""
    # Convert to lists
    if isinstance(values, pd.Series):
        values_list = values.tolist()
    else:
        values_list = list(values)

    labels_list = list(labels)
    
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
        ax.plot(valid_x, valid_y, color=color, marker=marker)
    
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
        tick_positions = [0] + [int(round(i * step)) for i in range(1, n_ticks + 1)] + [n_labels - 1]
        # Remove duplicates and sort
        tick_positions = sorted(set(tick_positions))
    
    ax.set_xticks(tick_positions)
    ax.set_xticklabels([str_labels[i] for i in tick_positions])
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
