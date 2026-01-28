# Table of Contents

* [kma\_pas.utilities](#utilities)
  * [hist](#hist)
  * [factor](#factor)
  * [sort](#sort)
  * [poly\_data](#poly_data)
  * [density](#density)
  * [nrow](#nrow)
  * [sample](#sample)
  * [ifelse](#ifelse)
  * [seq](#seq)
  * [clt\_examp](#clt_examp)


---
### kma_pas.utilities


---
### hist

```python
def hist(data: pd.Series,
         breaks: int | str = "Sturges",
         break_type: str = "pretty",
         dropna: bool = True,
         right: bool = True) -> pd.DataFrame
```

Generate histogram data - mimics R's hist() function.

<h4>Arguments:</h4>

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
  

<h4>Returns:</h4>

  pd.DataFrame with columns:
  - breaks: All bin edges (length n+1, where n is number of bins)
  - counts: Frequencies per bin (length n, last value is NaN)
  - mids: Bin midpoints (length n, last value is NaN)
  - density: Density values per bin (length n, last value is NaN)
  

<h4>Notes:</h4>

  Due to "pretty" rounding, the actual number of bins may differ slightly
  from the requested/calculated number to maintain nice round bin edges.
  To match R exactly, you may need to specify the bin count manually.


---
### factor

```python
def factor(data: Union[pd.Series, list, np.ndarray],
           labels: Optional[List[str]] = None,
           levels: Optional[List[Union[int, float, str]]] = None,
           ordered: bool = False) -> pd.Series
```

Mimics R's factor() function - converts data to categorical.

<h4>Arguments:</h4>

- `data` _pd.Series | list | np.ndarray_ - The input data
- `labels` _List[str], optional_ - New human-readable labels.
  If None, uses the data values themselves as labels. Default: None
- `levels` _List, optional_ - Specific values/order for categories.
  If None, uses sorted unique values from data. Default: None
- `ordered` _bool, optional_ - Whether the categorical is ordinal. Default: False
  

<h4>Returns:</h4>

- `pd.Series` - A Series with 'category' dtype
  

<h4>Example:</h4>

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


---
### sort

```python
def sort(data: pd.Series, ascending: bool = True) -> pd.Series
```

Sort a Series in ascending or descending order (like R's sort()).

<h4>Arguments:</h4>

- `data` _pd.Series_ - Input data series
- `ascending` _bool, optional_ - Sort order. Default: True
  - True: Sort from smallest to largest
  - False: Sort from largest to smallest
  

<h4>Returns:</h4>

- `pd.Series` - Sorted series with reset index (0-indexed)
  

<h4>Example:</h4>

```python
data = pd.Series([5, 2, 8, 1, 9])
sort(data)
# 0    1
# 1    2
# 2    5
# 3    8
# 4    9
```
  
```python
sort(data, ascending=False)
# 0    9
# 1    8
# 2    5
# 3    2
# 4    1
```
  

<h4>Notes:</h4>

  - NA/NaN values are removed before sorting
  - Index is reset to 0, 1, 2, ...


---
### poly_data

```python
def poly_data(labels: pd.Series, values: pd.Series) -> pd.DataFrame
```

Generate frequency polygon data for plotting.

Creates a DataFrame suitable for plotting frequency polygons by filling
in missing integer bins with None values.

<h4>Arguments:</h4>

- `labels` _pd.Series_ - Series of x values (bin centers or labels)
- `values` _pd.Series_ - Series of y values (frequencies)
  

<h4>Returns:</h4>

- `pd.DataFrame` - DataFrame with 'labels' and 'values' columns,
  including all integer bins between min and max
  

<h4>Example:</h4>

```python
labels = pd.Series([1, 3, 5])
values = pd.Series([10, 20, 15])
poly_data(labels, values)
#    labels  values
# 0       1    10.0
# 1       2     NaN
# 2       3    20.0
# 3       4     NaN
# 4       5    15.0
```
  

<h4>Notes:</h4>

  Useful for creating continuous frequency polygon lines that
  properly show gaps in the data.


---
### density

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

<h4>Arguments:</h4>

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
  

<h4>Returns:</h4>

  Tuple[np.ndarray, np.ndarray]: (x, y) coordinates where:
  - x: Array of points where density is estimated
  - y: Array of estimated density values
  

<h4>Example:</h4>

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
  

<h4>Notes:</h4>

  Changed in version: scale default changed from 2 to None for better
  compatibility with density histograms. Use scale=2 for frequency histograms.


---
### nrow

```python
def nrow(data: pd.DataFrame) -> int
```

Get number of rows in a DataFrame - mimics R's nrow() function.

<h4>Arguments:</h4>

- `data` _pd.DataFrame_ - Input DataFrame
  

<h4>Returns:</h4>

- `int` - Number of rows in the DataFrame
  

<h4>Example:</h4>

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


---
### sample

```python
def sample(
        data: Union[pd.DataFrame, pd.Series, int],
        size: Optional[int] = None,
        replace: bool = False,
        random_state: Optional[int] = None) -> Union[pd.DataFrame, pd.Series]
```

Random sampling - mimics R's sample() function.

Samples random rows from a DataFrame/Series or random integers from a range.

<h4>Arguments:</h4>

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
  

<h4>Returns:</h4>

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
  

<h4>Notes:</h4>

  When sampling from DataFrame, returns a new DataFrame with original column structure
  but with index reset to 0, 1, 2, ...


---
### ifelse

```python
def ifelse(condition, yes, no)
```

Conditional element selection (like R's ifelse()).

Vectorized conditional: returns 'yes' where condition is True, 'no' otherwise.

<h4>Arguments:</h4>

- `condition` _pd.Series | np.ndarray | list_ - Boolean condition(s)
- `yes` - Value(s) to return when condition is True
- `no` - Value(s) to return when condition is False
  

<h4>Returns:</h4>

  pd.Series | np.ndarray: Selected values based on condition
  

<h4>Example:</h4>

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
  

<h4>Notes:</h4>

  This mimics R's ifelse() function for vectorized conditionals.
  For DataFrame operations, consider using df.where() or np.where().


---
### seq

```python
def seq(start, stop, by=1, length_out=None)
```

Generate regular sequences (like R's seq()).

<h4>Arguments:</h4>

- `start` _float_ - Starting value of the sequence
- `stop` _float_ - End value of the sequence (inclusive)
- `by` _float, optional_ - Increment of the sequence. Default: 1
- `length_out` _int, optional_ - Desired length of sequence.
  If provided, 'by' is ignored. Default: None
  

<h4>Returns:</h4>

- `np.ndarray` - Regular sequence from start to stop
  

<h4>Example:</h4>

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
  

<h4>Notes:</h4>

  Unlike Python's range(), the endpoint (stop) is included.
  This matches R's seq() behavior.


---
### clt_examp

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

<h4>Arguments:</h4>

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
  

<h4>Example:</h4>

```python
clt_examp(1)   # Shows original distributions
clt_examp(5)   # Sample size 5
clt_examp(30)  # Sample size 30 - should look very normal
```
  
  Reference:
  R's TeachingDemos::clt.examp()
  https://rdrr.io/rforge/TeachingDemos/man/clt.examp.html

