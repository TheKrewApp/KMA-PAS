# Table of Contents

* [kma\_pas.table](#kma_pas.table)
  * [unique](#kma_pas.table.unique)
  * [table](#kma_pas.table.table)
  * [prop\_table](#kma_pas.table.prop_table)
  * [cbind](#kma_pas.table.cbind)
  * [droplevels](#kma_pas.table.droplevels)
  * [crosstab](#kma_pas.table.crosstab)
  * [pivot](#kma_pas.table.pivot)
  * [tapply](#kma_pas.table.tapply)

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

