from typing import List, Tuple, Union, Sequence
from matplotlib.axes import Axes
from matplotlib.figure import Figure
import pandas as pd
import matplotlib.pyplot as plt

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


def _clean_series(data: pd.Series | Sequence[Union[int, float]]) -> pd.Series:
    """Remove NaN values from a pandas Series."""
    if isinstance(data, pd.Series):
        clean_data = data.dropna()
        return clean_data
    else:
        clean_data = [x for x in data if x is not None and pd.notna(x)]
        return pd.Series(clean_data)


def setup_plots(
    nrows: int, ncols: int, figsize: Tuple[int, int]
) -> Tuple[Figure, Tuple]:
    """Setup the plotting environment and return figure and axes."""
    fig, axes = plt.subplots(nrows, ncols, figsize=figsize)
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
):
    """Create a pie chart."""
    clean_values = _clean_series(values)
    # Convert labels to strings and handle NA values
    formatted_labels = [str(x) if pd.notna(x) else "NA" for x in labels]

    # Show absolute values with percentages if requested
    if show_values:

        def make_autopct(values):
            def my_autopct(pct):
                total = sum(values)
                val = int(round(pct * total / 100.0))
                return f"{val}\n({pct:.1f}%)"

            return my_autopct

        autopct_func = make_autopct(clean_values)
    else:
        autopct_func = "%1.1f%%"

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
    bins: int | Sequence[float] = 10,
    title: str = "",
    xlabel: str = "",
    ylabel: str = "Frequency",
    color: str = "blue",
    edgecolor: str = "black",
):
    """Create a histogram."""
    clean_data = _clean_series(data)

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
    clean_x = _clean_series(x)
    clean_y = _clean_series(y)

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
    clean_x = _clean_series(x)
    clean_y = _clean_series(y)

    ax.scatter(clean_x, clean_y, color=color)
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)


def plot_box(
    ax: Axes,
    data: List[Union[int, float]] | pd.Series,
    title: str = "",
    ylabel: str = "",
    color: str = "blue",
):
    """Create a box plot."""
    clean_data = _clean_series(data)

    ax.boxplot(clean_data, patch_artist=True, boxprops=dict(facecolor=color))
    ax.set_title(title)
    ax.set_ylabel(ylabel)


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
    clean_data = _clean_series(data)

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
