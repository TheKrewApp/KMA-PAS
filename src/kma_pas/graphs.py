from typing import List, Tuple, Union, Sequence, Any, cast
from matplotlib.axes import Axes
from matplotlib.figure import Figure
import pandas as pd
import matplotlib.pyplot as plt

from kma_pas.internal import clean_series

"""
Module to create common types of graphs using matplotlib.

functions:
- plot_bar: Create a bar graph.
- plot_pie: Create a pie chart.
- plot_histogram: Create a histogram.
- plot_line: Create a line graph.
- plot_scatter: Create a scatter plot.
- plot_box: Create a box plot.
- plot_distribution: Create a distribution plot.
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
    values: pd.Series | Sequence[Union[int, float]],
    title: str = "",
    xlabel: str = "",
    ylabel: str = "",
    colors: List[str] = ["blue"],
    edgecolor: str = "black",
    show_values: bool = False,
):
    """Create a bar graph."""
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

    ax.bar(clean_labels, clean_values, color=colors, edgecolor=edgecolor)
    if show_values:
        for i, v in enumerate(clean_values):
            ax.text(i, v + max(clean_values) * 0.01, str(v), ha="center", va="bottom")
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)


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

        autopct_func = None
    else:
        formatted_labels = base_labels
        autopct_func = None

    ax.pie(
        clean_values,
        labels=formatted_labels,
        autopct=autopct_func,
        colors=colors,
        wedgeprops={"edgecolor": edgecolor},
    )
    ax.set_title(title)


def plot_histogram(
    ax: Axes,
    data: List[Union[int, float]] | pd.Series,
    bins: int | Sequence[float] = 5,
    title: str = "",
    xlabel: str = "",
    ylabel: str = "Frequency",
    color: str = "lightblue",
    edgecolor: str = "black",
):
    """Create a histogram."""
    clean_data = clean_series(data)

    ax.hist(clean_data, bins=bins, color=color, edgecolor=edgecolor)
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

    ax.plot(clean_x, clean_y, color=color, linestyle=linestyle)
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

    ax.scatter(clean_x, clean_y, color=color)
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)


def plot_box(
    ax: Axes,
    data: List[Union[int, float]] | pd.Series | List[pd.Series],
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
        data: Single series or list of series for multiple box plots
        range: Whisker length as multiple of IQR (default 1.5, like R's range)
        title: Plot title
        ylabel: Y-axis label
        xlabel: X-axis label
        facecolor: Default face color for single box or all boxes
        facecolors: List of face colors for each box plot (when data is a list)
        edgecolor: Edge color for boxes
        labels: Labels for each box plot (when data is a list)
    """
    # Handle single series vs multiple series
    if isinstance(data, pd.Series) or (
        isinstance(data, list) and len(data) > 0 and not isinstance(data[0], pd.Series)
    ):
        # Single box plot
        clean_data = clean_series(data)
        ax.boxplot(
            clean_data,
            patch_artist=True,
            boxprops=dict(facecolor=facecolor, edgecolor=edgecolor),
            whis=range,
        )
    else:
        # Multiple box plots - convert to list of arrays
        clean_data_list = [clean_series(d).astype(float).to_numpy() for d in data]
        bp = ax.boxplot(
            clean_data_list,
            patch_artist=True,
            whis=range,
        )

        # Set tick labels if provided
        if labels:
            ax.set_xticklabels(labels)

        # Apply colors to each box
        if facecolors:
            for patch, col in zip(bp["boxes"], facecolors):
                patch.set_facecolor(col)
                patch.set_edgecolor(edgecolor)
        else:
            for patch in bp["boxes"]:
                patch.set_facecolor(facecolor)
                patch.set_edgecolor(edgecolor)

    ax.set_title(title)
    ax.set_ylabel(ylabel)
    if xlabel:
        ax.set_xlabel(xlabel)


def plot_box_grouped(
    ax: Axes,
    data: pd.Series,
    groups: pd.Series,
    title: str = "",
    ylabel: str = "",
    xlabel: str = "",
    facecolors: List[str] = [],
    facecolor: str = "yellow",
    edgecolor: str = "orange",
    range: float = 1.5,
):
    """Create grouped box plots (like R's boxplot(y ~ x)).

    Args:
        data: Numeric data to plot (like Length)
        groups: Categorical grouping variable (like Origin)
        title: Plot title
        ylabel: Y-axis label
        xlabel: X-axis label
        facecolors: List of colors for each group's box
        facecolor: Default face color if facecolors not provided
        edgecolor: Edge color for boxes
        range: Whisker length as multiple of IQR (default 1.5, like R's range)
    """
    # Ensure data is a Series
    if not isinstance(data, pd.Series):
        data = pd.Series(data)
    if not isinstance(groups, pd.Series):
        groups = pd.Series(groups)

    # Get unique groups and sort them
    unique_groups = sorted(groups.dropna().unique())

    # Create list of data for each group
    grouped_data = []
    for g in unique_groups:
        group_data = data[groups == g]
        if isinstance(group_data, pd.Series):
            group_data = group_data.dropna().astype(float).to_numpy()
        else:
            group_data = pd.Series(group_data).dropna().astype(float).to_numpy()
        grouped_data.append(group_data)

    bp = ax.boxplot(
        grouped_data,
        patch_artist=True,
        whis=range,
    )

    # Set labels
    ax.set_xticklabels(unique_groups)

    # Apply colors
    if facecolors:
        for patch, col in zip(bp["boxes"], facecolors):
            patch.set_facecolor(col)
            patch.set_edgecolor(edgecolor)
    else:
        for patch in bp["boxes"]:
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

    ax.hist(clean_data, bins=bins, density=True, color=color, edgecolor=edgecolor)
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

    ax.plot(clean_labels, clean_values, color=color, marker=marker)
    ax.stem(clean_labels, clean_values, linefmt=stem_color, markerfmt=" ", basefmt=" ")
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
