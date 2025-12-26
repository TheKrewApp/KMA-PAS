# Table of Contents

* [kma\_pas.descriptive](#kma_pas.descriptive)
  * [min](#kma_pas.descriptive.min)
  * [max](#kma_pas.descriptive.max)
  * [quantile](#kma_pas.descriptive.quantile)
  * [median](#kma_pas.descriptive.median)
  * [fivenum](#kma_pas.descriptive.fivenum)
  * [mean](#kma_pas.descriptive.mean)
  * [var](#kma_pas.descriptive.var)
  * [sd](#kma_pas.descriptive.sd)
  * [IQR](#kma_pas.descriptive.IQR)
  * [MAD](#kma_pas.descriptive.MAD)
  * [coef\_var](#kma_pas.descriptive.coef_var)
  * [summary](#kma_pas.descriptive.summary)
  * [scale](#kma_pas.descriptive.scale)
  * [skew](#kma_pas.descriptive.skew)
  * [kurt](#kma_pas.descriptive.kurt)
  * [modus](#kma_pas.descriptive.modus)
  * [HuberM](#kma_pas.descriptive.HuberM)
  * [sum\_location](#kma_pas.descriptive.sum_location)
  * [sum\_variability](#kma_pas.descriptive.sum_variability)
  * [sum\_shape](#kma_pas.descriptive.sum_shape)

<a id="kma_pas.descriptive"></a>

# kma\_pas.descriptive

<a id="kma_pas.descriptive.min"></a>

#### min

```python
def min(data: pd.Series) -> float
```

Return the minimum value from the Series.

<a id="kma_pas.descriptive.max"></a>

#### max

```python
def max(data: pd.Series) -> float
```

Return the maximum value from the Series.

<a id="kma_pas.descriptive.quantile"></a>

#### quantile

```python
def quantile(
    data: pd.Series,
    prob: float | list[float],
    method: Literal["linear", "lower", "higher", "midpoint",
                    "nearest"] = "linear"
) -> float | pd.Series
```

Calculate quantiles of the Series.

Uses R's default type=7 quantile calculation (linear interpolation).

**Arguments**:

- `data` - Input data series
- `prob` - Quantile(s) to compute (0-1)
- `method` - Interpolation method - default 'linear' matches R's type=7
  - 'linear': Linear interpolation (R type=7, default)
  - 'lower': Lower value
  - 'higher': Higher value
  - 'midpoint': Midpoint of lower and higher
  - 'nearest': Nearest value
  

**Returns**:

  Quantile value(s)

<a id="kma_pas.descriptive.median"></a>

#### median

```python
def median(data: pd.Series) -> float
```

Return the median value from the Series.

<a id="kma_pas.descriptive.fivenum"></a>

#### fivenum

```python
def fivenum(data: pd.Series) -> pd.Series
```

Return Tukey's five-number summary: min, Q1, median, Q3, max.

<a id="kma_pas.descriptive.mean"></a>

#### mean

```python
def mean(data: pd.Series) -> float
```

Return the mean value from the Series.

<a id="kma_pas.descriptive.var"></a>

#### var

```python
def var(data: pd.Series) -> float
```

Return the variance of the Series.

<a id="kma_pas.descriptive.sd"></a>

#### sd

```python
def sd(data: pd.Series) -> float
```

Return the standard deviation of the Series.

<a id="kma_pas.descriptive.IQR"></a>

#### IQR

```python
def IQR(data: pd.Series) -> float
```

Return the interquartile range (IQR) of the Series.

<a id="kma_pas.descriptive.MAD"></a>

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

<a id="kma_pas.descriptive.coef_var"></a>

#### coef\_var

```python
def coef_var(data: pd.Series) -> float
```

Return the coefficient of variation (CV) of the Series.

<a id="kma_pas.descriptive.summary"></a>

#### summary

```python
def summary(data: pd.Series) -> pd.Series
```

Return a summary of statistics for the Series.

<a id="kma_pas.descriptive.scale"></a>

#### scale

```python
def scale(data: pd.Series) -> Tuple[pd.Series, float, float]
```

Return a standardized Series (z-scores).

<a id="kma_pas.descriptive.skew"></a>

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

<a id="kma_pas.descriptive.kurt"></a>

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

<a id="kma_pas.descriptive.modus"></a>

#### modus

```python
def modus(data: pd.Series) -> str | pd.Series
```

Return the mode(s) of the Series.

**Arguments**:

- `data` - Input data series
  

**Returns**:

  Mode value. If multiple modes exist, returns all modes as a Series.

<a id="kma_pas.descriptive.HuberM"></a>

#### HuberM

```python
def HuberM(data: pd.Series,
           c: float = 1.345,
           tol: float = 1e-06,
           max_iter: int = 100) -> float
```

Return Huber's M-estimator of location (iterative).
Matches R's DescTools::HuberM or MASS::huber.

**Arguments**:

- `data` - Input data
- `c` - Tuning constant (1.345 usually)
- `tol` - Convergence tolerance
- `max_iter` - Maximum iterations

<a id="kma_pas.descriptive.sum_location"></a>

#### sum\_location

```python
def sum_location(data: pd.Series) -> pd.Series
```

Summary for location statistic

<a id="kma_pas.descriptive.sum_variability"></a>

#### sum\_variability

```python
def sum_variability(data: pd.Series) -> pd.Series
```

Summary for variability statistic

<a id="kma_pas.descriptive.sum_shape"></a>

#### sum\_shape

```python
def sum_shape(data: pd.Series) -> pd.Series
```

Summary for shape statistic

