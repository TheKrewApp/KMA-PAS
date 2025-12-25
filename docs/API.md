# Table of Contents

* [kma\_pas.io](#kma_pas.io)
  * [load\_rdata](#kma_pas.io.load_rdata)
  * [load\_json\_df](#kma_pas.io.load_json_df)
  * [load\_csv](#kma_pas.io.load_csv)
  * [save\_rdata](#kma_pas.io.save_rdata)
  * [save\_json](#kma_pas.io.save_json)
  * [save\_csv](#kma_pas.io.save_csv)
* [kma\_pas.frequency](#kma_pas.frequency)
  * [freq\_abs](#kma_pas.frequency.freq_abs)
  * [freq\_rel](#kma_pas.frequency.freq_rel)
  * [freq\_cum\_abs](#kma_pas.frequency.freq_cum_abs)
  * [freq\_cum\_rel](#kma_pas.frequency.freq_cum_rel)
* [kma\_pas.utilities](#kma_pas.utilities)
  * [min](#kma_pas.utilities.min)
  * [max](#kma_pas.utilities.max)
  * [hist](#kma_pas.utilities.hist)
  * [quantile](#kma_pas.utilities.quantile)
  * [median](#kma_pas.utilities.median)
  * [fivenum](#kma_pas.utilities.fivenum)
  * [mean](#kma_pas.utilities.mean)
  * [summary](#kma_pas.utilities.summary)
  * [var](#kma_pas.utilities.var)
  * [sd](#kma_pas.utilities.sd)
  * [IQR](#kma_pas.utilities.IQR)
  * [MAD](#kma_pas.utilities.MAD)
  * [coef\_var](#kma_pas.utilities.coef_var)
  * [scale](#kma_pas.utilities.scale)
  * [skew](#kma_pas.utilities.skew)
  * [kurt](#kma_pas.utilities.kurt)
  * [modus](#kma_pas.utilities.modus)
  * [factor](#kma_pas.utilities.factor)
* [kma\_pas.table](#kma_pas.table)
  * [unique](#kma_pas.table.unique)
  * [table](#kma_pas.table.table)
  * [prop\_table](#kma_pas.table.prop_table)
  * [cbind](#kma_pas.table.cbind)
  * [droplevels](#kma_pas.table.droplevels)
  * [crosstab](#kma_pas.table.crosstab)
  * [pivot](#kma_pas.table.pivot)
  * [tapply](#kma_pas.table.tapply)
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

<a id="kma_pas.io"></a>

# kma\_pas.io

<a id="kma_pas.io.load_rdata"></a>

#### load\_rdata

```python
def load_rdata(filepath: str) -> Dict[str, pd.DataFrame]
```

Loads RData and returns a dict of DataFrames.

<a id="kma_pas.io.load_json_df"></a>

#### load\_json\_df

```python
def load_json_df(filepath: str) -> pd.DataFrame
```

Loads JSON file into a DataFrame.

<a id="kma_pas.io.load_csv"></a>

#### load\_csv

```python
def load_csv(filepath: str) -> pd.DataFrame
```

Loads CSV file into a DataFrame.

<a id="kma_pas.io.save_rdata"></a>

#### save\_rdata

```python
def save_rdata(data: Dict[str, pd.DataFrame], filepath: str)
```

Saves dict of DataFrames to RData file.

<a id="kma_pas.io.save_json"></a>

#### save\_json

```python
def save_json(data: Any, filepath: str)
```

Saves dict to JSON, handling Numpy types automatically.

<a id="kma_pas.io.save_csv"></a>

#### save\_csv

```python
def save_csv(data: pd.DataFrame, filepath: str)
```

Saves DataFrame to CSV.

<a id="kma_pas.frequency"></a>

# kma\_pas.frequency

<a id="kma_pas.frequency.freq_abs"></a>

#### freq\_abs

```python
def freq_abs(data: pd.Series, dropna: bool = False) -> pd.Series
```

Calculate absolute frequency of elements in the list.

<a id="kma_pas.frequency.freq_rel"></a>

#### freq\_rel

```python
def freq_rel(data: pd.Series,
             round: int = 2,
             percentile: bool = True,
             dropna: bool = False) -> pd.Series
```

Calculate relative frequency of elements in the list.

<a id="kma_pas.frequency.freq_cum_abs"></a>

#### freq\_cum\_abs

```python
def freq_cum_abs(data: pd.Series, dropna: bool = False) -> pd.Series
```

Calculate cumulative absolute frequency of elements in the list.

<a id="kma_pas.frequency.freq_cum_rel"></a>

#### freq\_cum\_rel

```python
def freq_cum_rel(data: pd.Series,
                 round: int = 2,
                 percentile: bool = True,
                 dropna: bool = False) -> pd.Series
```

Calculate cumulative relative frequency of elements in the list.

<a id="kma_pas.utilities"></a>

# kma\_pas.utilities

<a id="kma_pas.utilities.min"></a>

#### min

```python
def min(data: pd.Series) -> float
```

Return the minimum value from the Series.

<a id="kma_pas.utilities.max"></a>

#### max

```python
def max(data: pd.Series) -> float
```

Return the maximum value from the Series.

<a id="kma_pas.utilities.hist"></a>

#### hist

```python
def hist(data: pd.Series,
         breaks: int = 6,
         break_type: str = "pretty",
         dropna: bool = True,
         right: bool = True) -> Tuple[np.ndarray, np.ndarray]
```

Generate histogram data.

**Arguments**:

- `data` - Input data series
- `breaks` - Number of bins/subsections (default 6)
- `break_type` - Binning method - "auto", "sturges", "fd", "doane", "scott", "rice", "sqrt", "uniform", "pretty" (default "pretty")
- `dropna` - Whether to drop NA values
- `right` - If True, bins are right-closed (a, b] like R. If False, left-closed [a, b)

<a id="kma_pas.utilities.quantile"></a>

#### quantile

```python
def quantile(
    data: pd.Series,
    prob: float | list[float],
    interpolation: Literal["linear", "lower", "higher", "midpoint",
                           "nearest"] = "linear"
) -> float | pd.Series
```

Calculate quantiles of the Series.

<a id="kma_pas.utilities.median"></a>

#### median

```python
def median(data: pd.Series) -> float
```

Return the median value from the Series.

<a id="kma_pas.utilities.fivenum"></a>

#### fivenum

```python
def fivenum(data: pd.Series) -> pd.Series
```

Return Tukey's five-number summary: min, Q1, median, Q3, max.

<a id="kma_pas.utilities.mean"></a>

#### mean

```python
def mean(data: pd.Series) -> float
```

Return the mean value from the Series.

<a id="kma_pas.utilities.summary"></a>

#### summary

```python
def summary(data: pd.Series) -> pd.Series
```

Return a summary of statistics for the Series.

<a id="kma_pas.utilities.var"></a>

#### var

```python
def var(data: pd.Series) -> float
```

Return the variance of the Series.

<a id="kma_pas.utilities.sd"></a>

#### sd

```python
def sd(data: pd.Series) -> float
```

Return the standard deviation of the Series.

<a id="kma_pas.utilities.IQR"></a>

#### IQR

```python
def IQR(data: pd.Series) -> float
```

Return the interquartile range (IQR) of the Series.

<a id="kma_pas.utilities.MAD"></a>

#### MAD

```python
def MAD(data: pd.Series, constant: float = 1.4826) -> float
```

Return the median absolute deviation (MAD) of the Series.

**Arguments**:

- `data` - Input data series
- `constant` - Scaling constant (default 1.4826 matches R's mad() for normal distribution)
  

**Notes**:

  R uses constant=1.4826 by default to make MAD consistent with standard deviation
  for normally distributed data. Set constant=1 for raw MAD without scaling.

<a id="kma_pas.utilities.coef_var"></a>

#### coef\_var

```python
def coef_var(data: pd.Series) -> float
```

Return the coefficient of variation (CV) of the Series.

<a id="kma_pas.utilities.scale"></a>

#### scale

```python
def scale(data: pd.Series) -> Tuple[pd.Series, float, float]
```

Return a standardized Series (z-scores).

<a id="kma_pas.utilities.skew"></a>

#### skew

```python
def skew(data: pd.Series, method: int = 3) -> float
```

Return the skewness of the Series (DescTools::Skew formula).

**Arguments**:

- `data` - Input data series
- `method` - Calculation method (default 3, matches DescTools default)
- `1` - g_1 = m_3 / m_2^(3/2) (Stata, textbooks)
- `2` - G_1 = g_1 * sqrt(n(n-1)) / (n-2) (SAS, SPSS)
- `3` - b_1 = g_1 * ((n-1)/n)^(3/2) (MINITAB, BMDP, DescTools default)

<a id="kma_pas.utilities.kurt"></a>

#### kurt

```python
def kurt(data: pd.Series, method: int = 3) -> float
```

Return the excess kurtosis of the Series (DescTools::Kurt formula).

**Arguments**:

- `data` - Input data series
- `method` - Calculation method (default 3, matches DescTools default)
- `1` - g_2 = m_4 / m_2^2 - 3 (Stata, textbooks)
- `2` - G_2 = ((n+1) g_2 + 6) * (n-1) / ((n-2)(n-3)) (SAS, SPSS)
- `3` - b_2 = (g_2 + 3) * (1 - 1/n)^2 - 3 (MINITAB, BMDP, DescTools default)

<a id="kma_pas.utilities.modus"></a>

#### modus

```python
def modus(data: pd.Series) -> pd.Series
```

Return the mode(s) of the Series.

<a id="kma_pas.utilities.factor"></a>

#### factor

```python
def factor(data: Union[pd.Series, list, np.ndarray],
           labels: List[str],
           levels: Optional[List[Union[int, float, str]]] = None,
           ordered: bool = False) -> pd.Series
```

Mimics R's factor() function.

**Arguments**:

- `data` - The input data (Pandas Series, list, or array).
- `labels` - The new human-readable labels.
- `levels` - (Optional) The specific values in 'data' to map.
  If None, unique values in 'data' are sorted and used.
- `ordered` - (Optional) Whether the categorical data is ordinal.
  

**Returns**:

- `pd.Series` - A Series with 'category' dtype.

<a id="kma_pas.table"></a>

# kma\_pas.table

<a id="kma_pas.table.unique"></a>

#### unique

```python
def unique(data: pd.Series, dropna: bool = True) -> pd.Series
```

Return unique elements from the Series.

<a id="kma_pas.table.table"></a>

#### table

```python
def table(data: pd.Series) -> pd.Series
```

Create a frequency table (like R's table()).

<a id="kma_pas.table.prop_table"></a>

#### prop\_table

```python
def prop_table(data: pd.Series,
               percentile: bool = True,
               decimal: Optional[int] = None) -> pd.Series
```

Create a proportion table (like R's prop.table()).

<a id="kma_pas.table.cbind"></a>

#### cbind

```python
def cbind(data: List[Tuple[str, pd.Series]]) -> pd.DataFrame
```

Combine Series as columns (like R's cbind()).

<a id="kma_pas.table.droplevels"></a>

#### droplevels

```python
def droplevels(data: pd.Series, categories: List[str]) -> pd.Series
```

Drop selected levels from a categorical Series. If not selected drop unused levels from all.

<a id="kma_pas.table.crosstab"></a>

#### crosstab

```python
def crosstab(index: Union[pd.Series, list, np.ndarray],
             columns: Optional[Union[pd.Series, list, np.ndarray]] = None,
             margins: bool = False,
             margins_name: str = "All",
             normalize: Union[bool, Literal[0, 1, "all", "index",
                                            "columns"]] = False,
             **kwargs: Any) -> pd.DataFrame
```

Compute a frequency or contingency table (mimics R's table()).

Usage:
crosstab(x)       -> Frequency counts of x
crosstab(x, y)    -> Contingency table (Rows=x, Cols=y)

**Arguments**:

- `index` - Data for rows (equivalent to table(row, ...)).
- `columns` - Data for columns (equivalent to table(..., col)).
  If None, computes a simple frequency count of 'index'.
- `margins` - Add row/column subtotals (Default: False).
- `margins_name` - Name of the row/column that will contain the totals.
- `normalize` - Divide by sum to get proportions.
- `Values` - True (all), 'index' (row), 'columns' (col).
- `**kwargs` - Additional arguments passed to pd.crosstab.
  

**Returns**:

- `pd.DataFrame` - The resulting table.

<a id="kma_pas.table.pivot"></a>

#### pivot

```python
def pivot(data: pd.Series,
          groups: pd.Series,
          dropna: bool = True) -> pd.DataFrame
```

Pivot continuous data by categorical groups (for plotting).

This creates a wide-format DataFrame where each column represents
a group, useful for creating grouped/overlapping plots.

Usage:
# Create overlapping histograms by gender
df = pivot(heights, gender)
plot_histogram(ax, df)

# Create grouped bar chart by category
df = pivot(sales, region)
plot_bar(ax, df.columns, df)

**Arguments**:

- `data` - Continuous data values (e.g., heights, salaries, scores)
- `groups` - Categorical grouping variable (e.g., gender, region)
- `dropna` - Drop NA values before pivoting (Default: True)
  

**Returns**:

- `pd.DataFrame` - Wide-format DataFrame with groups as columns
  

**Notes**:

  Groups may have different lengths - shorter groups are padded with NaN.
  

**Examples**:

  >>> heights = pd.Series([170, 165, 180, 175, 168, 172])
  >>> gender = pd.Series(['M', 'F', 'M', 'M', 'F', 'F'])
  >>> pivot(heights, gender)
  F      M
  0   165  170.0
  1   168  180.0
  2   172  175.0

<a id="kma_pas.table.tapply"></a>

#### tapply

```python
def tapply(data: pd.Series, index: pd.Series, func: Union[Callable, str],
           **kwargs: Any) -> pd.Series
```

Apply a function to data grouped by an index (like R's tapply()).

Usage:
tapply(cena, puvod, summary)      -> Summary statistics by puvod
tapply(values, groups, np.mean)   -> Mean values by groups
tapply(values, groups, 'sum')     -> Sum values by groups

**Arguments**:

- `data` - The data to apply the function to (numeric values)
- `index` - Grouping variable (categorical/factor)
- `func` - Function to apply to each group. Can be:
  - Callable (e.g., np.mean, summary, custom function)
  - String name of pandas aggregation (e.g., 'mean', 'sum', 'count')
- `**kwargs` - Additional arguments passed to the function
  

**Returns**:

  pd.Series or pd.DataFrame: Results indexed by unique values of index
  

**Examples**:

  >>> prices = pd.Series([100, 150, 120, 200, 180, 90])
  >>> origin = pd.Series(['US', 'EU', 'US', 'EU', 'EU', 'US'])
  >>> tapply(prices, origin, np.mean)
  origin
  EU     176.666667
  US     103.333333
- `dtype` - float64
  
  >>> from kma_pas.utilities import summary
  >>> tapply(prices, origin, summary)
  # Returns summary statistics for each group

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

