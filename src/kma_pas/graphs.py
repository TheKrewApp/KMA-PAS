from typing import List, Literal, Tuple, Union, Sequence, Any, cast
from matplotlib.axes import Axes
from matplotlib.figure import Figure
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from kma_pas.internal import clean_series

"""
Module to create common types of graphs using pandas and matplotlib.

functions:
- plot_bar: Create a bar graph (supports grouped/stacked with DataFrame input).
- plot_pie: Create a pie chart.
- plot_histogram: Create a histogram (supports multiple series with DataFrame).
- plot_line: Create a line graph.
- plot_scatter: Create a scatter plot.
- plot_box: Create a box plot (single or multiple, accepts DataFrame from pivot).
- plot_distribution: Create a distribution plot.
- plot_frequency_polygon: Create a frequency polygon.
"""


def setup_plots(
    nrows: int = 2,
    ncols: int = 3,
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
    values: List[Union[int, float]] | pd.Series | pd.DataFrame | None = None,
    bins: int | Sequence[float] = 5,
    title: str = "",
    xlabel: str = "",
    ylabel: str = "Frequency",
    color: str | None = None,
    colors: List[str] = [],
    edgecolor: str = "black",
    stacked: bool = False,
    alpha: float = 0.7,
    counts: "np.ndarray | None" = None,
):
    """Create a histogram.

    Args:
        ax: Matplotlib axes to plot on
        values: Single series/list or DataFrame for raw data (or None if using counts)
        bins: Number of bins or bin edges
        title: Plot title
        xlabel: X-axis label
        ylabel: Y-axis label
        color: Color for single histogram
        colors: List of colors for multiple histograms (when data is DataFrame)
        edgecolor: Edge color for bars
        stacked: Stack histograms (only with DataFrame)
        alpha: Transparency level
        counts: Pre-calculated counts from hist() - if provided, bins must be bin edges
    """
    # If counts are provided, plot them directly as bars
    if counts is not None:
        if not isinstance(bins, (list, np.ndarray, tuple)):
            raise ValueError("When counts are provided, bins must be an array of bin edges")
        
        bin_edges = np.array(bins)
        hist_color = color if color else "lightblue"
        
        # Plot bars using bin edges
        ax.bar(
            bin_edges[:-1],
            counts,
            width=np.diff(bin_edges),
            align='edge',
            color=hist_color,
            edgecolor=edgecolor,
            alpha=alpha,
        )
        ax.set_title(title)
        ax.set_xlabel(xlabel)
        ax.set_ylabel(ylabel)
        return
    
    # Original histogram from raw data
    if values is None:
        raise ValueError("Either values or counts must be provided")
    
    if isinstance(values, pd.DataFrame):
        # Multiple overlapping or stacked histograms
        values.plot(
            kind="hist",
            ax=ax,
            bins=bins,
            color=colors if colors and len(colors) > 0 else None,
            edgecolor=edgecolor,
            stacked=stacked,
            alpha=alpha,
        )
    else:
        # Single histogram
        clean_data = clean_series(values)
        # Use color if provided, otherwise default to lightblue
        hist_color = color if color is not None else "lightblue"
        clean_data.plot(
            kind="hist",
            ax=ax,
            bins=bins,
            color=hist_color,
            edgecolor=edgecolor,
            alpha=alpha,
        )

    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)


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


def plot_frequency_polygon(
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
    # Convert to lists and filter together
    if isinstance(values, pd.Series):
        values_list = values.tolist()
    else:
        values_list = list(values)

    labels_list = list(labels)

    # Filter out None/NA from both simultaneously
    clean_pairs = [(l, v) for l, v in zip(labels_list, values_list) if pd.notna(v)]

    if not clean_pairs:
        # No valid data to plot
        ax.text(0.5, 0.5, "No data", ha="center", va="center", transform=ax.transAxes)
        return

    clean_labels, clean_values = zip(*clean_pairs)
    clean_labels = [str(x) if pd.notna(x) else "NA" for x in clean_labels]

    # Use pandas plot method for line plot
    df = pd.Series(clean_values, index=clean_labels)
    df.plot(kind="line", ax=ax, color=color, marker=marker)
    ax.stem(clean_labels, clean_values, linefmt=stem_color, markerfmt=" ", basefmt=" ")
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
