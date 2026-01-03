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
  * [seq](#kma_pas.utilities.seq)
  * [clt\_examp](#kma_pas.utilities.clt_examp)

<a id="kma_pas.utilities"></a>

# kma_pas.utilities

<a id="kma_pas.utilities.hist"></a>

#### kma_pas.utilities.hist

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

#### kma_pas.utilities.factor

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

    ```python
    # With labels (remapping)
    data = pd.Series([1, 2, 3, 1, 2])
    factor(data, labels=["low", "medium", "high"])
    # 0       low
    # 1    medium
    # 2      high
    # 3       low
    # 4    medium
    ```
  
    ```python
    # Without labels (use values as-is)
    data = pd.Series(['A', 'B', 'C', 'A'])
    factor(data, levels=['A', 'B', 'C', 'D'])  # D not in data but in levels
    # 0    A
    # 1    B
    # 2    C
    # 3    A
    # Categories: ['A', 'B', 'C', 'D']
    ```

<a id="kma_pas.utilities.sort"></a>

#### kma_pas.utilities.sort

```python
def sort(data: pd.Series, ascending: bool = True) -> pd.Series
```

Sort the Series.

<a id="kma_pas.utilities.poly_data"></a>

#### kma_pas.utilities.poly_data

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

#### kma_pas.utilities.density

```python
def density(
        data: pd.Series,
        bw: Union[str, float] = "nrd0",
        kernel: str = "gaussian",
        n: int = 512,
        scale: Union[int, float,
                     None] = None) -> Tuple[np.ndarray, np.ndarray]
```

Kernel Density Estimation (KDE) - mimics R's density() function.

Computes kernel density estimate for continuous data, providing a smooth
estimate of the probability density function.

**Arguments**:

- `data` _pd.Series_ - Input data series
- `bw` _str | float, optional_ - Bandwidth selection method or numeric value. Default: "nrd0"
  - "nrd0": Silverman's rule of thumb (default)
  - "nrd": Scott's rule
  - float: Manual bandwidth value
- `kernel` _str, optional_ - Kernel function to use. Default: "gaussian"
  - "gaussian": Gaussian (normal) kernel
  - "epanechnikov": Epanechnikov kernel
  - "uniform": Uniform (rectangular) kernel
- `n` _int, optional_ - Number of equally spaced points for density estimation. Default: 512
- `scale` _int | float | None, optional_ - Scaling factor for density values. Default: None
  - None: Returns actual probability density (use with density=True histograms)
  - numeric: Scales density by (n * scale) for overlay on frequency histograms
  

**Returns**:

  Tuple[np.ndarray, np.ndarray]: (x, y) coordinates where:
  - x: Array of points where density is estimated
  - y: Array of estimated density values
  

**Example**:

    ```python
    # For density histogram (plot_hist with density=True)
    data = pd.Series([1, 2, 2, 3, 3, 3, 4, 4, 5])
    x, y = density(data, bw=1)
    plot_hist(ax, data, density=True)
    plot_line(ax, y, x=x)
    ```
  
    ```python
    # For frequency histogram (old style, needs scaling)
    x, y = density(data, bw=1, scale=2)
    plot_hist(ax, data, density=False)
    plot_line(ax, y, x=x)
    ```
  

**Notes**:

  Changed in version: scale default changed from 2 to None for better
  compatibility with density histograms. Use scale=2 for frequency histograms.

<a id="kma_pas.utilities.nrow"></a>

#### kma_pas.utilities.nrow

```python
def nrow(data: pd.DataFrame) -> int
```

Get number of rows in a DataFrame - mimics R's nrow() function.

**Arguments**:

- `data` _pd.DataFrame_ - Input DataFrame
  

**Returns**:

- `int` - Number of rows in the DataFrame
  

**Example**:

    ```python
    df = pd.DataFrame({'a': [1, 2, 3], 'b': [4, 5, 6]})
    nrow(df)
    # 3
    ```
  
    ```python
    # R equivalent: nrow(diamonds)
    nrow(diamonds)
    # 53940
    ```

<a id="kma_pas.utilities.sample"></a>

#### kma_pas.utilities.sample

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

    ```python
    # Sample 500 rows from DataFrame (R: diamonds[sample(nrow(diamonds), 500), ])
    diam = sample(diamonds, 500)
    ```
  
    ```python
    # Sample with reproducible results
    sample(diamonds, 100, random_state=42)
    ```
  
    ```python
    # Sample WITH replacement (can get duplicates)
    sample(diamonds, 1000, replace=True)
    ```
  
    ```python
    # Sample integers from 1 to 10 (R: sample(10, 5))
    sample(10, 5)
    # 0    7
    # 1    3
    # 2    9
    # 3    1
    # 4    5
    ```
  

**Notes**:

  When sampling from DataFrame, returns a new DataFrame with original column structure
  but with index reset to 0, 1, 2, ...

<a id="kma_pas.utilities.ifelse"></a>

#### kma_pas.utilities.ifelse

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

    ```python
    x = pd.Series([1, 2, 3, 4, 5])
    ifelse(x > 3, 'high', 'low')
    # 0     low
    # 1     low
    # 2     low
    # 3    high
    # 4    high
    ```
  
    ```python
    # Nested ifelse for multiple conditions
    ifelse(x <= 2, 'low', ifelse(x <= 4, 'medium', 'high'))
    # 0       low
    # 1       low
    # 2    medium
    # 3    medium
    # 4      high
    ```
  
    ```python
    # With numeric returns
    ifelse(x > 3, x * 2, x)
    # 0    1
    # 1    2
    # 2    3
    # 3    8
    # 4   10
    ```
  

**Notes**:

  This mimics R's ifelse() function for vectorized conditionals.
  For DataFrame operations, consider using df.where() or np.where().

<a id="kma_pas.utilities.seq"></a>

#### kma_pas.utilities.seq

```python
def seq(start, stop, by=1, length_out=None)
```

Generate regular sequences (like R's seq()).

**Arguments**:

- `start` _float_ - Starting value of the sequence
- `stop` _float_ - End value of the sequence (inclusive)
- `by` _float, optional_ - Increment of the sequence. Default: 1
- `length_out` _int, optional_ - Desired length of sequence.
  If provided, 'by' is ignored. Default: None
  

**Returns**:

- `np.ndarray` - Regular sequence from start to stop
  

**Example**:

    ```python
    seq(1, 10)
    # array([ 1,  2,  3,  4,  5,  6,  7,  8,  9, 10])
    ```
  
    ```python
    seq(0, 1, by=0.1)
    # array([0. , 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1. ])
    ```
  
    ```python
    seq(1, 10, length_out=5)
    # array([ 1.  ,  3.25,  5.5 ,  7.75, 10.  ])
    ```
  
    ```python
    # R equivalent
    seq(4, 8, by=0.02)
    seq(1, 100, length.out=50)
    ```
  

**Notes**:

  Unlike Python's range(), the endpoint (stop) is included.
  This matches R's seq() behavior.

<a id="kma_pas.utilities.clt_examp"></a>

#### kma_pas.utilities.clt_examp

```python
def clt_examp(n: int = 1,
              reps: int = 10000,
              nclass: int = 16,
              norm_param: dict = None,
              gamma_param: dict = None,
              unif_param: dict = None,
              beta_param: dict = None) -> None
```

Demonstrate the Central Limit Theorem with 4 distributions.

Takes samples of size n from 4 different distributions and plots
histograms of the means along with a normal curve. Shows how the
distribution of sample means approaches normal as n increases.

**Arguments**:

- `n` _int_ - Size of individual samples (default: 1)
- `reps` _int_ - Number of samples to take from each distribution (default: 10000)
- `nclass` _int_ - Number of bars in the histograms (default: 16)
- `norm_param` _dict_ - Parameters for normal distribution
- `(default` - {"mean": 0, "sd": 1})
- `gamma_param` _dict_ - Parameters for gamma distribution
- `(default` - {"shape": 1, "rate": 1/3})
- `unif_param` _dict_ - Parameters for uniform distribution
- `(default` - {"min": 0, "max": 1})
- `beta_param` _dict_ - Parameters for beta distribution
- `(default` - {"shape1": 0.35, "shape2": 0.25})
  

**Example**:

    ```python
    clt_examp(1)   # Shows original distributions
    clt_examp(5)   # Sample size 5
    clt_examp(30)  # Sample size 30 - should look very normal
    ```
  
  Reference:
  R's TeachingDemos::clt.examp()
  https://rdrr.io/rforge/TeachingDemos/man/clt.examp.html

