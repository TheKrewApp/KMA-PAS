# Table of Contents

* [kma\_pas.descriptive](#descriptive)
  * [min](#min)
  * [max](#max)
  * [quantile](#quantile)
  * [median](#median)
  * [fivenum](#fivenum)
  * [mean](#mean)
  * [var](#var)
  * [sd](#sd)
  * [IQR](#IQR)
  * [MAD](#MAD)
  * [coef\_var](#coef_var)
  * [summary](#summary)
  * [scale](#scale)
  * [skew](#skew)
  * [kurt](#kurt)
  * [modus](#modus)
  * [HuberM](#HuberM)
  * [sum\_location](#sum_location)
  * [sum\_variability](#sum_variability)
  * [sum\_shape](#sum_shape)
  * [cov](#cov)
  * [cor](#cor)
  * [trimmed\_mean](#trimmed_mean)
  * [bowley](#bowley)
  * [moors](#moors)
  * [outliers](#outliers)
  * [descdist](#descdist)
  * [fit\_dist](#fit_dist)


---
### kma_pas.descriptive


---
### min

```python
def min(data: pd.Series) -> float
```

Return the minimum value from the Series.


---
### max

```python
def max(data: pd.Series) -> float
```

Return the maximum value from the Series.


---
### quantile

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

<h4>Arguments:</h4>

- `data` - Input data series
- `prob` - Quantile(s) to compute (0-1)
- `method` - Interpolation method - default 'linear' matches R's type=7
  - 'linear': Linear interpolation (R type=7, default)
  - 'lower': Lower value
  - 'higher': Higher value
  - 'midpoint': Midpoint of lower and higher
  - 'nearest': Nearest value
  

<h4>Returns:</h4>

  Quantile value(s)


---
### median

```python
def median(data: pd.Series) -> float
```

Return the median value from the Series.


---
### fivenum

```python
def fivenum(data: pd.Series) -> pd.Series
```

Return Tukey's five-number summary: min, Q1, median, Q3, max.


---
### mean

```python
def mean(data: pd.Series, trim: float = 0.0) -> float
```

Return the mean value from the Series, optionally trimmed.

<h4>Arguments:</h4>

- `data` _pd.Series_ - Input data series
- `trim` _float, optional_ - Fraction of observations to trim from each end (0.0 to 0.5).
- `Default` - 0.0 (no trimming)
  - 0.0: Regular arithmetic mean
  - 0.1: Trim 10% from each end (20% total)
  - 0.25: Trim 25% from each end (50% total)
  - Maximum is 0.5 (would trim everything)
  

<h4>Returns:</h4>

- `float` - Mean value, possibly trimmed
  

<h4>Example:</h4>

```python
data = pd.Series([1, 2, 3, 4, 5, 100])  # 100 is outlier
mean(data)  # Regular mean
# 19.166666666666668
mean(data, trim=0.1)  # Trim 10% from each end
# 3.5
```
  

<h4>Notes:</h4>

  Trimmed mean is robust to outliers. Common trim values:
  - 0.05: 5% trim (removes extreme 5% on each side)
  - 0.10: 10% trim
  - 0.25: 25% trim (interquartile mean)


---
### var

```python
def var(data: pd.Series) -> float
```

Return the variance of the Series.


---
### sd

```python
def sd(data: pd.Series) -> float
```

Return the standard deviation of the Series.


---
### IQR

```python
def IQR(data: pd.Series) -> float
```

Return the interquartile range (IQR) of the Series.


---
### MAD

```python
def MAD(data: pd.Series, constant: float = 1.4826) -> float
```

Return the median absolute deviation (MAD) of the Series.

<h4>Arguments:</h4>

- `data` - Input data series
- `constant` - Scaling constant (default 1.4826 matches R's mad() for normal distribution)
  

<h4>Notes:</h4>

  R uses constant=1.4826 by default to make MAD consistent with standard deviation
  for normally distributed data. Set constant=1 for raw MAD without scaling.


---
### coef_var

```python
def coef_var(data: pd.Series) -> float
```

Return the coefficient of variation (CV) of the Series.


---
### summary

```python
def summary(data: pd.Series) -> pd.Series
```

Return a summary of statistics for the Series.


---
### scale

```python
def scale(data: pd.Series) -> Tuple[pd.Series, float, float]
```

Return a standardized Series (z-scores).


---
### skew

```python
def skew(data: pd.Series, method: int = 3) -> float
```

Return the skewness of the Series (DescTools::Skew formula).

<h4>Arguments:</h4>

- `data` - Input data series
- `method` - Calculation method (default 3, matches DescTools default)
- `1` - g_1 = m_3 / m_2^(3/2) (Stata, textbooks)
- `2` - G_1 = g_1 * sqrt(n(n-1)) / (n-2) (SAS, SPSS)
- `3` - b_1 = g_1 * ((n-1)/n)^(3/2) (MINITAB, BMDP, DescTools default)


---
### kurt

```python
def kurt(data: pd.Series, method: int = 3) -> float
```

Return the excess kurtosis of the Series (DescTools::Kurt formula).

<h4>Arguments:</h4>

- `data` - Input data series
- `method` - Calculation method (default 3, matches DescTools default)
- `1` - g_2 = m_4 / m_2^2 - 3 (Stata, textbooks)
- `2` - G_2 = ((n+1) g_2 + 6) * (n-1) / ((n-2)(n-3)) (SAS, SPSS)
- `3` - b_2 = (g_2 + 3) * (1 - 1/n)^2 - 3 (MINITAB, BMDP, DescTools default)


---
### modus

```python
def modus(data: pd.Series) -> str | pd.Series
```

Return the mode(s) of the Series.

<h4>Arguments:</h4>

- `data` - Input data series
  

<h4>Returns:</h4>

  Mode value. If multiple modes exist, returns all modes as a Series.


---
### HuberM

```python
def HuberM(data: pd.Series,
           c: float = 1.345,
           tol: float = 1e-06,
           max_iter: int = 100) -> float
```

Return Huber's M-estimator of location (iterative).
Matches R's DescTools::HuberM or MASS::huber.

<h4>Arguments:</h4>

- `data` - Input data
- `c` - Tuning constant (1.345 usually)
- `tol` - Convergence tolerance
- `max_iter` - Maximum iterations


---
### sum_location

```python
def sum_location(data: pd.Series) -> pd.Series
```

Summary for location statistic


---
### sum_variability

```python
def sum_variability(data: pd.Series) -> pd.Series
```

Summary for variability statistic


---
### sum_shape

```python
def sum_shape(data: pd.Series) -> pd.Series
```

Summary for shape statistic


---
### cov

```python
def cov(x: pd.Series, y: pd.Series, use: str = "everything") -> float
```

Calculate covariance between two variables (like R's cov()).

<h4>Arguments:</h4>

- `x` _pd.Series_ - First variable
- `y` _pd.Series_ - Second variable
- `use` _str, optional_ - How to handle missing values. Default: "everything"
  - "everything": Return NaN if any NA values
  - "complete.obs": Use only complete pairs (remove NA)
  - "pairwise.complete.obs": Same as complete.obs for single pair
  

<h4>Returns:</h4>

- `float` - Covariance value
  

<h4>Example:</h4>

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


---
### cor

```python
def cor(x: pd.Series,
        y: pd.Series,
        use: str = "everything",
        method: str = "pearson") -> float
```

Calculate correlation between two variables (like R's cor()).

<h4>Arguments:</h4>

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
  

<h4>Returns:</h4>

- `float` - Correlation coefficient (-1 to 1)
  

<h4>Example:</h4>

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
  

<h4>Notes:</h4>

  Pearson correlation measures linear relationship.
  Spearman/Kendall measure monotonic relationship.


---
### trimmed_mean

```python
def trimmed_mean(data: pd.Series, trim: float = 0.0) -> float
```

Calculate the trimmed mean of the Series.

<h4>Arguments:</h4>

- `data` - Input Series
- `trim` - Fraction (0 to 0.5) of observations to be trimmed from each end
  before the mean is computed. trim=0.1 removes 10% from each end.
  

<h4>Returns:</h4>

  Trimmed mean value
  

<h4>Example:</h4>

```python
s = pd.Series([1, 2, 3, 4, 5, 100])
trimmed_mean(s, trim=0.1)  # Removes lowest and highest 10%
```


---
### bowley

```python
def bowley(data: pd.Series, alpha: float = 0.25) -> float
```

Calculate Bowley's quantile skewness measure based on the interquartile range.

This is a robust measure of skewness that uses quantiles instead of moments,
making it less sensitive to outliers than the classical skewness measure.

<h4>Arguments:</h4>

- `data` - Input Series
- `alpha` - Lower quantile of the range to be regarded (default 0.25 for quartiles)
  The function uses quantiles at alpha, 0.5, and (1-alpha)
  

<h4>Returns:</h4>

  Bowley's quantile skewness coefficient
  - Value near 0 indicates symmetry
  - Positive value indicates right skewness
  - Negative value indicates left skewness
  
  Formula:
  (Q3 + Q1 - 2*Q2) / (Q3 - Q1)
  where Q1, Q2, Q3 are quantiles at alpha, 0.5, and (1-alpha)
  

<h4>Example:</h4>

```python
s = pd.Series([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
bowley(s)  # Should be close to 0 for symmetric data
bowley(s, alpha=0.125)  # Use octiles instead of quartiles
```


---
### moors

```python
def moors(data: pd.Series) -> float
```

Calculate Moors' octile kurtosis coefficient.

This is a robust measure of kurtosis that uses octiles instead of moments,
making it less sensitive to outliers than the classical kurtosis measure.

<h4>Arguments:</h4>

- `data` - Input Series
  

<h4>Returns:</h4>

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
  

<h4>Example:</h4>

```python
s = pd.Series([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
moors(s)
```


---
### outliers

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

<h4>Arguments:</h4>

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
  

<h4>Returns:</h4>

  Typle of (CleanData, Outliers)
  
  if bounds:
  Tuple of (CleanData, Outliers, UpperBound, LowerBound)
  
  

<h4>Example:</h4>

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


---
### descdist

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

<h4>Arguments:</h4>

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
  

<h4>Returns:</h4>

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
  

<h4>Example:</h4>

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


---
### fit_dist

```python
def fit_dist(data: pd.Series,
             distributions: list[str] | None = None,
             sort_by: str = "AIC") -> pd.DataFrame
```

Fit multiple distributions to data and compare using AIC/BIC.

Fits specified distributions to the data using Maximum Likelihood Estimation
and returns a comparison table sorted by information criterion.

<h4>Arguments:</h4>

- `data` _pd.Series_ - Input data to fit distributions to
- `distributions` _list[str], optional_ - List of distributions to fit.
- `Default` - ["norm", "lognorm", "gamma", "expon", "weibull", "logistic"]
- `Available` - "norm", "lognorm", "gamma", "expon", "weibull", "logistic", "beta", "uniform"
- `sort_by` _str, optional_ - Sort results by "AIC" or "BIC". Default: "AIC"
  

<h4>Returns:</h4>

- `pd.DataFrame` - Table with columns:
  - distribution: Name of distribution
  - AIC: Akaike Information Criterion (lower is better)
  - BIC: Bayesian Information Criterion (lower is better)
  - params: Fitted parameters as dict
  

<h4>Example:</h4>

```python
# Fit default distributions
results = fit_dist(chol)
print(results)

# Fit specific distributions
results = fit_dist(chol, distributions=["norm", "lognorm", "gamma"])

# Sort by BIC instead of AIC
results = fit_dist(chol, sort_by="BIC")
```
  

<h4>Notes:</h4>

  - Lower AIC/BIC values indicate better fit
  - AIC penalizes model complexity less than BIC
  - Use with plot_qq() to visually verify the best fit
  
  Reference:
  Similar to R's fitdistrplus::fitdist()

