from typing import List, Union
import matplotlib.pyplot as plt
from numpy.typing import ArrayLike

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

def plot_bar(category: List[str] , values: List[Union[int, float]], title: str = "", xlabel: str = "", ylabel: str = "", figsize: tuple = (10, 6), color: str = 'blue', edgecolor: str = 'black'):
    """Create a bar graph."""
    plt.figure(figsize=figsize)
    plt.bar(category, values, color=color, edgecolor=edgecolor)
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.show()


def plot_pie(sizes: List[Union[int, float]] , labels: List[str], title: str = "", figsize: tuple = (8, 8), color: List[str] = [], edgecolor: str = 'black'):
    """Create a pie chart."""
    plt.figure(figsize=figsize)
    plt.pie(sizes, labels=labels, autopct='%1.1f%%', colors=color, wedgeprops={'edgecolor': edgecolor})
    plt.title(title)
    plt.show()


def plot_histogram(data: List[Union[int, float]], bins: int = 10, title: str = "", xlabel: str = "", ylabel: str = "Frequency", figsize: tuple = (10, 6), color: str = 'blue', edgecolor: str = 'black'):
    """Create a histogram."""
    plt.figure(figsize=figsize)
    plt.hist(data, bins=bins, color=color, edgecolor=edgecolor)
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.show()


def plot_line(x: List[Union[int, float]], y: List[Union[int, float]], title: str = "", xlabel: str = "", ylabel: str = "", figsize: tuple = (10, 6), color: str = 'blue', linestyle: str = '-'):
    """Create a line graph."""
    plt.figure(figsize=figsize)
    plt.plot(x, y, color=color, linestyle=linestyle)
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.show()


def plot_scatter(x: List[int], y: List[int], title: str = "", xlabel: str = "", ylabel: str = "", figsize: tuple = (10, 6), color: str = 'blue'):
    """Create a scatter plot."""
    plt.figure(figsize=figsize)
    plt.scatter(x, y, color=color)
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.show()


def plot_box(data: List[Union[int, float]], title: str = "", ylabel: str = "", figsize: tuple = (8, 6), color: str = 'blue'):
    """Create a box plot."""
    plt.figure(figsize=figsize)
    plt.boxplot(data, patch_artist=True, boxprops=dict(facecolor=color))
    plt.title(title)
    plt.ylabel(ylabel)
    plt.show()


def plot_distribution(data: List[Union[int, float]], bins: int = 10, title: str = "", xlabel: str = "", ylabel: str = "Density", figsize: tuple = (10, 6), color: str = 'blue', edgecolor: str = 'black'):
    """Create a distribution plot."""
    plt.figure(figsize=figsize)
    plt.hist(data, bins=bins, density=True, color=color, edgecolor=edgecolor)
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.show()


