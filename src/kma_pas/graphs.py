from typing import List, Tuple, Union
from matplotlib.axes import Axes
from matplotlib.figure import Figure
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

def setup_plots(nrows: int, ncols: int, figsize: Tuple[int, int]) -> Tuple[Figure, Tuple]:
    """Setup the plotting environment and return figure and axes."""
    fig, axes = plt.subplots(nrows, ncols, figsize=figsize)
    return fig, axes

def show_plots():
    """Display all created plots."""
    plt.show()



def plot_bar(ax: Axes, category: List[str] , values: List[Union[int, float]], title: str = "", xlabel: str = "", ylabel: str = "",  colors: List[str] = ["blue"], edgecolor: str = 'black'):
    """Create a bar graph."""
    ax.bar(category, values, color=colors, edgecolor=edgecolor)
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)


def plot_pie(ax: Axes, sizes: List[Union[int, float]] , labels: List[str], title: str = "", colors: List[str] = [], edgecolor: str = 'black'):
    """Create a pie chart."""
    ax.pie(sizes, labels=labels, autopct='%1.1f%%', colors=colors, wedgeprops={'edgecolor': edgecolor})
    ax.set_title(title)


def plot_histogram(ax:Axes, data: List[Union[int, float]], bins: int = 10, title: str = "", xlabel: str = "", ylabel: str = "Frequency", color: str = 'blue', edgecolor: str = 'black'):
    """Create a histogram."""
    ax.hist(data, bins=bins, color=color, edgecolor=edgecolor)
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)


def plot_line(ax:Axes, x: List[Union[int, float]], y: List[Union[int, float]], title: str = "", xlabel: str = "", ylabel: str = "",  color: str = 'blue', linestyle: str = '-'):
    """Create a line graph."""
    ax.plot(x, y, color=color, linestyle=linestyle)
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)


def plot_scatter(ax:Axes, x: List[int], y: List[int], title: str = "", xlabel: str = "", ylabel: str = "",  color: str = 'blue'):
    """Create a scatter plot."""
    ax.scatter(x, y, color=color)
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)


def plot_box(ax: Axes, data: List[Union[int, float]], title: str = "", ylabel: str = "",  color: str = 'blue'):
    """Create a box plot."""
    ax.boxplot(data, patch_artist=True, boxprops=dict(facecolor=color))
    ax.set_title(title)
    ax.set_ylabel(ylabel)


def plot_distribution(ax: Axes, data: List[Union[int, float]], bins: int = 10, title: str = "", xlabel: str = "", ylabel: str = "Density",  color: str = 'blue', edgecolor: str = 'black'):
    """Create a distribution plot."""
    ax.hist(data, bins=bins, density=True, color=color, edgecolor=edgecolor)
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)



