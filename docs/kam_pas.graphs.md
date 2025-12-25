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
  * [plot\_frequency\_polygon](#kma_pas.graphs.plot_frequency_polygon)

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
             horizontal: bool = False)
```

Create a bar graph.

**Arguments**:

- `ax` - Matplotlib axes to plot on
- `labels` - Labels for x-axis categories
- `values` - Single series/list for simple bar, or DataFrame for grouped/stacked bars
- `title` - Plot title
- `xlabel` - X-axis label
- `ylabel` - Y-axis label
- `colors` - List of colors for bars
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
             labels: Sequence[Union[str, int]],
             values: pd.Series | Sequence[Union[int, float]],
             title: str = "",
             colors: List[str] = [],
             edgecolor: str = "black",
             show_values: bool = False,
             precision: int = 1)
```

Create a pie chart.

<a id="kma_pas.graphs.plot_hist"></a>

#### plot\_hist

```python
def plot_hist(ax: Axes,
              values: pd.Series,
              title: str = "",
              xlabel: str = "",
              ylabel: str = "Frequency",
              color: str | None = None,
              edgecolor: str = "black",
              alpha: float = 0.7,
              breaks: int = 6,
              break_type: str = "pretty")
```

Create a histogram.

**Arguments**:

- `ax` - Matplotlib axes to plot on
- `values` - Single series/list or DataFrame for raw data
- `breaks` - Number of bins/subsections (default 6)
- `break_type` - Binning method - "auto", "sturges", "fd", "doane", "scott", "rice", "sqrt", "uniform", "pretty" (default "pretty")
- `title` - Plot title
- `xlabel` - X-axis label
- `ylabel` - Y-axis label
- `color` - Color for single histogram
- `edgecolor` - Edge color for bars
- `alpha` - Transparency level

<a id="kma_pas.graphs.plot_line"></a>

#### plot\_line

```python
def plot_line(ax: Axes,
              x: List[Union[int, float]] | pd.Series,
              y: List[Union[int, float]] | pd.Series,
              title: str = "",
              xlabel: str = "",
              ylabel: str = "",
              color: str = "blue",
              linestyle: str = "-")
```

Create a line graph.

<a id="kma_pas.graphs.plot_scatter"></a>

#### plot\_scatter

```python
def plot_scatter(ax: Axes,
                 x: List[int] | pd.Series,
                 y: List[int] | pd.Series,
                 title: str = "",
                 xlabel: str = "",
                 ylabel: str = "",
                 color: str = "blue")
```

Create a scatter plot.

<a id="kma_pas.graphs.plot_box"></a>

#### plot\_box

```python
def plot_box(ax: Axes,
             data: pd.Series | pd.DataFrame | Sequence[int | float],
             range: Tuple[float, float] | float | int = 1.5,
             title: str = "",
             ylabel: str = "",
             xlabel: str = "",
             facecolor: str = "yellow",
             facecolors: List[str] = [],
             edgecolor: str = "orange",
             labels: List[str] = [])
```

Create a box plot.

**Arguments**:

- `data` - Single series, list of values, or DataFrame for multiple box plots
- `range` - Whisker length as multiple of IQR (default 1.5, like R's range)
- `title` - Plot title
- `ylabel` - Y-axis label
- `xlabel` - X-axis label
- `facecolor` - Default face color for single box or all boxes
- `facecolors` - List of face colors for each box plot (when data is a list/DataFrame)
- `edgecolor` - Edge color for boxes
- `labels` - Labels for each box plot (when data is a list)

<a id="kma_pas.graphs.plot_distribution"></a>

#### plot\_distribution

```python
def plot_distribution(ax: Axes,
                      data: List[Union[int, float]] | pd.Series,
                      bins: int = 10,
                      title: str = "",
                      xlabel: str = "",
                      ylabel: str = "Density",
                      color: str = "blue",
                      edgecolor: str = "black")
```

Create a distribution plot.

<a id="kma_pas.graphs.plot_frequency_polygon"></a>

#### plot\_frequency\_polygon

```python
def plot_frequency_polygon(ax: Axes,
                           labels: Sequence[Union[str, int]],
                           values: pd.Series | Sequence[Union[int, float]],
                           title: str = "",
                           xlabel: str = "",
                           ylabel: str = "",
                           color: str = "blue",
                           stem_color: str = "black",
                           marker: str = " ")
```

Create a frequency polygon.

