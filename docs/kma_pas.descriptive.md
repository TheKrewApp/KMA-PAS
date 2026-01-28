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

Return the minimum value from the Series (like R's min()).

<h4>Arguments:</h4>

- `data` _pd.Series_ - Input data series
  

<h4>Returns:</h4>

- `float` - Minimum value
  

<h4>Example:</h4>

```python
data = pd.Series([5, 2, 8, 1, 9])
min(data)
# 1.0
```
  

<h4>Notes:</h4>

  - NA/NaN values are automatically removed
  - Non-numeric data is converted to numeric (errors become NaN)


---
### max

```python
def max(data: pd.Series) -> float
```

Return the maximum value from the Series (like R's max()).

<h4>Arguments:</h4>

- `data` _pd.Series_ - Input data series
  

<h4>Returns:</h4>

- `float` - Maximum value
  

<h4>Example:</h4>

```python
data = pd.Series([5, 2, 8, 1, 9])
max(data)
# 9.0
```
  

<h4>Notes:</h4>

  - NA/NaN values are automatically removed
  - Non-numeric data is converted to numeric (errors become NaN)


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

Return the median (50th percentile) of the Series (like R's median()).

<h4>Arguments:</h4>

- `data` _pd.Series_ - Input data series
  

<h4>Returns:</h4>

- `float` - Median value
  

<h4>Example:</h4>

```python
data = pd.Series([1, 2, 3, 4, 5])
median(data)
# 3.0
```
  
```python
# Even number of values - returns average of middle two
data = pd.Series([1, 2, 3, 4])
median(data)
# 2.5
```
  

<h4>Notes:</h4>

  - NA/NaN values are automatically removed
  - For even-length data, returns average of two middle values


---
### fivenum

```python
def fivenum(data: pd.Series) -> pd.Series
```

Return Tukey's five-number summary (like R's fivenum()).

The five-number summary provides a concise description of the distribution:
minimum, first quartile, median, third quartile, and maximum.

<h4>Arguments:</h4>

- `data` _pd.Series_ - Input data series
  

<h4>Returns:</h4>

- `pd.Series` - Five-number summary with labeled values:
  - min: Minimum value
  - Q1: First quartile (25th percentile)
  - median: Median (50th percentile)
  - Q3: Third quartile (75th percentile)
  - max: Maximum value
  

<h4>Example:</h4>

```python
data = pd.Series([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
fivenum(data)
# min       1.00
# Q1        3.25
# median    5.50
# Q3        7.75
# max      10.00
```
  

<h4>Notes:</h4>

  - Foundation of box plots (box shows Q1-Q3, line at median, whiskers to min/max)
  - More robust than mean/std for skewed or outlier-prone data
  - Quartiles computed using R's type 7 method (default)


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

Return the sample variance of the Series (like R's var()).

<h4>Arguments:</h4>

- `data` _pd.Series_ - Input data series
  

<h4>Returns:</h4>

- `float` - Sample variance (using n-1 denominator)
  

<h4>Example:</h4>

```python
data = pd.Series([1, 2, 3, 4, 5])
var(data)
# 2.5
```
  

<h4>Notes:</h4>

  - Uses Bessel's correction (n-1 denominator) for unbiased estimate
  - NA/NaN values are automatically removed
  - Formula: Σ(x - mean)² / (n - 1)


---
### sd

```python
def sd(data: pd.Series) -> float
```

Return the sample standard deviation of the Series (like R's sd()).

<h4>Arguments:</h4>

- `data` _pd.Series_ - Input data series
  

<h4>Returns:</h4>

- `float` - Sample standard deviation (using n-1 denominator)
  

<h4>Example:</h4>

```python
data = pd.Series([1, 2, 3, 4, 5])
sd(data)
# 1.5811388300841898
```
  

<h4>Notes:</h4>

  - Uses Bessel's correction (n-1 denominator) for unbiased estimate
  - NA/NaN values are automatically removed
  - Formula: sqrt(Σ(x - mean)² / (n - 1))


---
### IQR

```python
def IQR(data: pd.Series) -> float
```

Return the interquartile range (IQR) of the Series (like R's IQR()).

The IQR is the difference between the 75th and 25th percentiles (Q3 - Q1).
It measures the spread of the middle 50% of the data and is robust to outliers.

<h4>Arguments:</h4>

- `data` _pd.Series_ - Input data series
  

<h4>Returns:</h4>

- `float` - Interquartile range (Q3 - Q1)
  

<h4>Example:</h4>

```python
data = pd.Series([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
IQR(data)
# 4.5  (Q3=7.75, Q1=3.25)
```
  

<h4>Notes:</h4>

  - Robust measure of spread (not affected by outliers)
  - Used in outlier detection (values beyond Q1-1.5*IQR or Q3+1.5*IQR)
  - NA/NaN values are automatically removed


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

The CV is the ratio of standard deviation to mean, expressed as a decimal.
It measures relative variability and allows comparison of variability
between datasets with different units or scales.

<h4>Arguments:</h4>

- `data` _pd.Series_ - Input data series
  

<h4>Returns:</h4>

- `float` - Coefficient of variation (sd / mean)
  Returns NaN if mean is zero
  

<h4>Example:</h4>

```python
data = pd.Series([10, 12, 14, 16, 18])
coef_var(data)
# 0.2357  (23.57% relative variability)
```
  

<h4>Notes:</h4>

  - Dimensionless measure (no units)
  - Useful for comparing variability of datasets with different scales
  - CV < 0.1: Low variability
  - CV > 1.0: High variability (sd exceeds mean)
  - Multiply by 100 for percentage form


---
### summary

```python
def summary(data: pd.Series) -> pd.Series
```

Return a comprehensive summary of statistics for the Series (like R's summary()).

Provides a complete statistical overview including location, spread, shape,
and distributional characteristics.

<h4>Arguments:</h4>

- `data` _pd.Series_ - Input data series
  

<h4>Returns:</h4>

- `pd.Series` - Series containing 14 summary statistics:
  - min: Minimum value
  - Q1: First quartile (25th percentile)
  - median: Median (50th percentile)
  - mean: Arithmetic mean
  - Q3: Third quartile (75th percentile)
  - max: Maximum value
  - std: Standard deviation
  - var: Variance
  - IQR: Interquartile range
  - MAD: Median absolute deviation
  - skew: Skewness
  - kurt: Excess kurtosis
  - CoefVar: Coefficient of variation
  - count: Number of non-NA observations
  

<h4>Example:</h4>

```python
data = pd.Series([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
summary(data)
# min       1.00
# Q1        3.25
# median    5.50
# mean      5.50
# Q3        7.75
# max      10.00
# std       3.03
# var       9.17
# IQR       4.50
# MAD       3.71
# skew      0.00
# kurt     -1.22
# CoefVar   0.55
# count    10.00
```
  

<h4>Notes:</h4>

  More comprehensive than R's summary() which only shows min, Q1, median, mean, Q3, max.


---
### scale

```python
def scale(data: pd.Series) -> Tuple[pd.Series, float, float]
```

Return a standardized Series (z-scores) with mean and standard deviation (like R's scale()).

Standardization transforms data to have mean=0 and standard deviation=1.
This is useful for comparing variables on different scales.

<h4>Arguments:</h4>

- `data` _pd.Series_ - Input data series
  

<h4>Returns:</h4>

  Tuple[pd.Series, float, float]: (standardized_data, mean, std_dev)
  - standardized_data: Z-scores (mean=0, sd=1)
  - mean: Original mean (for back-transformation)
  - std_dev: Original standard deviation (for back-transformation)
  

<h4>Example:</h4>

```python
data = pd.Series([10, 20, 30, 40, 50])
z_scores, mu, sigma = scale(data)
print(z_scores)
# 0   -1.414214
# 1   -0.707107
# 2    0.000000
# 3    0.707107
# 4    1.414214
print(f"mean={mu}, sd={sigma}")
# mean=30.0, sd=15.811388300841896
```
  

<h4>Notes:</h4>

  - Formula: z = (x - mean) / sd
  - Useful for comparing variables with different units
  - Required for many statistical tests and machine learning algorithms
  - Back-transform: x = z * sd + mean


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

Return the mode(s) of the Series - the most frequently occurring value(s).

<h4>Arguments:</h4>

- `data` _pd.Series_ - Input data series (can be numeric or categorical)
  

<h4>Returns:</h4>

  Single value or pd.Series:
  - If one mode: Returns that value
  - If multiple modes (multimodal): Returns Series of all modes
  

<h4>Example:</h4>

```python
# Single mode
data = pd.Series([1, 2, 2, 3, 3, 3, 4])
modus(data)
# 3
```
  
```python
# Multiple modes (bimodal)
data = pd.Series([1, 2, 2, 3, 3, 4])
modus(data)
# 0    2
# 1    3
# dtype: int64
```
  
```python
# Works with categorical data
data = pd.Series(['A', 'B', 'B', 'C', 'B', 'A', 'B'])
modus(data)
# 'B'
```
  

<h4>Notes:</h4>

  - Unlike mean/median, mode works with both numeric and categorical data
  - If all values occur with same frequency, all are considered modes
  - NA/NaN values are ignored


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

