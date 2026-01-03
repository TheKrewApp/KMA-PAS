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
  * [cov](#kma_pas.descriptive.cov)
  * [cor](#kma_pas.descriptive.cor)
  * [trimmed\_mean](#kma_pas.descriptive.trimmed_mean)
  * [bowley](#kma_pas.descriptive.bowley)
  * [moors](#kma_pas.descriptive.moors)
  * [outliers](#kma_pas.descriptive.outliers)
  * [descdist](#kma_pas.descriptive.descdist)

<a id="kma_pas.descriptive"></a>

# kma_pas.descriptive

<a id="kma_pas.descriptive.min"></a>

#### kma_pas.descriptive.min

```python
def min(data: pd.Series) -> float
```

Return the minimum value from the Series.

<a id="kma_pas.descriptive.max"></a>

#### kma_pas.descriptive.max

```python
def max(data: pd.Series) -> float
```

Return the maximum value from the Series.

<a id="kma_pas.descriptive.quantile"></a>

#### kma_pas.descriptive.quantile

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

#### kma_pas.descriptive.median

```python
def median(data: pd.Series) -> float
```

Return the median value from the Series.

<a id="kma_pas.descriptive.fivenum"></a>

#### kma_pas.descriptive.fivenum

```python
def fivenum(data: pd.Series) -> pd.Series
```

Return Tukey's five-number summary: min, Q1, median, Q3, max.

<a id="kma_pas.descriptive.mean"></a>

#### kma_pas.descriptive.mean

```python
def mean(data: pd.Series, trim: float = 0.0) -> float
```

Return the mean value from the Series, optionally trimmed.

**Arguments**:

- `data` _pd.Series_ - Input data series
- `trim` _float, optional_ - Fraction of observations to trim from each end (0.0 to 0.5).
- `Default` - 0.0 (no trimming)
  - 0.0: Regular arithmetic mean
  - 0.1: Trim 10% from each end (20% total)
  - 0.25: Trim 25% from each end (50% total)
  - Maximum is 0.5 (would trim everything)
  

**Returns**:

- `float` - Mean value, possibly trimmed
  

**Example**:

    ```python
    data = pd.Series([1, 2, 3, 4, 5, 100])  # 100 is outlier
    mean(data)  # Regular mean
    # 19.166666666666668
    mean(data, trim=0.1)  # Trim 10% from each end
    # 3.5
    ```
  

**Notes**:

  Trimmed mean is robust to outliers. Common trim values:
  - 0.05: 5% trim (removes extreme 5% on each side)
  - 0.10: 10% trim
  - 0.25: 25% trim (interquartile mean)

<a id="kma_pas.descriptive.var"></a>

#### kma_pas.descriptive.var

```python
def var(data: pd.Series) -> float
```

Return the variance of the Series.

<a id="kma_pas.descriptive.sd"></a>

#### kma_pas.descriptive.sd

```python
def sd(data: pd.Series) -> float
```

Return the standard deviation of the Series.

<a id="kma_pas.descriptive.IQR"></a>

#### kma_pas.descriptive.IQR

```python
def IQR(data: pd.Series) -> float
```

Return the interquartile range (IQR) of the Series.

<a id="kma_pas.descriptive.MAD"></a>

#### kma_pas.descriptive.MAD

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

#### kma_pas.descriptive.coef_var

```python
def coef_var(data: pd.Series) -> float
```

Return the coefficient of variation (CV) of the Series.

<a id="kma_pas.descriptive.summary"></a>

#### kma_pas.descriptive.summary

```python
def summary(data: pd.Series) -> pd.Series
```

Return a summary of statistics for the Series.

<a id="kma_pas.descriptive.scale"></a>

#### kma_pas.descriptive.scale

```python
def scale(data: pd.Series) -> Tuple[pd.Series, float, float]
```

Return a standardized Series (z-scores).

<a id="kma_pas.descriptive.skew"></a>

#### kma_pas.descriptive.skew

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

#### kma_pas.descriptive.kurt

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

#### kma_pas.descriptive.modus

```python
def modus(data: pd.Series) -> str | pd.Series
```

Return the mode(s) of the Series.

**Arguments**:

- `data` - Input data series
  

**Returns**:

  Mode value. If multiple modes exist, returns all modes as a Series.

<a id="kma_pas.descriptive.HuberM"></a>

#### kma_pas.descriptive.HuberM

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

#### kma_pas.descriptive.sum_location

```python
def sum_location(data: pd.Series) -> pd.Series
```

Summary for location statistic

<a id="kma_pas.descriptive.sum_variability"></a>

#### kma_pas.descriptive.sum_variability

```python
def sum_variability(data: pd.Series) -> pd.Series
```

Summary for variability statistic

<a id="kma_pas.descriptive.sum_shape"></a>

#### kma_pas.descriptive.sum_shape

```python
def sum_shape(data: pd.Series) -> pd.Series
```

Summary for shape statistic

<a id="kma_pas.descriptive.cov"></a>

#### kma_pas.descriptive.cov

```python
def cov(x: pd.Series, y: pd.Series, use: str = "everything") -> float
```

Calculate covariance between two variables (like R's cov()).

**Arguments**:

- `x` _pd.Series_ - First variable
- `y` _pd.Series_ - Second variable
- `use` _str, optional_ - How to handle missing values. Default: "everything"
  - "everything": Return NaN if any NA values
  - "complete.obs": Use only complete pairs (remove NA)
  - "pairwise.complete.obs": Same as complete.obs for single pair
  

**Returns**:

- `float` - Covariance value
  

**Example**:

    ```python
    x = pd.Series([1, 2, 3, 4, 5])
    y = pd.Series([2, 4, 5, 4, 5])
    cov(x, y)
    # 1.5
    ```
  
    ```python
    # With missing values
    x = pd.Series([1, 2, np.nan, 4, 5])
    y = pd.Series([2, 4, 5, 4, 5])
    cov(x, y, use="complete.obs")  # Removes NA pairs
    ```

<a id="kma_pas.descriptive.cor"></a>

#### kma_pas.descriptive.cor

```python
def cor(x: pd.Series,
        y: pd.Series,
        use: str = "everything",
        method: str = "pearson") -> float
```

Calculate correlation between two variables (like R's cor()).

**Arguments**:

- `x` _pd.Series_ - First variable
- `y` _pd.Series_ - Second variable
- `use` _str, optional_ - How to handle missing values. Default: "everything"
  - "everything": Return NaN if any NA values
  - "complete.obs": Use only complete pairs (remove NA)
  - "pairwise.complete.obs": Same as complete.obs for single pair
- `method` _str, optional_ - Correlation method. Default: "pearson"
  - "pearson": Pearson correlation coefficient
  - "spearman": Spearman rank correlation
  - "kendall": Kendall tau correlation
  

**Returns**:

- `float` - Correlation coefficient (-1 to 1)
  

**Example**:

    ```python
    x = pd.Series([1, 2, 3, 4, 5])
    y = pd.Series([2, 4, 6, 8, 10])
    cor(x, y)
    # 1.0  # Perfect positive correlation
    ```
  
    ```python
    # With missing values
    x = pd.Series([1, 2, np.nan, 4, 5])
    y = pd.Series([2, 4, 5, 4, 5])
    cor(x, y, use="complete.obs")
    ```
  

**Notes**:

  Pearson correlation measures linear relationship.
  Spearman/Kendall measure monotonic relationship.

<a id="kma_pas.descriptive.trimmed_mean"></a>

#### kma_pas.descriptive.trimmed_mean

```python
def trimmed_mean(data: pd.Series, trim: float = 0.0) -> float
```

Calculate the trimmed mean of the Series.

**Arguments**:

- `data` - Input Series
- `trim` - Fraction (0 to 0.5) of observations to be trimmed from each end
  before the mean is computed. trim=0.1 removes 10% from each end.
  

**Returns**:

  Trimmed mean value
  

**Example**:

    ```python
    s = pd.Series([1, 2, 3, 4, 5, 100])
    trimmed_mean(s, trim=0.1)  # Removes lowest and highest 10%
    ```

<a id="kma_pas.descriptive.bowley"></a>

#### kma_pas.descriptive.bowley

```python
def bowley(data: pd.Series, alpha: float = 0.25) -> float
```

Calculate Bowley's quantile skewness measure based on the interquartile range.

This is a robust measure of skewness that uses quantiles instead of moments,
making it less sensitive to outliers than the classical skewness measure.

**Arguments**:

- `data` - Input Series
- `alpha` - Lower quantile of the range to be regarded (default 0.25 for quartiles)
  The function uses quantiles at alpha, 0.5, and (1-alpha)
  

**Returns**:

  Bowley's quantile skewness coefficient
  - Value near 0 indicates symmetry
  - Positive value indicates right skewness
  - Negative value indicates left skewness
  
  Formula:
  (Q3 + Q1 - 2*Q2) / (Q3 - Q1)
  where Q1, Q2, Q3 are quantiles at alpha, 0.5, and (1-alpha)
  

**Example**:

    ```python
    s = pd.Series([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    bowley(s)  # Should be close to 0 for symmetric data
    bowley(s, alpha=0.125)  # Use octiles instead of quartiles
    ```

<a id="kma_pas.descriptive.moors"></a>

#### kma_pas.descriptive.moors

```python
def moors(data: pd.Series) -> float
```

Calculate Moors' octile kurtosis coefficient.

This is a robust measure of kurtosis that uses octiles instead of moments,
making it less sensitive to outliers than the classical kurtosis measure.

**Arguments**:

- `data` - Input Series
  

**Returns**:

  Moors' kurtosis coefficient
  - T = 1.23 for normal distribution
  - T > 1.23 indicates leptokurtic (heavy tails, sharp peak)
  - T < 1.23 indicates platykurtic (light tails, flat peak)
  
  Formula:
  T = ((E7 - E5) + (E3 - E1)) / (E6 - E2)
  where E_i is the i-th octile (i/8 quantile)
  
  Reference:
  Moors, J. J. A. (1988). A quantile alternative for kurtosis.
  The Statistician, 37(1), 25-32.
  

**Example**:

    ```python
    s = pd.Series([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    moors(s)
    ```

<a id="kma_pas.descriptive.outliers"></a>

#### kma_pas.descriptive.outliers

```python
def outliers(
    data: pd.Series,
    method: Literal["IQR", "STD", "VAL"] = "IQR",
    factor: float | None = None,
    threshold: float | Tuple[float, float] | None = None,
    bounds: bool = False
) -> Tuple[pd.Series, pd.Series, float, float] | Tuple[pd.Series, pd.Series]
```

Identify outliers in the Series using specified method.

**Arguments**:

- `data` - Input Series
- `method` - Method to identify outliers ("IQR" or "STD")
  - "IQR": Uses interquartile range (IQR) method
  - "STD": Uses standard deviation (SD) method
  - "VAL": Uses parameter threshold value to cut off outliers
- `factor` - Multiplier for threshold (default: 1.5 for IQR, 3 for STD)
- `threshold` - Cut off value for VAL method. Can be:
  - float: upper bound only (values > threshold are outliers)
  - tuple (lower, upper): values outside range are outliers
- `bounds` - Switch to return Upper and Lower bounds
  

**Returns**:

  Typle of (CleanData, Outliers)
  
  if bounds:
  Tuple of (CleanData, Outliers, UpperBound, LowerBound)
  
  

**Example**:

    ```python
    # IQR
    x = outliers(data, "IQR")
    ```
  
    ```python
    # STD
    x = outliers(data, "STD")
    ```
  
    ```python
    # VAL (upper bound only)
    x = outliers(data, "VAL", threshold=60)
    ```
  
    ```python
    # VAL (both bounds)
    x = outliers(data, "VAL", threshold=(10, 60))
    ```

<a id="kma_pas.descriptive.descdist"></a>

#### kma_pas.descriptive.descdist

```python
def descdist(data: pd.Series,
             discrete: bool = False,
             boot: int | None = None,
             method: Literal["unbiased", "sample"] = "unbiased",
             graph: bool = True,
             obs_col: str = "red",
             obs_pch: str = "o",
             boot_col: str = "orange",
             ax=None) -> dict
```

Description of an empirical distribution for non-censored data.

Computes descriptive parameters of an empirical distribution and optionally
provides a Cullen-Frey skewness-kurtosis plot. This is a Python implementation
of R's fitdistrplus::descdist function.

**Arguments**:

- `data` - A numeric Series or array-like object
- `discrete` - If True, the distribution is considered discrete (shows Poisson, negative binomial)
  If False (default), shows continuous distributions (uniform, normal, logistic,
  lognormal, beta, gamma)
- `boot` - If not None, bootstrap samples are plotted. Must be >= 10.
  Plots 'boot' values of skewness and kurtosis from bootstrap samples.
- `method` - "unbiased" (default) for unbiased estimated values of statistics,
  or "sample" for sample values
- `graph` - If True (default), creates the skewness-kurtosis plot
- `obs_col` - Color for the observed point on the plot (default: "red")
- `obs_pch` - Marker style for the observed point (default: "o")
- `boot_col` - Color for bootstrap points on the plot (default: "orange")
- `ax` - Matplotlib axes object. If None and graph=True, creates new figure.
  

**Returns**:

  Dictionary with keys:
  - min: minimum value
  - max: maximum value
  - median: median value
  - mean: mean value
  - sd: standard deviation (sample or unbiased)
  - skewness: skewness (sample or unbiased)
  - kurtosis: kurtosis (sample or unbiased)
  - method: the method used ("unbiased" or "sample")
  

**References**:

  Cullen AC and Frey HC (1999), Probabilistic techniques in exposure assessment.
  Plenum Press, USA, pp. 81-159.
  
  Delignette-Muller ML and Dutang C (2015), fitdistrplus: An R Package for
  Fitting Distributions. Journal of Statistical Software, 64(4), 1-34.
  

**Example**:

    ```python
    import pandas as pd
    import numpy as np
    from kma_pas.descriptive import descdist

    # Normal distribution
    np.random.seed(1234)
    x = pd.Series(np.random.normal(0, 1, 100))
    result = descdist(x, boot=100)
    print(result)

    # Beta distribution with bootstrap
    y = pd.Series(np.random.beta(0.5, 1, 100))
    descdist(y, boot=100, obs_col="blue", boot_col="darkgreen")

    # Discrete distribution (Poisson)
    z = pd.Series(np.random.poisson(2, 100))
    descdist(z, discrete=True, boot=100)
    ```

