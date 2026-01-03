# Table of Contents

* [kma\_pas.table](#kma_pas.table)
  * [unique](#kma_pas.table.unique)
  * [table](#kma_pas.table.table)
  * [prop\_table](#kma_pas.table.prop_table)
  * [addmargins](#kma_pas.table.addmargins)
  * [cbind](#kma_pas.table.cbind)
  * [droplevels](#kma_pas.table.droplevels)
  * [crosstab](#kma_pas.table.crosstab)
  * [pivot](#kma_pas.table.pivot)
  * [tapply](#kma_pas.table.tapply)

<a id="kma_pas.table"></a>

# kma_pas.table

<a id="kma_pas.table.unique"></a>

#### kma_pas.table.unique

```python
def unique(data: pd.Series, dropna: bool = True) -> pd.Series
```

Return unique elements from the Series.

<a id="kma_pas.table.table"></a>

#### kma_pas.table.table

```python
def table(data: pd.Series, *additional:
          pd.Series) -> Union[pd.Series, pd.DataFrame]
```

Create a frequency table (like R's table()).

**Arguments**:

- `data` _pd.Series_ - First variable for the table
- `*additional` _pd.Series_ - Additional variables for contingency tables
  

**Returns**:

- `pd.Series` - If only one variable provided (frequency table)
- `pd.DataFrame` - If multiple variables provided (contingency table)
  

**Example**:

    ```python
    # Single variable frequency table
    table(diam['cut'])
    # cut
    # Fair         1610
    # Good         4906
    # Ideal       21551
    # Premium     13791
    # Very Good   12082
    ```
  
    ```python
    # Two-way contingency table (like R)
    table(diam['cut'], diam['color'])
    # color       D     E     F     G     H     I     J
    # cut
    # Fair       163   224   312   314   303   175   119
    # Good       662   933   909   871   702   522   307
    # Ideal     2834  3903  3826  4884  3115  2093   896
    ```

<a id="kma_pas.table.prop_table"></a>

#### kma_pas.table.prop_table

```python
def prop_table(
        data: Union[pd.Series, pd.DataFrame],
        margin: Optional[Union[int, Literal[0, 1]]] = None,
        percentile: bool = False,
        decimal: Optional[int] = None) -> Union[pd.Series, pd.DataFrame]
```

Create a proportion table (like R's prop.table()).

**Arguments**:

- `data` _pd.Series | pd.DataFrame_ - Input data or contingency table
  - Series: Frequency counts for single variable
  - DataFrame: Contingency table from table() or crosstab()
- `margin` _int | None, optional_ - Which margin to compute proportions over. Default: None
  - None: Proportions of total (all cells sum to 1)
  - 0 or 1: Row proportions (each row sums to 1)
  - 1 or 2: Column proportions (each column sums to 1)
- `percentile` _bool, optional_ - If True, multiply by 100 for percentages. Default: False
- `decimal` _int, optional_ - Round to n decimal places. Default: None
  

**Returns**:

  pd.Series | pd.DataFrame: Proportion table matching input type
  

**Example**:

    ```python
    # Single variable
    data = pd.Series(['A', 'A', 'B', 'B', 'B'])
    prop_table(data)  # Proportions
    # A    0.4
    # B    0.6
    ```
  
    ```python
    # Contingency table - all proportions
    tab = table(cut, color)
    prop_table(tab)  # Each cell / grand total
    ```
  
    ```python
    # Row proportions (R: prop.table(tab, 1))
    prop_table(tab, margin=1)  # Each row sums to 1.0
    ```
  
    ```python
    # Column proportions (R: prop.table(tab, 2))
    prop_table(tab, margin=2)  # Each column sums to 1.0
    ```
  

**Notes**:

  In R: prop.table(tab, 1) = row proportions, prop.table(tab, 2) = col proportions
  In Python: margin=1 = rows, margin=2 = columns (same as R!)

<a id="kma_pas.table.addmargins"></a>

#### kma_pas.table.addmargins

```python
def addmargins(data: pd.DataFrame, margins_name: str = "Sum") -> pd.DataFrame
```

Add row and column totals to a table (like R's addmargins()).

**Arguments**:

- `data` _pd.DataFrame_ - Input table (frequencies or proportions)
- `margins_name` _str, optional_ - Name for the margin row/column. Default: "Sum"
  

**Returns**:

- `pd.DataFrame` - Table with row and column totals added
  

**Example**:

    ```python
    tab = table(cut, color)
    addmargins(tab)
    # color      D    E    F    G    H    I    J  Sum
    # cut
    # Fair      10   20   15   18   22   25   12  122
    # Good      30   40   35   38   42   45   32  262
    # Sum      100  150  120  140  160  180  110  960
    ```
  
    ```python
    # With proportions
    prop_tab = prop_table(tab)
    addmargins(prop_tab)  # Margins will sum to 1.0
    ```

<a id="kma_pas.table.cbind"></a>

#### kma_pas.table.cbind

```python
def cbind(data: List[Tuple[str, pd.Series]]) -> pd.DataFrame
```

Combine Series as columns (like R's cbind()).

<a id="kma_pas.table.droplevels"></a>

#### kma_pas.table.droplevels

```python
def droplevels(data: pd.Series, categories: List[str]) -> pd.Series
```

Drop selected levels from a categorical Series. If not selected drop unused levels from all.

<a id="kma_pas.table.crosstab"></a>

#### kma_pas.table.crosstab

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

#### kma_pas.table.pivot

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

    ```python
    heights = pd.Series([170, 165, 180, 175, 168, 172])
    gender = pd.Series(['M', 'F', 'M', 'M', 'F', 'F'])
    pivot(heights, gender)
    # F      M
    # 0   165  170.0
    # 1   168  180.0
    # 2   172  175.0
    ```

<a id="kma_pas.table.tapply"></a>

#### kma_pas.table.tapply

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

    ```python
    prices = pd.Series([100, 150, 120, 200, 180, 90])
    origin = pd.Series(['US', 'EU', 'US', 'EU', 'EU', 'US'])
    tapply(prices, origin, np.mean)
    # origin
    # EU     176.666667
    # US     103.333333
    # dtype: float64
    ```
  
    ```python
    from kma_pas.utilities import summary
    tapply(prices, origin, summary)
    # # Returns summary statistics for each group
    ```

