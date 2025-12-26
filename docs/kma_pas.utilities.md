# Table of Contents

* [kma\_pas.utilities](#kma_pas.utilities)
  * [hist](#kma_pas.utilities.hist)
  * [factor](#kma_pas.utilities.factor)
  * [sort](#kma_pas.utilities.sort)
  * [poly\_data](#kma_pas.utilities.poly_data)
  * [density](#kma_pas.utilities.density)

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

