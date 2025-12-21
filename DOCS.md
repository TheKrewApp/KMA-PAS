# KMA-PAS Package Documentation

**Version:** 0.2.0

> [!WARNING]
> This is a work-in-progress package. Features and APIs may change in future releases. Do not rely on this documentation for API correctness.

## Overview

`kma_pas` is a Python library designed for exam preparation for the UJEP KMA PAS (Statistics) course. It provides convenient utilities for statistical analysis, data visualization, and data I/O operations, with an API inspired by R programming patterns.

## Table of Contents

- [Installation](#installation)
- [Modules](#modules)
  - [Frequency Analysis](#frequency-analysis)
  - [Graphs & Visualization](#graphs--visualization)
  - [I/O Operations](#io-operations)
  - [Utilities](#utilities)
- [Quick Start](#quick-start)
- [API Reference](#api-reference)

---

## Installation

The package requires Python 3.13+ and uses Poetry for dependency management.

```bash
poetry install
```

For development environment:

```bash
poetry shell
```

---

## Modules

### Frequency Analysis

**Module:** `kma_pas.frequency`

Functions for calculating frequency distributions of data.

#### Functions

- **`freq_abs(data, dropna=False)`**  
  Calculate absolute frequency of elements.
  - **Parameters:**
    - `data` (pd.Series): Input data series
    - `dropna` (bool): Whether to exclude NaN values (default: False)
  - **Returns:** pd.Series with absolute frequencies

- **`freq_rel(data, round=2, percentile=True, dropna=False)`**  
  Calculate relative frequency of elements.
  - **Parameters:**
    - `data` (pd.Series): Input data series
    - `round` (int): Number of decimal places (default: 2)
    - `percentile` (bool): Return as percentage (default: True)
    - `dropna` (bool): Whether to exclude NaN values (default: False)
  - **Returns:** pd.Series with relative frequencies

- **`freq_cum_abs(data, dropna=False)`**  
  Calculate cumulative absolute frequency.
  - **Parameters:**
    - `data` (pd.Series): Input data series
    - `dropna` (bool): Whether to exclude NaN values (default: False)
  - **Returns:** pd.Series with cumulative absolute frequencies

- **`freq_cum_rel(data, round=2, percentile=True, dropna=False)`**  
  Calculate cumulative relative frequency.
  - **Parameters:**
    - `data` (pd.Series): Input data series
    - `round` (int): Number of decimal places (default: 2)
    - `percentile` (bool): Return as percentage (default: True)
    - `dropna` (bool): Whether to exclude NaN values (default: False)
  - **Returns:** pd.Series with cumulative relative frequencies

---

### Graphs & Visualization

**Module:** `kma_pas.graphs`

Functions for creating various types of plots using matplotlib.

#### Setup Functions

- **`setup_plots(nrows, ncols, figsize)`**  
  Setup the plotting environment and return figure and axes.
  - **Parameters:**
    - `nrows` (int): Number of rows in subplot grid
    - `ncols` (int): Number of columns in subplot grid
    - `figsize` (Tuple[int, int]): Figure size as (width, height)
  - **Returns:** Tuple of (Figure, Axes)

- **`show_plots()`**  
  Display all created plots.

#### Plot Functions

- **`plot_bar(ax, labels, values, title="", xlabel="", ylabel="", colors=["blue"], edgecolor="black", show_values=False)`**  
  Create a bar chart.
  - **Parameters:**
    - `ax` (Axes): Matplotlib axes object
    - `labels` (Sequence): Category labels
    - `values` (pd.Series | Sequence): Values to plot
    - `title` (str): Plot title
    - `xlabel` (str): X-axis label
    - `ylabel` (str): Y-axis label
    - `colors` (List[str]): Bar colors
    - `edgecolor` (str): Bar edge color
    - `show_values` (bool): Display values on bars

- **`plot_pie(ax, labels, values, title="", colors=[], edgecolor="black", show_values=False)`**  
  Create a pie chart.
  - **Parameters:**
    - `ax` (Axes): Matplotlib axes object
    - `labels` (Sequence): Slice labels
    - `values` (pd.Series | Sequence): Values to plot
    - `title` (str): Plot title
    - `colors` (List[str]): Slice colors
    - `edgecolor` (str): Slice edge color
    - `show_values` (bool): Show absolute values with percentages

- **`plot_histogram(ax, data, bins=10, title="", xlabel="", ylabel="Frequency", color="blue", edgecolor="black")`**  
  Create a histogram.
  - **Parameters:**
    - `ax` (Axes): Matplotlib axes object
    - `data` (List | pd.Series): Data to plot
    - `bins` (int | Sequence): Number of bins or bin edges
    - `title` (str): Plot title
    - `xlabel` (str): X-axis label
    - `ylabel` (str): Y-axis label
    - `color` (str): Bar color
    - `edgecolor` (str): Bar edge color

- **`plot_line(ax, x, y, title="", xlabel="", ylabel="", color="blue", linestyle="-")`**  
  Create a line graph.
  - **Parameters:**
    - `ax` (Axes): Matplotlib axes object
    - `x` (List | pd.Series): X-axis data
    - `y` (List | pd.Series): Y-axis data
    - `title` (str): Plot title
    - `xlabel` (str): X-axis label
    - `ylabel` (str): Y-axis label
    - `color` (str): Line color
    - `linestyle` (str): Line style

- **`plot_scatter(ax, x, y, title="", xlabel="", ylabel="", color="blue")`**  
  Create a scatter plot.
  - **Parameters:**
    - `ax` (Axes): Matplotlib axes object
    - `x` (List | pd.Series): X-axis data
    - `y` (List | pd.Series): Y-axis data
    - `title` (str): Plot title
    - `xlabel` (str): X-axis label
    - `ylabel` (str): Y-axis label
    - `color` (str): Point color

- **`plot_box(ax, data, title="", ylabel="", color="blue")`**  
  Create a box plot.
  - **Parameters:**
    - `ax` (Axes): Matplotlib axes object
    - `data` (List | pd.Series): Data to plot
    - `title` (str): Plot title
    - `ylabel` (str): Y-axis label
    - `color` (str): Box color

- **`plot_distribution(ax, data, bins=10, title="", xlabel="", ylabel="Density", color="blue", edgecolor="black")`**  
  Create a distribution plot (normalized histogram).
  - **Parameters:**
    - `ax` (Axes): Matplotlib axes object
    - `data` (List | pd.Series): Data to plot
    - `bins` (int): Number of bins
    - `title` (str): Plot title
    - `xlabel` (str): X-axis label
    - `ylabel` (str): Y-axis label
    - `color` (str): Bar color
    - `edgecolor` (str): Bar edge color

- **`plot_frequency_polygon(ax, labels, values, title="", xlabel="", ylabel="", color="blue", stem_color="black", marker=" ")`**  
  Create a frequency polygon.
  - **Parameters:**
    - `ax` (Axes): Matplotlib axes object
    - `labels` (Sequence): Category labels
    - `values` (pd.Series | Sequence): Values to plot
    - `title` (str): Plot title
    - `xlabel` (str): X-axis label
    - `ylabel` (str): Y-axis label
    - `color` (str): Line color
    - `stem_color` (str): Stem color
    - `marker` (str): Marker style

---

### I/O Operations

**Module:** `kma_pas.io`

Functions for reading and writing data in various formats.

#### Read Functions

- **`load_rdata(filepath)`**  
  Load RData files into pandas DataFrames.
  - **Parameters:**
    - `filepath` (str): Path to RData file
  - **Returns:** Dict[str, pd.DataFrame] - Dictionary of DataFrames

- **`load_json_df(filepath)`**  
  Load JSON file into a DataFrame.
  - **Parameters:**
    - `filepath` (str): Path to JSON file
  - **Returns:** pd.DataFrame

- **`load_csv(filepath)`**  
  Load CSV file into a DataFrame.
  - **Parameters:**
    - `filepath` (str): Path to CSV file
  - **Returns:** pd.DataFrame

#### Write Functions

- **`save_rdata(data, filepath)`**  
  Save dictionary of DataFrames to RData file.
  - **Parameters:**
    - `data` (Dict[str, pd.DataFrame]): Dictionary with single DataFrame
    - `filepath` (str): Output file path
  - **Note:** Currently supports only single DataFrame

- **`save_json(data, filepath)`**  
  Save data to JSON, handling NumPy types automatically.
  - **Parameters:**
    - `data` (Any): Data to save
    - `filepath` (str): Output file path

- **`save_csv(data, filepath)`**  
  Save DataFrame to CSV file.
  - **Parameters:**
    - `data` (pd.DataFrame): DataFrame to save
    - `filepath` (str): Output file path

---

### Utilities

**Module:** `kma_pas.utilities`

R-inspired utility functions for data manipulation.

- **`unique(data, dropna=True)`**  
  Get unique elements from a Series.
  - **Parameters:**
    - `data` (pd.Series): Input series
    - `dropna` (bool): Drop NaN values (default: True)
  - **Returns:** pd.Series with unique values

- **`table(data)`**  
  Create a frequency table (like R's `table()`).
  - **Parameters:**
    - `data` (pd.Series): Input series
  - **Returns:** pd.Series with value counts

- **`prop_table(data, percentile=True)`**  
  Create a proportion table (like R's `prop.table()`).
  - **Parameters:**
    - `data` (pd.Series): Input series
    - `percentile` (bool): Return as percentage (default: True)
  - **Returns:** pd.Series with proportions

- **`cbind(data)`**  
  Combine Series as columns (like R's `cbind()`).
  - **Parameters:**
    - `data` (List[Tuple[str, pd.Series]]): List of (name, series) tuples
  - **Returns:** pd.DataFrame

- **`droplevels(data, categories=[])`**  
  Drop levels from a categorical Series.
  - **Parameters:**
    - `data` (pd.Series): Categorical series
    - `categories` (List[str]): Categories to drop (default: drop unused)
  - **Returns:** pd.Series with categories removed

- **`min(data)`**  
  Return the minimum value from the Series.
  - **Parameters:**
    - `data` (pd.Series): Input series
  - **Returns:** float

- **`max(data)`**  
  Return the maximum value from the Series.
  - **Parameters:**
    - `data` (pd.Series): Input series
  - **Returns:** float

---

## Quick Start

### Basic Usage Example

```python
import pandas as pd
from kma_pas import (
    freq_abs, freq_rel, freq_cum_abs, freq_cum_rel,
    plot_bar, plot_pie, setup_plots, show_plots,
    load_csv, save_json,
    unique, table
)

# Load data
data = load_csv("data/example.csv")

# Frequency analysis
abs_freq = freq_abs(data['category'])
rel_freq = freq_rel(data['category'], percentile=True)

# Create visualizations
fig, axes = setup_plots(1, 2, (12, 5))

plot_bar(
    axes[0],
    labels=abs_freq.index,
    values=abs_freq.values,
    title="Absolute Frequency",
    xlabel="Category",
    ylabel="Count"
)

plot_pie(
    axes[1],
    labels=rel_freq.index,
    values=rel_freq.values,
    title="Relative Frequency",
    show_values=True
)

show_plots()
```

### Working with R Data

```python
from kma_pas import load_rdata, save_csv

# Load R data file
datasets = load_rdata("data/statistics.RData")

# Access the first dataset
df = list(datasets.values())[0]

# Save as CSV
save_csv(df, "output/data.csv")
```

### Statistical Analysis

```python
import pandas as pd
from kma_pas import table, prop_table, cbind, unique

data = pd.Series(['A', 'B', 'A', 'C', 'B', 'A'])

# Get unique values
uniq = unique(data)

# Create frequency tables
freq_table = table(data)
prop_table_result = prop_table(data, percentile=True)

# Combine into DataFrame
result = cbind([
    ('Frequency', freq_table),
    ('Percentage', prop_table_result)
])

print(result)
```

---

## Dependencies

- **numpy** (>=2.3.5, <3.0.0)
- **pandas** (>=2.3.3, <3.0.0)
- **scipy** (>=1.16.3, <2.0.0)
- **statsmodels** (>=0.14.6, <0.15.0)
- **rdata** (>=1.0.0, <2.0.0)
- **matplotlib** (>=3.10.8, <4.0.0)
- **pyreadr** (>=0.5.4, <0.6.0)

---

## Development

### Development Dependencies

- **black** - Code formatter
- **ruff** - Linter
- **mypy** - Type checker
- **pytest** - Testing framework

### Running Tests

```bash
poetry run pytest
```

### Code Formatting

```bash
poetry run black src/
```

### Linting

```bash
poetry run ruff check src/
```

---

## Authors

- [Martin Kopecký](https://gitlab.com/kopytkg)
- [Matěj Bureš](https://github.com/BuwikSan)

## License

Project is licensed under the [GPL-3.0 License](LICENSE).

---

## Notes

- The package is specifically designed for the UJEP KMA PAS statistics course
- API design is inspired by R programming patterns to ease transition for R users
- All plotting functions automatically handle NaN values
- Character encoding defaults to UTF-8 for all I/O operations
