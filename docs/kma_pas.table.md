# Table of Contents

* [kma\_pas.table](#table)
  * [unique](#unique)
  * [table](#table)
  * [prop\_table](#prop_table)
  * [addmargins](#addmargins)
  * [cbind](#cbind)
  * [droplevels](#droplevels)
  * [crosstab](#crosstab)
  * [pivot](#pivot)
  * [tapply](#tapply)


---
### kma_pas.table


---
### unique

```python
def unique(data: pd.Series, dropna: bool = True) -> pd.Series
```

Return unique elements from a Series (like R's unique()).

<h4>Arguments:</h4>

- `data` _pd.Series_ - Input data series
- `dropna` _bool, optional_ - If True, remove NA/NaN values. Default: True
  

<h4>Returns:</h4>

- `pd.Series` - Series containing only unique values with reset index
  

<h4>Example:</h4>

```python
data = pd.Series(['A', 'B', 'A', 'C', 'B', 'A', None])
unique(data)
# 0    A
# 1    B
# 2    C
```
  
```python
unique(data, dropna=False)
# 0    A
# 1    B
# 2    C
# 3    None
```


---
### table

```python
def table(data: pd.Series, *additional:
          pd.Series) -> Union[pd.Series, pd.DataFrame]
```

Create a frequency table (like R's table()).

<h4>Arguments:</h4>

- `data` _pd.Series_ - First variable for the table
- `*additional` _pd.Series_ - Additional variables for contingency tables
  

<h4>Returns:</h4>

- `pd.Series` - If only one variable provided (frequency table)
- `pd.DataFrame` - If multiple variables provided (contingency table)
  

<h4>Example:</h4>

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


---
### prop_table

```python
def prop_table(
        data: Union[pd.Series, pd.DataFrame],
        margin: Optional[Union[int, Literal[0, 1]]] = None,
        percentile: bool = False,
        decimal: Optional[int] = None) -> Union[pd.Series, pd.DataFrame]
```

Create a proportion table (like R's prop.table()).

<h4>Arguments:</h4>

- `data` _pd.Series | pd.DataFrame_ - Input data or contingency table
  - Series: Frequency counts for single variable
  - DataFrame: Contingency table from table() or crosstab()
- `margin` _int | None, optional_ - Which margin to compute proportions over. Default: None
  - None: Proportions of total (all cells sum to 1)
  - 0 or 1: Row proportions (each row sums to 1)
  - 1 or 2: Column proportions (each column sums to 1)
- `percentile` _bool, optional_ - If True, multiply by 100 for percentages. Default: False
- `decimal` _int, optional_ - Round to n decimal places. Default: None
  

<h4>Returns:</h4>

  pd.Series | pd.DataFrame: Proportion table matching input type
  

<h4>Example:</h4>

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
  

<h4>Notes:</h4>

  In R: prop.table(tab, 1) = row proportions, prop.table(tab, 2) = col proportions
  In Python: margin=1 = rows, margin=2 = columns (same as R!)


---
### addmargins

```python
def addmargins(data: pd.DataFrame, margins_name: str = "Sum") -> pd.DataFrame
```

Add row and column totals to a table (like R's addmargins()).

<h4>Arguments:</h4>

- `data` _pd.DataFrame_ - Input table (frequencies or proportions)
- `margins_name` _str, optional_ - Name for the margin row/column. Default: "Sum"
  

<h4>Returns:</h4>

- `pd.DataFrame` - Table with row and column totals added
  

<h4>Example:</h4>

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


---
### cbind

```python
def cbind(data: List[Tuple[str, pd.Series]]) -> pd.DataFrame
```

Combine Series as columns into a DataFrame (like R's cbind()).

<h4>Arguments:</h4>

- `data` _List[Tuple[str, pd.Series]]_ - List of (column_name, Series) tuples
  

<h4>Returns:</h4>

- `pd.DataFrame` - DataFrame with Series combined as columns
  

<h4>Example:</h4>

```python
col1 = pd.Series([1, 2, 3], name='a')
col2 = pd.Series([4, 5, 6], name='b')
cbind([('x', col1), ('y', col2)])
#    x  y
# 0  1  4
# 1  2  5
# 2  3  6
```
  

<h4>Notes:</h4>

  This mimics R's cbind() function for column-binding.
  Series lengths must be compatible.


---
### droplevels

```python
def droplevels(data: pd.Series, categories: List[str] = []) -> pd.Series
```

Drop unused or specified levels from a categorical Series (like R's droplevels()).

<h4>Arguments:</h4>

- `data` _pd.Series_ - Input categorical series
- `categories` _List[str], optional_ - Specific categories to remove.
  If empty list (default), removes all unused categories. Default: []
  

<h4>Returns:</h4>

- `pd.Series` - Categorical series with specified levels removed
  

<h4>Example:</h4>

```python
# Create categorical with unused levels
data = pd.Categorical(['A', 'B', 'A'], categories=['A', 'B', 'C', 'D'])
data = pd.Series(data)

# Drop all unused levels
droplevels(data)
# Categories: ['A', 'B']  (C and D removed)
```
  
```python
# Drop specific levels
droplevels(data, categories=['C'])
# Categories: ['A', 'B', 'D']  (only C removed)
```
  

<h4>Notes:</h4>

  If data is not categorical, it will be converted to categorical first.


---
### crosstab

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

<h4>Arguments:</h4>

- `index` - Data for rows (equivalent to table(row, ...)).
- `columns` - Data for columns (equivalent to table(..., col)).
  If None, computes a simple frequency count of 'index'.
- `margins` - Add row/column subtotals (Default: False).
- `margins_name` - Name of the row/column that will contain the totals.
- `normalize` - Divide by sum to get proportions.
- `Values` - True (all), 'index' (row), 'columns' (col).
- `**kwargs` - Additional arguments passed to pd.crosstab.
  

<h4>Returns:</h4>

- `pd.DataFrame` - The resulting table.


---
### pivot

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

<h4>Arguments:</h4>

- `data` - Continuous data values (e.g., heights, salaries, scores)
- `groups` - Categorical grouping variable (e.g., gender, region)
- `dropna` - Drop NA values before pivoting (Default: True)
  

<h4>Returns:</h4>

- `pd.DataFrame` - Wide-format DataFrame with groups as columns
  

<h4>Notes:</h4>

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


---
### tapply

```python
def tapply(data: pd.Series, index: pd.Series, func: Union[Callable, str],
           **kwargs: Any) -> pd.Series
```

Apply a function to data grouped by an index (like R's tapply()).

Usage:
tapply(cena, puvod, summary)      -> Summary statistics by puvod
tapply(values, groups, np.mean)   -> Mean values by groups
tapply(values, groups, 'sum')     -> Sum values by groups

<h4>Arguments:</h4>

- `data` - The data to apply the function to (numeric values)
- `index` - Grouping variable (categorical/factor)
- `func` - Function to apply to each group. Can be:
  - Callable (e.g., np.mean, summary, custom function)
  - String name of pandas aggregation (e.g., 'mean', 'sum', 'count')
- `**kwargs` - Additional arguments passed to the function
  

<h4>Returns:</h4>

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

