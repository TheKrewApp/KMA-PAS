# Table of Contents

* [kma\_pas.utilities](#kma_pas.utilities)
  * [min](#kma_pas.utilities.min)
  * [max](#kma_pas.utilities.max)
  * [hist](#kma_pas.utilities.hist)
  * [quantile](#kma_pas.utilities.quantile)
  * [median](#kma_pas.utilities.median)
  * [fivenum](#kma_pas.utilities.fivenum)
  * [mean](#kma_pas.utilities.mean)
  * [var](#kma_pas.utilities.var)
  * [sd](#kma_pas.utilities.sd)
  * [IQR](#kma_pas.utilities.IQR)
  * [MAD](#kma_pas.utilities.MAD)
  * [coef\_var](#kma_pas.utilities.coef_var)
  * [summary](#kma_pas.utilities.summary)
  * [scale](#kma_pas.utilities.scale)
  * [skew](#kma_pas.utilities.skew)
  * [kurt](#kma_pas.utilities.kurt)
  * [modus](#kma_pas.utilities.modus)
  * [factor](#kma_pas.utilities.factor)
  * [sort](#kma_pas.utilities.sort)
  * [poly\_data](#kma_pas.utilities.poly_data)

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

<a id="kma_pas.utilities.summary"></a>

#### summary

```python
def summary(data: pd.Series) -> pd.Series
```

Return a summary of statistics for the Series.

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

