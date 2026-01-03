# Table of Contents

* [kma\_pas.graphs](#kma_pas.graphs)
  * [setup\_plots](#kma_pas.graphs.setup_plots)
  * [show\_plots](#kma_pas.graphs.show_plots)
  * [plot\_bar](#kma_pas.graphs.plot_bar)
  * [plot\_pie](#kma_pas.graphs.plot_pie)
  * [plot\_hist](#kma_pas.graphs.plot_hist)
  * [plot\_line](#kma_pas.graphs.plot_line)
  * [plot\_scatter](#kma_pas.graphs.plot_scatter)
  * [plot\_box](#kma_pas.graphs.plot_box)
  * [plot\_distribution](#kma_pas.graphs.plot_distribution)
  * [plot\_poly](#kma_pas.graphs.plot_poly)
  * [plot\_qq](#kma_pas.graphs.plot_qq)
  * [plot\_pmf](#kma_pas.graphs.plot_pmf)
  * [plot\_cdf](#kma_pas.graphs.plot_cdf)
  * [plot\_heatmap](#kma_pas.graphs.plot_heatmap)
  * [plot\_cullen\_frey](#kma_pas.graphs.plot_cullen_frey)

<a id="kma_pas.graphs"></a>

# kma_pas.graphs

<a id="kma_pas.graphs.setup_plots"></a>

#### kma_pas.graphs.setup_plots

```python
def setup_plots(nrows: int = 1,
                ncols: int = 1,
                figsize: Tuple[int, int] = (10, 6),
                maximize: bool = True,
                experimental: bool = False,
                gap: float = 50) -> Tuple[Figure, Tuple]
```

Setup the plotting environment and create figure with subplots.

**Arguments**:

- `nrows` _int, optional_ - Number of subplot rows. Default: 1
- `ncols` _int, optional_ - Number of subplot columns. Default: 1
- `figsize` _Tuple[int, int], optional_ - Figure size as (width, height) in inches. Default: (10, 6)
- `maximize` _bool, optional_ - If True, attempts to maximize the window (GUI backends only). Default: True
- `experimental` _bool, optional_ - If True, allows grids larger than 3x3. Default: False
- `gap` _float, optional_ - Gap between subplots in millimeters. Default: 10
  

**Returns**:

  Tuple[Figure, Axes]:
  - Figure: Matplotlib figure object
  - Axes: Matplotlib axes object(s). Returns:
  - Single Axes if nrows=1 and ncols=1
  - 1D array of Axes if nrows=1 or ncols=1 (but not both)
  - 2D array of Axes if nrows>1 and ncols>1
  

**Example**:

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

<a id="kma_pas.graphs.show_plots"></a>

#### kma_pas.graphs.show_plots

```python
def show_plots()
```

Display all created plots in a window.

Call this function after creating all plots to display them.
Blocks execution until the plot window is closed.

**Returns**:

  None
  

**Example**:

    ```python
    fig, ax = setup_plots()
    plot_hist(ax, data)
    show_plots()  # Opens plot window
    ```

<a id="kma_pas.graphs.plot_bar"></a>

#### kma_pas.graphs.plot_bar

```python
def plot_bar(ax: Axes,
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
             horizontal: bool = False)
```

Create a bar graph with single or grouped/stacked bars.

**Arguments**:

- `ax` _Axes_ - Matplotlib axes object to draw the plot on
  values (pd.Series | pd.DataFrame | Sequence):
  - pd.Series or list: Creates a simple bar chart with one bar per value
  - pd.DataFrame: Creates grouped or stacked bars (one group per row, one series per column)
- `xlabel` _str, optional_ - Label for the x-axis. Default: "Categories"
- `ylabel` _str, optional_ - Label for the y-axis. Default: "Frequency"
  color (str | List[str], optional):
  - Single color string (e.g., "red", `#FF0000`): All bars use this color
  - List of colors: Each bar/series gets a different color
  - Empty string "": Automatically selects colors from palette (default)
- `labels` _Sequence[str | int], optional_ - Custom labels for categories on x-axis.
  If empty, uses indices
- `title` _str, optional_ - Title of the plot. Default: "Bar Graph"
- `edgecolor` _str, optional_ - Color of bar edges. Default: "black"
- `show_values` _bool, optional_ - If True, displays values on top of bars. Default: False
- `stacked` _bool, optional_ - If True and values is DataFrame, creates stacked bars. Default: False
- `rotated` _int, optional_ - Rotation angle for x-axis labels in degrees. Default: 0
- `width` _float, optional_ - Width of bars (0.0 to 1.0). Default: 0.8
- `horizontal` _bool, optional_ - If True, creates horizontal bars. Default: False
  

**Returns**:

- `None` - Modifies the axes object in place
  

**Example**:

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

<a id="kma_pas.graphs.plot_pie"></a>

#### kma_pas.graphs.plot_pie

```python
def plot_pie(ax: Axes,
             values: pd.Series | Sequence[Union[int, float]],
             color: str | List[str] = "",
             labels: Sequence[Union[str, int]] = [],
             title: str = "Pie Chart",
             edgecolor: str = "black",
             show_values: bool = False,
             precision: int = 1)
```

Create a pie chart showing proportions of categorical data.

**Arguments**:

- `ax` _Axes_ - Matplotlib axes object to draw the plot on
- `values` _pd.Series | Sequence_ - Values for each pie slice (will be converted to percentages)
- `xlabel` _str, optional_ - X-axis label (not typically used for pie charts). Default: ""
- `ylabel` _str, optional_ - Y-axis label (not typically used for pie charts). Default: ""
  color (str | List[str], optional):
  - Single color: Not recommended for pie charts
  - List of colors: Each slice gets a different color
  - Empty string "": Automatically selects colors from palette (default)
- `labels` _Sequence[str | int], optional_ - Labels for each slice. If empty, uses indices
- `title` _str, optional_ - Title of the plot. Default: ""
- `edgecolor` _str, optional_ - Color of slice edges. Default: "black"
- `show_values` _bool, optional_ - If True, displays percentages in labels. Default: False
- `precision` _int, optional_ - Decimal places for percentage values. Default: 1
  

**Returns**:

- `None` - Modifies the axes object in place
  

**Example**:

    ```python
    fig, ax = plt.subplots()
    values = pd.Series([30, 50, 20])
    labels = ['Category A', 'Category B', 'Category C']
    plot_pie(ax, values, labels=labels, title="Market Share", show_values=True)
    ```

<a id="kma_pas.graphs.plot_hist"></a>

#### kma_pas.graphs.plot_hist

```python
def plot_hist(ax: Axes,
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
              density: bool = False)
```

Create a histogram showing the distribution of continuous data.

**Arguments**:

- `ax` _Axes_ - Matplotlib axes object to draw the plot on
- `values` _pd.Series | pd.DataFrame | Sequence_ - Raw data values to bin into histogram.
  If DataFrame, uses first column only
- `xlabel` _str, optional_ - Label for the x-axis. Default: "Values"
- `ylabel` _str, optional_ - Label for the y-axis. Default: "Frequency"
- `color` _str | List[str], optional_ - Color for histogram bars. Default: "blue"
- `title` _str, optional_ - Title of the plot. Default: "Histogram"
- `edgecolor` _str, optional_ - Color of bar edges. Default: "black"
- `alpha` _float, optional_ - Transparency level (0.0-1.0). Default: 0.7
- `breaks` _int | str, optional_ - Number of bins or binning method. Default: "Sturges"
  - int: Fixed number of bins
  - "Sturges": Sturges' formula (default, like R)
  - "Scott": Scott's rule
  - "FD": Freedman-Diaconis rule
  - "Rice": Rice rule
  - "Sqrt": Square root rule
- `break_type` _str, optional_ - Binning strategy. Default: "pretty"
  - "pretty": Nice round numbers (like R)
  - "uniform": Exact data range
- `show_values` _bool, optional_ - If True, displays counts on top of bars. Default: False
- `density` _bool, optional_ - If True, plots probability density instead of frequency.
  This makes the histogram compatible with density curves from dnorm().
  Area under histogram = 1. Default: False
  

**Returns**:

- `None` - Modifies the axes object in place
  

**Example**:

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

<a id="kma_pas.graphs.plot_line"></a>

#### kma_pas.graphs.plot_line

```python
def plot_line(ax: Axes,
              values: pd.Series | pd.DataFrame | Sequence[Union[int, float]],
              xlabel: str = "",
              ylabel: str = "",
              color: str | List[str] = "blue",
              x: List[Union[int, float]] | pd.Series | None = None,
              title: str = "",
              linestyle: str = "-",
              fill: str | None = None,
              fill_alpha: float = 0.3)
```

Create a line graph connecting data points.

**Arguments**:

- `ax` _Axes_ - Matplotlib axes object to draw the plot on
  values (pd.Series | pd.DataFrame | Sequence):
  - If x parameter provided: y-values for the line
  - pd.DataFrame with 2 columns: First column = x, second column = y
  - pd.Series: y-values, uses indices as x-values
- `xlabel` _str, optional_ - Label for the x-axis. If empty, preserves existing label. Default: ""
- `ylabel` _str, optional_ - Label for the y-axis. If empty, preserves existing label. Default: ""
- `color` _str | List[str], optional_ - Line color. Default: "blue"
- `x` _pd.Series | List, optional_ - X-values for the line. If None, derives from values. Default: None
- `title` _str, optional_ - Title of the plot. If empty, preserves existing title. Default: ""
- `linestyle` _str, optional_ - Line style ('-', '--', '-.', ':'). Default: "-"
- `fill` _str, optional_ - Fill color for area under the curve. If None, no fill. Default: None
- `fill_alpha` _float, optional_ - Transparency of fill (0.0-1.0). Default: 0.3
  

**Returns**:

- `None` - Modifies the axes object in place. Preserves existing labels if not explicitly provided.
  

**Example**:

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

<a id="kma_pas.graphs.plot_scatter"></a>

#### kma_pas.graphs.plot_scatter

```python
def plot_scatter(ax: Axes,
                 values: pd.Series | pd.DataFrame
                 | Sequence[Union[int, float]],
                 xlabel: str = "",
                 ylabel: str = "",
                 color: str | List[str] = "blue",
                 x: List[int] | pd.Series | None = None,
                 title: str = "",
                 size: Union[int, List[int], pd.Series, None] = None,
                 alpha: float = 0.6)
```

Create a scatter plot showing the relationship between two variables.

**Arguments**:

- `ax` _Axes_ - Matplotlib axes object to draw the plot on
  values (pd.Series | pd.DataFrame | Sequence):
  - If x parameter provided: y-values for the scatter points
  - pd.DataFrame with 2 columns: First column = x, second column = y
  - pd.DataFrame (crosstab): Index = x, columns = y, values = frequencies/sizes
  - pd.Series: y-values, uses indices as x-values
- `xlabel` _str, optional_ - Label for the x-axis. If empty, preserves existing label. Default: ""
- `ylabel` _str, optional_ - Label for the y-axis. If empty, preserves existing label. Default: ""
- `color` _str | List[str], optional_ - Marker color. Default: "blue"
- `x` _pd.Series | List, optional_ - X-values for the scatter points. If None, derives from values. Default: None
- `title` _str, optional_ - Title of the plot. If empty, preserves existing title. Default: ""
- `size` _int | List | pd.Series, optional_ - Marker sizes. If None, uses default size. Default: None
- `alpha` _float, optional_ - Transparency of points (0.0-1.0). Lower values make overlapping points visible. Default: 0.6
  

**Returns**:

- `None` - Modifies the axes object in place. Preserves existing labels if not explicitly provided.
  

**Example**:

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

<a id="kma_pas.graphs.plot_box"></a>

#### kma_pas.graphs.plot_box

```python
def plot_box(ax: Axes,
             values: pd.Series | pd.DataFrame | Sequence[int | float],
             xlabel: str = "Values",
             ylabel: str = "Frequency",
             color: str | List[str] = "yellow",
             range: Tuple[float, float] | float | int = 1.5,
             title: str = "Box Plot",
             edgecolor: str = "orange",
             labels: List[str] = [],
             show_desc: bool = False)
```

Create a box plot (box-and-whisker diagram) for visualizing data distribution.

**Arguments**:

- `ax` _Axes_ - Matplotlib axes object to draw the plot on
  values (pd.Series | pd.DataFrame | Sequence):
  - pd.Series or list: Creates a single box plot
  - pd.DataFrame: Creates multiple box plots (one per column)
  - List of Series: Creates multiple box plots (one per series)
- `xlabel` _str, optional_ - Label for the x-axis. Default: "Values"
- `ylabel` _str, optional_ - Label for the y-axis. Default: "Frequency"
  color (str | List[str], optional):
  - Single color: All boxes use this color
  - List of colors: Each box gets a different color
- `Default` - "yellow"
- `range` _float | int, optional_ - Whisker length as multiple of IQR. Default: 1.5 (like R)
  - 1.5: Standard (shows outliers beyond 1.5*IQR)
  - Higher values: Fewer outliers shown
- `title` _str, optional_ - Title of the plot. Default: "Box Plot"
- `edgecolor` _str, optional_ - Color of box edges. Default: "orange"
- `labels` _List[str], optional_ - Labels for each box plot. Default: []
- `show_desc` _bool, optional_ - If True, displays descriptive statistics (min, Q1, median, Q3, max)
  on the plot. Default: False
  

**Returns**:

- `None` - Modifies the axes object in place
  

**Example**:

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

<a id="kma_pas.graphs.plot_distribution"></a>

#### kma_pas.graphs.plot_distribution

```python
def plot_distribution(ax: Axes,
                      values: pd.Series | pd.DataFrame
                      | Sequence[Union[int, float]],
                      xlabel: str = "Values",
                      ylabel: str = "Density",
                      color: str | List[str] = "blue",
                      bins: int = 10,
                      title: str = "Distribution Plot",
                      edgecolor: str = "black")
```

Create a distribution plot (density histogram) showing probability density.

**Arguments**:

- `ax` _Axes_ - Matplotlib axes object to draw the plot on
- `values` _pd.Series | pd.DataFrame | Sequence_ - Data values for the distribution.
  If DataFrame, uses first column only
- `xlabel` _str, optional_ - Label for the x-axis. If empty, preserves existing label. Default: "Values"
- `ylabel` _str, optional_ - Label for the y-axis. If empty, preserves existing label. Default: "Density"
- `color` _str | List[str], optional_ - Color for the histogram. Default: "blue"
- `bins` _int, optional_ - Number of bins for the histogram. Default: 10
- `title` _str, optional_ - Title of the plot. If empty, preserves existing title. Default: "Distribution Plot"
- `edgecolor` _str, optional_ - Color of bin edges. Default: "black"
  

**Returns**:

- `None` - Modifies the axes object in place. Preserves existing labels if not explicitly provided.
  

**Notes**:

  Unlike plot_hist which shows frequencies, this shows density (probabilities).
  The area under the curve integrates to 1.0.
  

**Example**:

    ```python
    fig, ax = plt.subplots()
    data = pd.Series(np.random.randn(1000))
    plot_distribution(ax, data, title="Normal Distribution", bins=30)
    ```

<a id="kma_pas.graphs.plot_poly"></a>

#### kma_pas.graphs.plot_poly

```python
def plot_poly(ax: Axes,
              values: pd.Series | pd.DataFrame | Sequence[Union[int, float]],
              xlabel: str = "Categories",
              ylabel: str = "Frequency",
              color: str | List[str] = "",
              labels: Sequence[Union[str, int]] = [],
              title: str = "Frequency Polygon",
              stem_color: str = "black",
              marker: str = " ")
```

Create a frequency polygon showing frequency distribution with connected lines.

**Arguments**:

- `ax` _Axes_ - Matplotlib axes object to draw the plot on
- `values` _pd.Series | pd.DataFrame | Sequence_ - Frequency values for each category.
  If DataFrame, uses first column only
- `xlabel` _str, optional_ - Label for the x-axis. Default: "Categories"
- `ylabel` _str, optional_ - Label for the y-axis. Default: "Frequency"
  color (str | List[str], optional):
  - Single color: Line uses this color
  - Empty string "": Uses default blue color (default)
- `labels` _Sequence[str | int], optional_ - Labels for categories on x-axis.
  If empty, uses indices. Default: []
- `title` _str, optional_ - Title of the plot. Default: "Frequency Polygon"
- `stem_color` _str, optional_ - Color of vertical stems from points to baseline. Default: "black"
- `marker` _str, optional_ - Marker style for data points (' ', 'o', '^', 's', etc.).
- `Default` - " " (no marker)
  

**Returns**:

- `None` - Modifies the axes object in place
  

**Notes**:

  Missing values (None/NaN) in the data create gaps in the line but maintain
  their position on the x-axis for proper category spacing.
  

**Example**:

    ```python
    fig, ax = plt.subplots()
    labels = ['A', 'B', 'C', 'D', 'E']
    values = pd.Series([10, 20, 15, 25, 18])
    plot_poly(ax, values, labels=labels, title="Frequency Distribution", marker='o')
    ```

<a id="kma_pas.graphs.plot_qq"></a>

#### kma_pas.graphs.plot_qq

```python
def plot_qq(ax: Axes,
            values: pd.Series | Sequence[Union[int, float]],
            xlabel: str = "Theoretical Quantiles",
            ylabel: str = "Sample Quantiles",
            color: str = "#2c3e50",
            title: str = "Q-Q Plot",
            line_color: str = "#e74c3c",
            show_legend: bool = True,
            show_bands: bool = True,
            band_alpha: float = 0.2) -> None
```

Create a Q-Q (Quantile-Quantile) plot to assess normality.

A Q-Q plot compares the quantiles of the sample data against the quantiles
of a theoretical normal distribution. If the data is normally distributed,
the points will approximately lie on a straight line.

**Arguments**:

- `ax` _Axes_ - Matplotlib axes object to draw the plot on
- `values` _pd.Series | Sequence_ - Input data to test for normality
- `xlabel` _str, optional_ - Label for x-axis (theoretical quantiles). Default: "Theoretical Quantiles"
- `ylabel` _str, optional_ - Label for y-axis (sample quantiles). Default: "Sample Quantiles"
- `color` _str, optional_ - Color for data points. Default: `#2c3e50`
- `title` _str, optional_ - Plot title. Default: "Q-Q Plot"
- `line_color` _str, optional_ - Color for reference line. Default: `#e74c3c`
- `show_legend` _bool, optional_ - If True, shows legend with regression line equation. Default: True
- `show_bands` _bool, optional_ - If True, shows confidence bands around the line (like R). Default: True
- `band_alpha` _float, optional_ - Transparency of confidence bands. Default: 0.2
  

**Returns**:

- `None` - Modifies the axes object in place
  

**Example**:

    ```python
    fig, ax = plt.subplots()
    import numpy as np
    # Normal data - points should lie on line
    normal_data = pd.Series(np.random.normal(0, 1, 100))
    plot_qq(ax, normal_data, title="Normal Data Q-Q Plot")
    plt.show()
    # Without confidence bands
    plot_qq(ax, normal_data, show_bands=False)
    plt.show()
    # Skewed data - points will deviate from line
    skewed_data = pd.Series(np.random.exponential(1, 100))
    plot_qq(ax, skewed_data, title="Skewed Data Q-Q Plot")
    plt.show()
    ```
  
  Interpretation:
  - Points on the line: Data follows normal distribution
  - Points within bands: Acceptable deviation from normality
  - S-shaped curve: Heavy-tailed distribution
  - Inverted S-curve: Light-tailed distribution
  - Points above line at ends: Right-skewed
  - Points below line at ends: Left-skewed

<a id="kma_pas.graphs.plot_pmf"></a>

#### kma_pas.graphs.plot_pmf

```python
def plot_pmf(ax: Axes,
             x: Union[np.ndarray, List[int], pd.Series],
             values: Union[np.ndarray, List[float], pd.Series],
             xlabel: str = "x",
             ylabel: str = "P(X = x)",
             color: str = "green",
             title: str = "Probability Mass Function",
             marker_size: int = 8) -> None
```

Plot probability mass function for discrete distributions (like R's plot with type='h').

Creates a stem plot with points showing the probability mass at each value.
Perfect for visualizing binomial, Poisson, geometric distributions, etc.

**Arguments**:

- `ax` _Axes_ - Matplotlib axes object to draw the plot on
- `x` _np.ndarray | List[int] | pd.Series_ - x-values (discrete values)
- `pmf_values` _np.ndarray | List[float] | pd.Series_ - Probability mass at each x
- `xlabel` _str, optional_ - Label for x-axis. Default: "x"
- `ylabel` _str, optional_ - Label for y-axis. Default: "P(X = x)"
- `color` _str, optional_ - Color for stems and points. Default: "green"
- `title` _str, optional_ - Plot title. Default: "Probability Mass Function"
- `marker_size` _int, optional_ - Size of markers at each point. Default: 8
  

**Returns**:

- `None` - Modifies the axes object in place
  

**Example**:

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

<a id="kma_pas.graphs.plot_cdf"></a>

#### kma_pas.graphs.plot_cdf

```python
def plot_cdf(ax: Axes,
             x: Union[np.ndarray, List[int], pd.Series],
             values: Union[np.ndarray, List[float], pd.Series],
             xlabel: str = "x",
             ylabel: str = "P(X ≤ x)",
             color: str = "green",
             title: str = "Cumulative Distribution Function",
             marker_size: int = 6,
             show_steps: bool = True) -> None
```

Plot cumulative distribution function for discrete distributions (like R's step plot).

Creates a step plot showing the cumulative probability at each value,
with optional vertical dotted lines connecting the steps.

**Arguments**:

- `ax` _Axes_ - Matplotlib axes object to draw the plot on
- `x` _np.ndarray | List[int] | pd.Series_ - x-values (discrete values)
- `cdf_values` _np.ndarray | List[float] | pd.Series_ - Cumulative probability at each x
- `xlabel` _str, optional_ - Label for x-axis. Default: "x"
- `ylabel` _str, optional_ - Label for y-axis. Default: "P(X ≤ x)"
- `color` _str, optional_ - Color for lines and points. Default: "green"
- `title` _str, optional_ - Plot title. Default: "Cumulative Distribution Function"
- `marker_size` _int, optional_ - Size of markers at each point. Default: 6
- `show_steps` _bool, optional_ - If True, shows vertical dotted lines at jumps. Default: True
  

**Returns**:

- `None` - Modifies the axes object in place
  

**Example**:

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

<a id="kma_pas.graphs.plot_heatmap"></a>

#### kma_pas.graphs.plot_heatmap

```python
def plot_heatmap(ax: Axes,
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
                 vmax: float | None = None) -> None
```

Create a heatmap visualization of matrix data.

Displays a 2D matrix as colored cells, with optional value annotations.
Useful for correlation matrices, contingency tables, and frequency tables.

**Arguments**:

- `ax` _Axes_ - Matplotlib axes object to draw the plot on
- `values` _pd.DataFrame | np.ndarray_ - 2D data to visualize.
  - DataFrame: Uses index and columns as labels
  - np.ndarray: Uses numeric indices unless xlabels/ylabels provided
- `xlabel` _str, optional_ - Label for x-axis. Default: ""
- `ylabel` _str, optional_ - Label for y-axis. Default: ""
- `title` _str, optional_ - Plot title. Default: "Heatmap"
- `cmap` _str, optional_ - Colormap name (e.g., "YlOrRd", "Blues", "viridis", "coolwarm").
- `Default` - "YlOrRd"
- `show_values` _bool, optional_ - If True, displays values in each cell. Default: True
- `fmt` _str, optional_ - Format string for annotations (e.g., ".2f", "d", ".1%"). Default: ".2f"
- `annot_size` _int, optional_ - Font size for annotations. Default: 10
- `cbar` _bool, optional_ - If True, shows colorbar. Default: True
- `cbar_label` _str, optional_ - Label for colorbar. Default: ""
- `xlabels` _Sequence[str], optional_ - Custom labels for x-axis (columns). Default: None
- `ylabels` _Sequence[str], optional_ - Custom labels for y-axis (rows). Default: None
- `vmin` _float, optional_ - Minimum value for color scale. Default: None (auto)
- `vmax` _float, optional_ - Maximum value for color scale. Default: None (auto)
  

**Returns**:

- `None` - Modifies the axes object in place
  

**Example**:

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

<a id="kma_pas.graphs.plot_cullen_frey"></a>

#### kma_pas.graphs.plot_cullen_frey

```python
def plot_cullen_frey(ax: Axes,
                     skewness: float,
                     kurtosis: float,
                     discrete: bool = False,
                     boot_skewness: Union[List[float], np.ndarray,
                                          None] = None,
                     boot_kurtosis: Union[List[float], np.ndarray,
                                          None] = None,
                     title: str = "Cullen and Frey graph",
                     obs_color: str = "red",
                     boot_color: str = "orange") -> None
```

Create a Cullen-Frey skewness-kurtosis plot for distribution identification.

The Cullen-Frey graph plots squared skewness vs kurtosis to help identify
which theoretical distribution best fits empirical data.

**Arguments**:

- `ax` - Matplotlib axes object
- `skewness` - Sample skewness
- `kurtosis` - Sample kurtosis (Pearson's, not excess)
- `discrete` - If True, shows discrete distributions
- `boot_skewness` - Bootstrap skewness values
- `boot_kurtosis` - Bootstrap kurtosis values
- `title` - Plot title
- `obs_color` - Color for observed data point
- `boot_color` - Color for bootstrap points

