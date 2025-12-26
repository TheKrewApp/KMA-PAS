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

<a id="kma_pas.graphs"></a>

# kma\_pas.graphs

<a id="kma_pas.graphs.setup_plots"></a>

#### setup\_plots

```python
def setup_plots(nrows: int = 1,
                ncols: int = 1,
                figsize: Tuple[int, int] = (10, 6),
                maximize: bool = True) -> Tuple[Figure, Tuple]
```

Setup the plotting environment and return figure and axes.

<a id="kma_pas.graphs.show_plots"></a>

#### show\_plots

```python
def show_plots()
```

Display all created plots.

<a id="kma_pas.graphs.plot_bar"></a>

#### plot\_bar

```python
def plot_bar(ax: Axes,
             values: pd.Series | pd.DataFrame | Sequence[Union[int, float]],
             xlabel: str = "",
             ylabel: str = "",
             color: str | List[str] = "",
             labels: Sequence[Union[str, int]] = [],
             title: str = "",
             edgecolor: str = "black",
             show_values: bool = False,
             stacked: bool = False,
             rotated: int = 0,
             width: float = 0.8,
             horizontal: bool = False)
```

Create a bar graph.

**Arguments**:

- `ax` - Matplotlib axes to plot on
- `values` - Single series/list for simple bar, or DataFrame for grouped/stacked bars
- `xlabel` - X-axis label
- `ylabel` - Y-axis label
- `color` - Color for bars (string) or list of colors. Use "" for automatic color selection.
- `labels` - Labels for x-axis categories
- `title` - Plot title
- `edgecolor` - Edge color for bars
- `show_values` - Show values on top of bars
- `stacked` - Stack bars (only works with DataFrame values)
- `rotated` - Rotation angle for x-axis labels
- `width` - Bar width
- `horizontal` - Create horizontal bars instead of vertical

<a id="kma_pas.graphs.plot_pie"></a>

#### plot\_pie

```python
def plot_pie(ax: Axes,
             values: pd.Series | Sequence[Union[int, float]],
             xlabel: str = "",
             ylabel: str = "",
             color: str | List[str] = "",
             labels: Sequence[Union[str, int]] = [],
             title: str = "",
             edgecolor: str = "black",
             show_values: bool = False,
             precision: int = 1)
```

Create a pie chart.

**Arguments**:

- `ax` - Matplotlib axes to plot on
- `values` - Values for pie slices
- `xlabel` - X-axis label (not typically used for pie charts)
- `ylabel` - Y-axis label (not typically used for pie charts)
- `color` - Color for slices (string) or list of colors. Use "" for automatic color selection.
- `labels` - Labels for each slice
- `title` - Plot title
- `edgecolor` - Edge color for slices
- `show_values` - Show percentage values on labels
- `precision` - Decimal precision for percentages

<a id="kma_pas.graphs.plot_hist"></a>

#### plot\_hist

```python
def plot_hist(ax: Axes,
              values: pd.Series | pd.DataFrame | Sequence[Union[int, float]],
              xlabel: str = "",
              ylabel: str = "Frequency",
              color: str | List[str] = "blue",
              title: str = "",
              edgecolor: str = "black",
              alpha: float = 0.7,
              breaks: int | str = "Sturges",
              break_type: str = "pretty",
              show_values: bool = False)
```

Create a histogram.

**Arguments**:

- `ax` - Matplotlib axes to plot on
- `values` - Single series/list or DataFrame for raw data
- `xlabel` - X-axis label
- `ylabel` - Y-axis label
- `color` - Color for histogram (string or list)
- `title` - Plot title
- `edgecolor` - Edge color for bars
- `alpha` - Transparency level
- `breaks` - Number of bins/subsections (default 6)
- `break_type` - Binning method - "auto", "sturges", "fd", "doane", "scott", "rice", "sqrt", "uniform", "pretty" (default "pretty")
- `show_values` - Show counts on top of bars

<a id="kma_pas.graphs.plot_line"></a>

#### plot\_line

```python
def plot_line(ax: Axes,
              values: pd.Series | pd.DataFrame | Sequence[Union[int, float]],
              xlabel: str = "",
              ylabel: str = "",
              color: str | List[str] = "blue",
              x: List[Union[int, float]] | pd.Series | None = None,
              title: str = "",
              linestyle: str = "-")
```

Create a line graph.

<a id="kma_pas.graphs.plot_scatter"></a>

#### plot\_scatter

```python
def plot_scatter(ax: Axes,
                 values: pd.Series | pd.DataFrame
                 | Sequence[Union[int, float]],
                 xlabel: str = "",
                 ylabel: str = "",
                 color: str | List[str] = "blue",
                 x: List[int] | pd.Series | None = None,
                 title: str = "")
```

Create a scatter plot.

<a id="kma_pas.graphs.plot_box"></a>

#### plot\_box

```python
def plot_box(ax: Axes,
             values: pd.Series | pd.DataFrame | Sequence[int | float],
             xlabel: str = "",
             ylabel: str = "",
             color: str | List[str] = "yellow",
             range: Tuple[float, float] | float | int = 1.5,
             title: str = "",
             edgecolor: str = "orange",
             labels: List[str] = [],
             show_desc: bool = False)
```

Create a box plot.

**Arguments**:

- `values` - Single series, list of values, or DataFrame for multiple box plots
- `xlabel` - X-axis label
- `ylabel` - Y-axis label
- `color` - Default face color for single box or all boxes
- `range` - Whisker length as multiple of IQR (default 1.5, like R's range)
- `title` - Plot title
- `edgecolor` - Edge color for boxes
- `labels` - Labels for each box plot (when values is a list)
- `show_desc` - Show descriptive statistics (min, Q1, median, Q3, max) on the plot

<a id="kma_pas.graphs.plot_distribution"></a>

#### plot\_distribution

```python
def plot_distribution(ax: Axes,
                      values: pd.Series | pd.DataFrame
                      | Sequence[Union[int, float]],
                      xlabel: str = "",
                      ylabel: str = "Density",
                      color: str | List[str] = "blue",
                      bins: int = 10,
                      title: str = "",
                      edgecolor: str = "black")
```

Create a distribution plot.

<a id="kma_pas.graphs.plot_poly"></a>

#### plot\_poly

```python
def plot_poly(ax: Axes,
              values: pd.Series | pd.DataFrame | Sequence[Union[int, float]],
              xlabel: str = "",
              ylabel: str = "",
              color: str | List[str] = "",
              labels: Sequence[Union[str, int]] = [],
              title: str = "",
              stem_color: str = "black",
              marker: str = " ")
```

Create a frequency polygon.

