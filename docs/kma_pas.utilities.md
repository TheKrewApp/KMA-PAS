# Table of Contents

* [kma\_pas.utilities](#kma_pas.utilities)
  * [hist](#kma_pas.utilities.hist)
  * [factor](#kma_pas.utilities.factor)
  * [sort](#kma_pas.utilities.sort)
  * [poly\_data](#kma_pas.utilities.poly_data)
  * [density](#kma_pas.utilities.density)
  * [nrow](#kma_pas.utilities.nrow)
  * [sample](#kma_pas.utilities.sample)
  * [ifelse](#kma_pas.utilities.ifelse)

<a id="kma_pas.utilities"></a>

# kma\_pas.utilities

<a id="kma_pas.utilities.hist"></a>

#### hist

```python
def hist(data: pd.Series,
         breaks: int | str = "Sturges",
         break_type: str = "pretty",
         dropna: bool = True,
         right: bool = True) -> pd.DataFrame
```

Generate histogram data - mimics R's hist() function.

**Arguments**:

- `data` - Input data series
- `breaks` - Number of bins or method name (default "Sturges" like R)
  - int: Fixed number of bins
  - "Sturges": Sturges' formula (default, like R)
  - "Scott": Scott's rule
  - "FD": Freedman-Diaconis rule
  - "Rice": Rice rule
  - "Sqrt": Square root rule
- `break_type` - Binning strategy:
  - "pretty": Nice round numbers (default, like R)
  - "uniform": Exact data range
- `dropna` - Whether to drop NA values (default True)
- `right` - If True, bins are right-closed (a, b] like R. If False, left-closed [a, b)
  

**Returns**:

  pd.DataFrame with columns:
  - breaks: All bin edges (length n+1, where n is number of bins)
  - counts: Frequencies per bin (length n, last value is NaN)
  - mids: Bin midpoints (length n, last value is NaN)
  - density: Density values per bin (length n, last value is NaN)
  

**Notes**:

  Due to "pretty" rounding, the actual number of bins may differ slightly
  from the requested/calculated number to maintain nice round bin edges.
  To match R exactly, you may need to specify the bin count manually.

<a id="kma_pas.utilities.factor"></a>

#### factor

```python
def factor(data: Union[pd.Series, list, np.ndarray],
           labels: Optional[List[str]] = None,
           levels: Optional[List[Union[int, float, str]]] = None,
           ordered: bool = False) -> pd.Series
```

Mimics R's factor() function - converts data to categorical.

**Arguments**:

- `data` _pd.Series | list | np.ndarray_ - The input data
- `labels` _List[str], optional_ - New human-readable labels.
  If None, uses the data values themselves as labels. Default: None
- `levels` _List, optional_ - Specific values/order for categories.
  If None, uses sorted unique values from data. Default: None
- `ordered` _bool, optional_ - Whether the categorical is ordinal. Default: False
  

**Returns**:

- `pd.Series` - A Series with 'category' dtype
  

**Example**:

  >>> # With labels (remapping)
  >>> data = pd.Series([1, 2, 3, 1, 2])
  >>> factor(data, labels=["low", "medium", "high"])
  0       low
  1    medium
  2      high
  3       low
  4    medium
  
  >>> # Without labels (use values as-is)
  >>> data = pd.Series(['A', 'B', 'C', 'A'])
  >>> factor(data, levels=['A', 'B', 'C', 'D'])  # D not in data but in levels
  0    A
  1    B
  2    C
  3    A
- `Categories` - ['A', 'B', 'C', 'D']

<a id="kma_pas.utilities.sort"></a>

#### sort

```python
def sort(data: pd.Series, ascending: bool = True) -> pd.Series
```

Sort the Series.

<a id="kma_pas.utilities.poly_data"></a>

#### poly\_data

```python
def poly_data(labels: pd.Series, values: pd.Series) -> pd.DataFrame
```

Generate frequency polygon data.

**Arguments**:

- `labels` - Series of x values (bin centers)
- `values` - Series of y values (frequencies)
  

**Returns**:

- `pd.DataFrame` - DataFrame with 'x' and 'y' columns for frequency polygon.

<a id="kma_pas.utilities.density"></a>

#### density

```python
def density(data: pd.Series,
            bw: Union[str, float] = "nrd0",
            kernel: str = "gaussian",
            n: int = 512,
            scale: int = 2) -> Tuple[np.ndarray, np.ndarray]
```

Kernel Density Estimation (KDE) - mimics R's density() function.

Computes kernel density estimate for continuous data, providing a smooth
estimate of the probability density function.

**Arguments**:

- `data` - Input data series
- `bw` - Bandwidth selection method or numeric value:
  - "nrd0": Default, Silverman's rule of thumb
  - "nrd": Scott's rule
  - float: Manual bandwidth value
- `kernel` - Kernel function to use:
  - "gaussian": Gaussian (normal) kernel (default)
  - "epanechnikov": Epanechnikov kernel
  - "uniform": Uniform (rectangular) kernel
- `n` - Number of equally spaced points for density estimation (default 512)
- `scale` - Scaling factor for density values (default 2).
  

**Returns**:

  Tuple[np.ndarray, np.ndarray]: (x, y) coordinates where:
  - x: Array of points where density is estimated
  - y: Array of estimated density values (scaled if scale parameter provided)
  

**Example**:

  >>> data = pd.Series([1, 2, 2, 3, 3, 3, 4, 4, 5])
  >>> x, y = density(data, bw="nrd0", kernel="gaussian")
  >>> # Use x, y to plot density curve

<a id="kma_pas.utilities.nrow"></a>

#### nrow

```python
def nrow(data: pd.DataFrame) -> int
```

Get number of rows in a DataFrame - mimics R's nrow() function.

**Arguments**:

- `data` _pd.DataFrame_ - Input DataFrame
  

**Returns**:

- `int` - Number of rows in the DataFrame
  

**Example**:

  >>> df = pd.DataFrame({'a': [1, 2, 3], 'b': [4, 5, 6]})
  >>> nrow(df)
  3
  
  >>> # R equivalent: nrow(diamonds)
  >>> nrow(diamonds)
  53940

<a id="kma_pas.utilities.sample"></a>

#### sample

```python
def sample(
        data: Union[pd.DataFrame, pd.Series, int],
        size: Optional[int] = None,
        replace: bool = False,
        random_state: Optional[int] = None) -> Union[pd.DataFrame, pd.Series]
```

Random sampling - mimics R's sample() function.

Samples random rows from a DataFrame/Series or random integers from a range.

**Arguments**:

  data (pd.DataFrame | pd.Series | int):
  - DataFrame or Series: Sample rows from this data
  - int: Sample integers from range 1 to n (inclusive)
- `size` _int, optional_ - Number of items to sample.
  If None, samples all rows (equivalent to shuffling). Default: None
- `replace` _bool, optional_ - Whether to sample with replacement. Default: False
  - False: Each row/value can only be sampled once
  - True: Same row/value can be sampled multiple times
- `random_state` _int, optional_ - Random seed for reproducibility.
  Use same value to get same results. Default: None
  

**Returns**:

  pd.DataFrame | pd.Series: Sampled data with reset index (0-indexed)
  

**Examples**:

  >>> # Sample 500 rows from DataFrame (R: diamonds[sample(nrow(diamonds), 500), ])
  >>> diam = sample(diamonds, 500)
  
  >>> # Sample with reproducible results
  >>> sample(diamonds, 100, random_state=42)
  
  >>> # Sample WITH replacement (can get duplicates)
  >>> sample(diamonds, 1000, replace=True)
  
  >>> # Sample integers from 1 to 10 (R: sample(10, 5))
  >>> sample(10, 5)
  0    7
  1    3
  2    9
  3    1
  4    5
  

**Notes**:

  When sampling from DataFrame, returns a new DataFrame with original column structure
  but with index reset to 0, 1, 2, ...

<a id="kma_pas.utilities.ifelse"></a>

#### ifelse

```python
def ifelse(condition, yes, no)
```

Conditional element selection (like R's ifelse()).

Vectorized conditional: returns 'yes' where condition is True, 'no' otherwise.

**Arguments**:

- `condition` _pd.Series | np.ndarray | list_ - Boolean condition(s)
- `yes` - Value(s) to return when condition is True
- `no` - Value(s) to return when condition is False
  

**Returns**:

  pd.Series | np.ndarray: Selected values based on condition
  

**Example**:

  >>> x = pd.Series([1, 2, 3, 4, 5])
  >>> ifelse(x > 3, 'high', 'low')
  0     low
  1     low
  2     low
  3    high
  4    high
  
  >>> # Nested ifelse for multiple conditions
  >>> ifelse(x <= 2, 'low', ifelse(x <= 4, 'medium', 'high'))
  0       low
  1       low
  2    medium
  3    medium
  4      high
  
  >>> # With numeric returns
  >>> ifelse(x > 3, x * 2, x)
  0    1
  1    2
  2    3
  3    8
  4   10
  

**Notes**:

  This mimics R's ifelse() function for vectorized conditionals.
  For DataFrame operations, consider using df.where() or np.where().

