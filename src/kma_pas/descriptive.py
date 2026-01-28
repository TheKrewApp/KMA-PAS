from typing import Tuple, Literal
import pandas as pd
import numpy as np
from scipy import stats

from kma_pas.internal import clean_series


"""
Module with descriptive statistics functions.

Functions:
- min: Return the minimum value from the Series.
- max: Return the maximum value from the Series.
- quantile: Calculate quantiles of the Series.
- median: Return the median value from the Series.
- fivenum: Return Tukey's five-number summary.
- mean: Return the mean value from the Series.
- summary: Return a summary of statistics for the Series.
- var: Return the variance of the Series.
- sd: Return the standard deviation of the Series.
- IQR: Return the interquartile range (IQR) of the Series.
- MAD: Return the median absolute deviation (MAD) of the Series.
- coef_var: Return the coefficient of variation (CV) of the Series.
- scale: Return a standardized Series (z-scores).
- skew: Return the skewness of the Series.
- kurt: Return the excess kurtosis of the Series.
- modus: Return the mode(s) of the Series.
- HuberM: Return Huber's M-estimator of location.
- sum_location: Summary for location statistic
- sum_variability: Summary for variability statistic
- sum_shape: Summary for shape statistic
- cov: Calculate covariance between two variables.
- cor: Calculate correlation between two variables.
- trimmed_mean: Calculate the trimmed mean.
- bowley: Calculate Bowley's quantile skewness.
- moors: Calculate Moors' octile kurtosis.
- outliers: Identify outliers with support for IQR and sd methods.
- descdist: Create Cullen-Frey plot for distribution identification.
"""


def min(data: pd.Series) -> float:
    """Return the minimum value from the Series (like R's min()).

    Args:
        data (pd.Series): Input data series

    Returns:
        float: Minimum value

    Example:
        ```python
        data = pd.Series([5, 2, 8, 1, 9])
        min(data)
        # 1.0
        ```

    Note:
        - NA/NaN values are automatically removed
        - Non-numeric data is converted to numeric (errors become NaN)
    """
    # Convert non-numeric data to numeric, coercing errors to NaN
    if not pd.api.types.is_numeric_dtype(data):
        numeric_data = pd.to_numeric(data, errors="coerce")
        clean_data = pd.Series(numeric_data).dropna()
    else:
        clean_data = data.dropna()
    return float(clean_data.min())


def max(data: pd.Series) -> float:
    """Return the maximum value from the Series (like R's max()).

    Args:
        data (pd.Series): Input data series

    Returns:
        float: Maximum value

    Example:
        ```python
        data = pd.Series([5, 2, 8, 1, 9])
        max(data)
        # 9.0
        ```

    Note:
        - NA/NaN values are automatically removed
        - Non-numeric data is converted to numeric (errors become NaN)
    """
    # Convert non-numeric data to numeric, coercing errors to NaN
    if not pd.api.types.is_numeric_dtype(data):
        numeric_data = pd.to_numeric(data, errors="coerce")
        clean_data = pd.Series(numeric_data).dropna()
    else:
        clean_data = data.dropna()
    return float(clean_data.max())


def quantile(
    data: pd.Series,
    prob: float | list[float],
    method: Literal["linear", "lower", "higher", "midpoint", "nearest"] = "linear",
) -> float | pd.Series:
    """Calculate quantiles of the Series.

    Uses R's default type=7 quantile calculation (linear interpolation).

    Args:
        data: Input data series
        prob: Quantile(s) to compute (0-1)
        method: Interpolation method - default 'linear' matches R's type=7
            - 'linear': Linear interpolation (R type=7, default)
            - 'lower': Lower value
            - 'higher': Higher value
            - 'midpoint': Midpoint of lower and higher
            - 'nearest': Nearest value

    Returns:
        Quantile value(s)
    """
    clean_data = clean_series(data)

    # Use numpy.quantile for better R compatibility
    # method='linear' matches R's default type=7
    result = np.quantile(clean_data, prob, method=method)

    # Return float if single quantile, otherwise Series
    if isinstance(prob, (list, np.ndarray)):
        return pd.Series(result, index=prob)
    else:
        return float(result)


def median(data: pd.Series) -> float:
    """Return the median (50th percentile) of the Series (like R's median()).

    Args:
        data (pd.Series): Input data series

    Returns:
        float: Median value

    Example:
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

    Note:
        - NA/NaN values are automatically removed
        - For even-length data, returns average of two middle values
    """
    clean_data = clean_series(data)
    return float(clean_data.median())


def fivenum(data: pd.Series) -> pd.Series:
    """Return Tukey's five-number summary (like R's fivenum()).

    The five-number summary provides a concise description of the distribution:
    minimum, first quartile, median, third quartile, and maximum.

    Args:
        data (pd.Series): Input data series

    Returns:
        pd.Series: Five-number summary with labeled values:
            - min: Minimum value
            - Q1: First quartile (25th percentile)
            - median: Median (50th percentile)
            - Q3: Third quartile (75th percentile)
            - max: Maximum value

    Example:
        ```python
        data = pd.Series([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
        fivenum(data)
        # min       1.00
        # Q1        3.25
        # median    5.50
        # Q3        7.75
        # max      10.00
        ```

    Note:
        - Foundation of box plots (box shows Q1-Q3, line at median, whiskers to min/max)
        - More robust than mean/std for skewed or outlier-prone data
        - Quartiles computed using R's type 7 method (default)
    """
    clean_data = clean_series(data)
    return pd.Series(
        [
            clean_data.min(),
            quantile(clean_data, 0.25),
            clean_data.median(),
            quantile(clean_data, 0.75),
            clean_data.max(),
        ],
        index=["min", "Q1", "median", "Q3", "max"],
    )


def mean(data: pd.Series, trim: float = 0.0) -> float:
    """Return the mean value from the Series, optionally trimmed.

    Args:
        data (pd.Series): Input data series
        trim (float, optional): Fraction of observations to trim from each end (0.0 to 0.5).
            Default: 0.0 (no trimming)
            - 0.0: Regular arithmetic mean
            - 0.1: Trim 10% from each end (20% total)
            - 0.25: Trim 25% from each end (50% total)
            - Maximum is 0.5 (would trim everything)

    Returns:
        float: Mean value, possibly trimmed

    Example:
        ```python
        data = pd.Series([1, 2, 3, 4, 5, 100])  # 100 is outlier
        mean(data)  # Regular mean
        # 19.166666666666668
        mean(data, trim=0.1)  # Trim 10% from each end
        # 3.5
        ```

    Note:
        Trimmed mean is robust to outliers. Common trim values:
        - 0.05: 5% trim (removes extreme 5% on each side)
        - 0.10: 10% trim
        - 0.25: 25% trim (interquartile mean)
    """
    if trim < 0 or trim >= 0.5:
        raise ValueError("trim must be between 0 and 0.5 (exclusive of 0.5)")

    clean_data = clean_series(data)

    if trim == 0.0:
        # Regular mean - no trimming
        return float(clean_data.mean())

    # Calculate trimmed mean
    n = len(clean_data)
    if n == 0:
        return float("nan")

    # Sort the data
    sorted_data = clean_data.sort_values().reset_index(drop=True)

    # Calculate number of values to trim from each end
    trim_count = int(n * trim)

    # If trim_count is 0 (e.g., small dataset), return regular mean
    if trim_count == 0:
        return float(sorted_data.mean())

    # Trim from both ends and calculate mean
    trimmed_data = sorted_data.iloc[trim_count:-trim_count]

    return float(trimmed_data.mean())


def var(data: pd.Series) -> float:
    """Return the sample variance of the Series (like R's var()).

    Args:
        data (pd.Series): Input data series

    Returns:
        float: Sample variance (using n-1 denominator)

    Example:
        ```python
        data = pd.Series([1, 2, 3, 4, 5])
        var(data)
        # 2.5
        ```

    Note:
        - Uses Bessel's correction (n-1 denominator) for unbiased estimate
        - NA/NaN values are automatically removed
        - Formula: Σ(x - mean)² / (n - 1)
    """
    clean_data = clean_series(data)
    return float(clean_data.var())


def sd(data: pd.Series) -> float:
    """Return the sample standard deviation of the Series (like R's sd()).

    Args:
        data (pd.Series): Input data series

    Returns:
        float: Sample standard deviation (using n-1 denominator)

    Example:
        ```python
        data = pd.Series([1, 2, 3, 4, 5])
        sd(data)
        # 1.5811388300841898
        ```

    Note:
        - Uses Bessel's correction (n-1 denominator) for unbiased estimate
        - NA/NaN values are automatically removed
        - Formula: sqrt(Σ(x - mean)² / (n - 1))
    """
    clean_data = clean_series(data)
    return float(clean_data.std())


def IQR(data: pd.Series) -> float:
    """Return the interquartile range (IQR) of the Series (like R's IQR()).

    The IQR is the difference between the 75th and 25th percentiles (Q3 - Q1).
    It measures the spread of the middle 50% of the data and is robust to outliers.

    Args:
        data (pd.Series): Input data series

    Returns:
        float: Interquartile range (Q3 - Q1)

    Example:
        ```python
        data = pd.Series([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
        IQR(data)
        # 4.5  (Q3=7.75, Q1=3.25)
        ```

    Note:
        - Robust measure of spread (not affected by outliers)
        - Used in outlier detection (values beyond Q1-1.5*IQR or Q3+1.5*IQR)
        - NA/NaN values are automatically removed
    """
    clean_data = clean_series(data)
    Q1 = quantile(clean_data, 0.25)
    Q3 = quantile(clean_data, 0.75)
    return float(Q3 - Q1)


def MAD(data: pd.Series, constant: float = 1.4826) -> float:
    """Return the median absolute deviation (MAD) of the Series.

    Args:
        data: Input data series
        constant: Scaling constant (default 1.4826 matches R's mad() for normal distribution)

    Note:
        R uses constant=1.4826 by default to make MAD consistent with standard deviation
        for normally distributed data. Set constant=1 for raw MAD without scaling.
    """
    clean_data = clean_series(data)
    median_value = clean_data.median()
    mad = (clean_data - median_value).abs().median() * constant
    return float(mad)


def coef_var(data: pd.Series) -> float:
    """Return the coefficient of variation (CV) of the Series.

    The CV is the ratio of standard deviation to mean, expressed as a decimal.
    It measures relative variability and allows comparison of variability
    between datasets with different units or scales.

    Args:
        data (pd.Series): Input data series

    Returns:
        float: Coefficient of variation (sd / mean)
            Returns NaN if mean is zero

    Example:
        ```python
        data = pd.Series([10, 12, 14, 16, 18])
        coef_var(data)
        # 0.2357  (23.57% relative variability)
        ```

    Note:
        - Dimensionless measure (no units)
        - Useful for comparing variability of datasets with different scales
        - CV < 0.1: Low variability
        - CV > 1.0: High variability (sd exceeds mean)
        - Multiply by 100 for percentage form
    """
    clean_data = clean_series(data)
    mean_value = clean_data.mean()
    std_dev = clean_data.std()
    if mean_value == 0:
        return float("nan")
    cv = std_dev / mean_value
    return float(cv)


def summary(data: pd.Series) -> pd.Series:
    """Return a comprehensive summary of statistics for the Series (like R's summary()).

    Provides a complete statistical overview including location, spread, shape,
    and distributional characteristics.

    Args:
        data (pd.Series): Input data series

    Returns:
        pd.Series: Series containing 14 summary statistics:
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

    Example:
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

    Note:
        More comprehensive than R's summary() which only shows min, Q1, median, mean, Q3, max.
    """
    clean_data = clean_series(data)
    summary_stats = {
        "min": clean_data.min(),
        "Q1": quantile(clean_data, 0.25),
        "median": clean_data.median(),
        "mean": clean_data.mean(),
        "Q3": quantile(clean_data, 0.75),
        "max": clean_data.max(),
        "std": clean_data.std(),
        "var": clean_data.var(),
        "IQR": IQR(clean_data),
        "MAD": MAD(clean_data),
        "skew": skew(clean_data),
        "kurt": kurt(clean_data),
        "CoefVar": coef_var(clean_data),
        "count": clean_data.count(),
    }
    return pd.Series(summary_stats)


def scale(data: pd.Series) -> Tuple[pd.Series, float, float]:
    """Return a standardized Series (z-scores) with mean and standard deviation (like R's scale()).

    Standardization transforms data to have mean=0 and standard deviation=1.
    This is useful for comparing variables on different scales.

    Args:
        data (pd.Series): Input data series

    Returns:
        Tuple[pd.Series, float, float]: (standardized_data, mean, std_dev)
            - standardized_data: Z-scores (mean=0, sd=1)
            - mean: Original mean (for back-transformation)
            - std_dev: Original standard deviation (for back-transformation)

    Example:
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

    Note:
        - Formula: z = (x - mean) / sd
        - Useful for comparing variables with different units
        - Required for many statistical tests and machine learning algorithms
        - Back-transform: x = z * sd + mean
    """
    clean_data = clean_series(data)
    mean_value = clean_data.mean()
    std_dev = clean_data.std()
    standardized = (clean_data - mean_value) / std_dev
    return standardized, float(mean_value), float(std_dev)


def skew(data: pd.Series, method: int = 3) -> float:
    """Return the skewness of the Series (DescTools::Skew formula).

    Args:
        data: Input data series
        method: Calculation method (default 3, matches DescTools default)
                1: g_1 = m_3 / m_2^(3/2) (Stata, textbooks)
                2: G_1 = g_1 * sqrt(n(n-1)) / (n-2) (SAS, SPSS)
                3: b_1 = g_1 * ((n-1)/n)^(3/2) (MINITAB, BMDP, DescTools default)
    """
    clean_data = clean_series(data)
    n = len(clean_data)
    mean_value = clean_data.mean()

    deviations = clean_data - mean_value
    m2 = (deviations**2).sum() / n
    m3 = (deviations**3).sum() / n

    # Method 1: g_1
    g1 = m3 / (m2**1.5)

    if method == 1:
        return float(g1)
    elif method == 2:
        # G_1 = g_1 * sqrt(n(n-1)) / (n-2)
        G1 = g1 * np.sqrt(n * (n - 1)) / (n - 2)
        return float(G1)
    elif method == 3:
        # b_1 = g_1 * ((n-1)/n)^(3/2)
        b1 = g1 * (((n - 1) / n) ** 1.5)
        return float(b1)
    else:
        raise ValueError("method must be 1, 2, or 3")


def kurt(data: pd.Series, method: int = 3) -> float:
    """Return the excess kurtosis of the Series (DescTools::Kurt formula).

    Args:
        data: Input data series
        method: Calculation method (default 3, matches DescTools default)
                1: g_2 = m_4 / m_2^2 - 3 (Stata, textbooks)
                2: G_2 = ((n+1) g_2 + 6) * (n-1) / ((n-2)(n-3)) (SAS, SPSS)
                3: b_2 = (g_2 + 3) * (1 - 1/n)^2 - 3 (MINITAB, BMDP, DescTools default)
    """
    clean_data = clean_series(data)
    n = len(clean_data)
    mean_value = clean_data.mean()

    deviations = clean_data - mean_value
    m2 = (deviations**2).sum() / n
    m4 = (deviations**4).sum() / n

    # Method 1: g_2
    g2 = m4 / (m2**2) - 3

    if method == 1:
        return float(g2)
    elif method == 2:
        # G_2 = ((n+1) g_2 + 6) * (n-1) / ((n-2)(n-3))
        G2 = ((n + 1) * g2 + 6) * (n - 1) / ((n - 2) * (n - 3))
        return float(G2)
    elif method == 3:
        # b_2 = (g_2 + 3) * (1 - 1/n)^2 - 3
        b2 = (g2 + 3) * ((1 - 1 / n) ** 2) - 3
        return float(b2)
    else:
        raise ValueError("method must be 1, 2, or 3")


def modus(data: pd.Series) -> str | pd.Series:
    """Return the mode(s) of the Series - the most frequently occurring value(s).

    Args:
        data (pd.Series): Input data series (can be numeric or categorical)

    Returns:
        Single value or pd.Series:
            - If one mode: Returns that value
            - If multiple modes (multimodal): Returns Series of all modes

    Example:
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

    Note:
        - Unlike mean/median, mode works with both numeric and categorical data
        - If all values occur with same frequency, all are considered modes
        - NA/NaN values are ignored
    """
    clean_data = clean_series(data)
    mode_series = clean_data.mode()
    if len(mode_series) == 1:
        return mode_series.iloc[0]
    return mode_series


def HuberM(
    data: pd.Series, c: float = 1.345, tol: float = 1e-06, max_iter: int = 100
) -> float:
    """
    Return Huber's M-estimator of location (iterative).
    Matches R's DescTools::HuberM or MASS::huber.

    Args:
        data: Input data
        c: Tuning constant (1.345 usually)
        tol: Convergence tolerance
        max_iter: Maximum iterations
    """
    clean_data = data.dropna()
    median_val = clean_data.median()
    mad = (clean_data - median_val).abs().median()
    if mad == 0:
        return float(median_val)
    scale = mad * 1.4826
    mu = median_val
    for _ in range(max_iter):
        u = (clean_data - mu) / scale
        w = np.where(np.abs(u) <= c, 1.0, c / np.abs(u))
        new_mu = np.average(clean_data, weights=w)
        if abs(new_mu - mu) < tol:
            return float(new_mu)
        mu = new_mu
    return float(mu)


def sum_location(data: pd.Series) -> pd.Series:
    """Summary for location statistic"""
    clean_data = clean_series(data)
    summary_stats = {
        "min": clean_data.min(),
        "Q1": quantile(clean_data, 0.25),
        "median": clean_data.median(),
        "mean": clean_data.mean(),
        "Q3": quantile(clean_data, 0.75),
        "max": clean_data.max(),
    }
    return pd.Series(summary_stats)


def sum_variability(data: pd.Series) -> pd.Series:
    """Summary for variability statistic"""
    clean_data = clean_series(data)
    summary_stats = {
        "std": clean_data.std(),
        "var": clean_data.var(),
        "IQR": IQR(clean_data),
        "MAD": MAD(clean_data),
        "CoefVar": coef_var(clean_data),
    }
    return pd.Series(summary_stats)


def sum_shape(data: pd.Series) -> pd.Series:
    """Summary for shape statistic"""
    clean_data = clean_series(data)
    summary_stats = {
        "skew": skew(clean_data),
        "kurt": kurt(clean_data),
    }
    return pd.Series(summary_stats)


def cov(x: pd.Series, y: pd.Series, use: str = "everything") -> float:
    """Calculate covariance between two variables (like R's cov()).

    Args:
        x (pd.Series): First variable
        y (pd.Series): Second variable
        use (str, optional): How to handle missing values. Default: "everything"
            - "everything": Return NaN if any NA values
            - "complete.obs": Use only complete pairs (remove NA)
            - "pairwise.complete.obs": Same as complete.obs for single pair

    Returns:
        float: Covariance value

    Example:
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
    """
    if use == "complete.obs" or use == "pairwise.complete.obs":
        # Create DataFrame and drop rows with any NA
        df = pd.DataFrame({"x": x, "y": y})
        df = df.dropna()
        if len(df) < 2:
            return float("nan")
        return float(df["x"].cov(df["y"]))
    else:  # "everything"
        # Return NaN if any NA values
        if x.isna().any() or y.isna().any():
            return float("nan")
        return float(x.cov(y))


def cor(
    x: pd.Series, y: pd.Series, use: str = "everything", method: str = "pearson"
) -> float:
    """Calculate correlation between two variables (like R's cor()).

    Args:
        x (pd.Series): First variable
        y (pd.Series): Second variable
        use (str, optional): How to handle missing values. Default: "everything"
            - "everything": Return NaN if any NA values
            - "complete.obs": Use only complete pairs (remove NA)
            - "pairwise.complete.obs": Same as complete.obs for single pair
        method (str, optional): Correlation method. Default: "pearson"
            - "pearson": Pearson correlation coefficient
            - "spearman": Spearman rank correlation
            - "kendall": Kendall tau correlation

    Returns:
        float: Correlation coefficient (-1 to 1)

    Example:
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

    Note:
        Pearson correlation measures linear relationship.
        Spearman/Kendall measure monotonic relationship.
    """
    if use == "complete.obs" or use == "pairwise.complete.obs":
        # Create DataFrame and drop rows with any NA
        df = pd.DataFrame({"x": x, "y": y})
        df = df.dropna()
        if len(df) < 2:
            return float("nan")
        # Check for constant series (zero variance) - correlation undefined
        if df["x"].std() == 0 or df["y"].std() == 0:
            return float("nan")
        return float(df["x"].corr(df["y"], method=method))
    else:  # "everything"
        # Return NaN if any NA values
        if x.isna().any() or y.isna().any():
            return float("nan")
        # Check for constant series (zero variance) - correlation undefined
        if x.std() == 0 or y.std() == 0:
            return float("nan")
        return float(x.corr(y, method=method))


def trimmed_mean(data: pd.Series, trim: float = 0.0) -> float:
    """
    Calculate the trimmed mean of the Series.

    Args:
        data: Input Series
        trim: Fraction (0 to 0.5) of observations to be trimmed from each end
              before the mean is computed. trim=0.1 removes 10% from each end.

    Returns:
        Trimmed mean value

    Example:
        ```python
        s = pd.Series([1, 2, 3, 4, 5, 100])
        trimmed_mean(s, trim=0.1)  # Removes lowest and highest 10%
        ```
    """
    clean_data = clean_series(data)

    if trim < 0 or trim >= 0.5:
        raise ValueError("trim must be between 0 and 0.5")

    if trim == 0:
        return float(clean_data.mean())

    # Calculate number of observations to trim from each end
    n = len(clean_data)
    n_trim = int(n * trim)

    # Sort and trim
    sorted_data = clean_data.sort_values()
    trimmed_data = sorted_data.iloc[n_trim : (n - n_trim)]

    return float(trimmed_data.mean())


def bowley(data: pd.Series, alpha: float = 0.25) -> float:
    """
    Calculate Bowley's quantile skewness measure based on the interquartile range.

    This is a robust measure of skewness that uses quantiles instead of moments,
    making it less sensitive to outliers than the classical skewness measure.

    Args:
        data: Input Series
        alpha: Lower quantile of the range to be regarded (default 0.25 for quartiles)
               The function uses quantiles at alpha, 0.5, and (1-alpha)

    Returns:
        Bowley's quantile skewness coefficient
        - Value near 0 indicates symmetry
        - Positive value indicates right skewness
        - Negative value indicates left skewness

    Formula:
        (Q3 + Q1 - 2*Q2) / (Q3 - Q1)
        where Q1, Q2, Q3 are quantiles at alpha, 0.5, and (1-alpha)

    Example:
        ```python
        s = pd.Series([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
        bowley(s)  # Should be close to 0 for symmetric data
        bowley(s, alpha=0.125)  # Use octiles instead of quartiles
        ```
    """
    clean_data = clean_series(data)

    if alpha <= 0 or alpha >= 0.5:
        raise ValueError("alpha must be between 0 and 0.5")

    # Calculate quantiles
    q1 = clean_data.quantile(alpha)
    q2 = clean_data.quantile(0.5)  # median
    q3 = clean_data.quantile(1 - alpha)

    # Bowley's formula
    denominator = q3 - q1
    if denominator == 0:
        return 0.0

    return float((q3 + q1 - 2 * q2) / denominator)


def moors(data: pd.Series) -> float:
    """
    Calculate Moors' octile kurtosis coefficient.

    This is a robust measure of kurtosis that uses octiles instead of moments,
    making it less sensitive to outliers than the classical kurtosis measure.

    Args:
        data: Input Series

    Returns:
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

    Example:
        ```python
        s = pd.Series([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
        moors(s)
        ```
    """
    clean_data = clean_series(data)

    # Calculate octiles (i/8 quantiles)
    e1 = clean_data.quantile(1 / 8)
    e2 = clean_data.quantile(2 / 8)
    e3 = clean_data.quantile(3 / 8)
    e5 = clean_data.quantile(5 / 8)
    e6 = clean_data.quantile(6 / 8)
    e7 = clean_data.quantile(7 / 8)

    # Moors' formula
    denominator = e6 - e2
    if denominator == 0:
        return float("nan")

    return float(((e7 - e5) + (e3 - e1)) / denominator)


def outliers(
    data: pd.Series,
    method: Literal["IQR", "STD", "VAL"] = "IQR",
    factor: float | None = None,
    threshold: float | Tuple[float, float] | None = None,
    bounds: bool = False,
) -> Tuple[pd.Series, pd.Series, float, float] | Tuple[pd.Series, pd.Series]:
    """
    Identify outliers in the Series using specified method.

    Args:
        data: Input Series
        method: Method to identify outliers ("IQR" or "STD")
            - "IQR": Uses interquartile range (IQR) method
            - "STD": Uses standard deviation (SD) method
            - "VAL": Uses parameter threshold value to cut off outliers
        factor: Multiplier for threshold (default: 1.5 for IQR, 3 for STD)
        threshold: Cut off value for VAL method. Can be:
            - float: upper bound only (values > threshold are outliers)
            - tuple (lower, upper): values outside range are outliers
        bounds: Switch to return Upper and Lower bounds

    Returns:
            Typle of (CleanData, Outliers)

            if bounds:
                Tuple of (CleanData, Outliers, UpperBound, LowerBound)


    Example:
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

    """
    clean_data = clean_series(data)

    # Set default factor based on method
    if factor is None:
        factor = 1.5 if method == "IQR" else 3

    if method == "VAL" and not threshold:
        raise ValueError("In Value mode threshold cannot be empty!")

    if method == "IQR":
        Q1 = quantile(clean_data, 0.25)
        Q3 = quantile(clean_data, 0.75)
        IQR_value = IQR(clean_data)
        lower_bound = Q1 - factor * IQR_value
        upper_bound = Q3 + factor * IQR_value
    elif method == "STD":
        mean_value = mean(clean_data)
        std_dev = sd(clean_data)
        lower_bound = mean_value - factor * std_dev
        upper_bound = mean_value + factor * std_dev
    elif method == "VAL":
        if isinstance(threshold, tuple):
            lower_bound, upper_bound = threshold
        else:
            lower_bound = float("-inf")
            upper_bound = threshold
    else:
        raise ValueError("Invalid method. Choose 'IQR', 'STD', or 'VAL'.")

    outlier_mask = (clean_data < lower_bound) | (clean_data > upper_bound)
    outlier_values = clean_data[outlier_mask]
    non_outlier_values = clean_data[~outlier_mask]

    if bounds:
        return (
            non_outlier_values,
            outlier_values,
            float(upper_bound),
            float(lower_bound),
        )

    return non_outlier_values, outlier_values


def descdist(
    data: pd.Series,
    discrete: bool = False,
    boot: int | None = None,
    method: Literal["unbiased", "sample"] = "unbiased",
    graph: bool = True,
    obs_col: str = "red",
    obs_pch: str = "o",
    boot_col: str = "orange",
    ax=None
) -> dict:
    """Description of an empirical distribution for non-censored data.
    
    Computes descriptive parameters of an empirical distribution and optionally
    provides a Cullen-Frey skewness-kurtosis plot. This is a Python implementation
    of R's fitdistrplus::descdist function.
    
    Args:
        data: A numeric Series or array-like object
        discrete: If True, the distribution is considered discrete (shows Poisson, negative binomial)
                 If False (default), shows continuous distributions (uniform, normal, logistic, 
                 lognormal, beta, gamma)
        boot: If not None, bootstrap samples are plotted. Must be >= 10.
              Plots 'boot' values of skewness and kurtosis from bootstrap samples.
        method: "unbiased" (default) for unbiased estimated values of statistics,
                or "sample" for sample values
        graph: If True (default), creates the skewness-kurtosis plot
        obs_col: Color for the observed point on the plot (default: "red")
        obs_pch: Marker style for the observed point (default: "o")
        boot_col: Color for bootstrap points on the plot (default: "orange")
        ax: Matplotlib axes object. If None and graph=True, creates new figure.
    
    Returns:
        Dictionary with keys:
        - min: minimum value
        - max: maximum value
        - median: median value
        - mean: mean value
        - sd: standard deviation (sample or unbiased)
        - skewness: skewness (sample or unbiased)
        - kurtosis: kurtosis (sample or unbiased)
        - method: the method used ("unbiased" or "sample")
    
    References:
        Cullen AC and Frey HC (1999), Probabilistic techniques in exposure assessment.
        Plenum Press, USA, pp. 81-159.
        
        Delignette-Muller ML and Dutang C (2015), fitdistrplus: An R Package for 
        Fitting Distributions. Journal of Statistical Software, 64(4), 1-34.
    
    Example:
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
    """
    from scipy.stats import beta as beta_dist
    
    # Clean data
    clean_data = clean_series(data)
    n = len(clean_data)
    
    if boot is not None and boot < 10:
        raise ValueError("boot must be at least 10 if specified")
    
    # Calculate descriptive statistics
    data_min = float(clean_data.min())
    data_max = float(clean_data.max())
    data_median = float(clean_data.median())
    data_mean = float(clean_data.mean())
    
    # Calculate SD, skewness, kurtosis based on method
    if method == "unbiased":
        # Unbiased estimators
        data_sd = float(clean_data.std(ddof=1))  # Sample SD (n-1)
        data_skew = float(clean_data.skew())  # Pandas uses unbiased by default
        data_kurt = float(clean_data.kurtosis())  # Pandas uses excess kurtosis
        # Convert to Pearson's kurtosis (add 3)
        data_kurt += 3
    else:  # method == "sample"
        # Sample estimators
        data_sd = float(np.std(clean_data, ddof=0))  # Population SD
        # Sample skewness and kurtosis
        m2 = np.mean((clean_data - data_mean) ** 2)
        m3 = np.mean((clean_data - data_mean) ** 3)
        m4 = np.mean((clean_data - data_mean) ** 4)
        data_skew = m3 / (m2 ** 1.5) if m2 > 0 else 0
        data_kurt = m4 / (m2 ** 2) if m2 > 0 else 3
    
    # Print results
    print(f"summary statistics")
    print(f"------")
    print(f"min:  {data_min:.6g}        max:  {data_max:.6g}")
    print(f"median:  {data_median:.6g}")
    print(f"mean:  {data_mean:.6g}")
    print(f"estimated sd:  {data_sd:.6g}")
    print(f"estimated skewness:  {data_skew:.6g}")
    print(f"estimated kurtosis:  {data_kurt:.6g}")
    
    # Create plot if requested
    if graph:
        import matplotlib.pyplot as plt
        
        if ax is None:
            fig, ax = plt.subplots(figsize=(10, 7))
        
        # Bootstrap if requested
        if boot is not None:
            boot_skews = []
            boot_kurts = []
            
            for _ in range(boot):
                boot_sample = np.random.choice(clean_data, size=n, replace=True)
                boot_series = pd.Series(boot_sample)
                
                if method == "unbiased":
                    bs = float(boot_series.skew())
                    bk = float(boot_series.kurtosis()) + 3
                else:
                    bm = boot_series.mean()
                    bm2 = np.mean((boot_series - bm) ** 2)
                    bm3 = np.mean((boot_series - bm) ** 3)
                    bm4 = np.mean((boot_series - bm) ** 4)
                    bs = bm3 / (bm2 ** 1.5) if bm2 > 0 else 0
                    bk = bm4 / (bm2 ** 2) if bm2 > 0 else 3
                
                boot_skews.append(bs)
                boot_kurts.append(bk)
            
            # Plot bootstrap points
            ax.scatter(np.array(boot_skews) ** 2, boot_kurts, 
                      alpha=0.3, s=20, c=boot_col, label='bootstrap', zorder=1)
        
        if discrete:
            # Discrete distributions: Poisson, Negative Binomial, Normal
            # Poisson: skewness = 1/sqrt(lambda), kurtosis = 3 + 1/lambda
            # We'll show a range
            ax.scatter(0, 3, marker='*', s=200, c='black', 
                      label='normal', edgecolors='black', linewidths=1, zorder=5)
            
            # Poisson line
            lambdas = np.logspace(-1, 2, 100)
            pois_skew = 1 / np.sqrt(lambdas)
            pois_kurt = 3 + 1 / lambdas
            ax.plot(pois_skew ** 2, pois_kurt, 'b--', linewidth=1.5, 
                   label='Poisson', zorder=2)
            
            # Negative binomial area
            nb_skews = []
            nb_kurts = []
            for size in np.linspace(0.1, 20, 50):
                for prob in np.linspace(0.1, 0.9, 50):
                    nb_mean = size * (1 - prob) / prob
                    nb_var = size * (1 - prob) / (prob ** 2)
                    nb_skew = (2 - prob) / np.sqrt(size * (1 - prob))
                    nb_kurt = 3 + 6 / size + prob ** 2 / (size * (1 - prob))
                    nb_skews.append(nb_skew ** 2)
                    nb_kurts.append(nb_kurt)
            
            ax.scatter(nb_skews, nb_kurts, alpha=0.1, s=5, c='gray',
                      marker='s', label='negative binomial', zorder=0)
            
        else:
            # Continuous distributions
            # Beta distribution area
            beta_skews = []
            beta_kurts = []
            for a in np.linspace(0.1, 10, 40):
                for b in np.linspace(0.1, 10, 40):
                    beta_mean = a / (a + b)
                    beta_var = (a * b) / ((a + b) ** 2 * (a + b + 1))
                    
                    if beta_var > 0:
                        beta_skew = (2 * (b - a) * np.sqrt(a + b + 1)) / \
                                   ((a + b + 2) * np.sqrt(a * b))
                        beta_kurt = (6 * ((a - b) ** 2 * (a + b + 1) - 
                                         a * b * (a + b + 2))) / \
                                   (a * b * (a + b + 2) * (a + b + 3))
                        beta_kurt += 3  # Convert to Pearson's kurtosis
                        
                        beta_skews.append(beta_skew ** 2)
                        beta_kurts.append(beta_kurt)
            
            ax.scatter(beta_skews, beta_kurts, alpha=0.15, s=5, c='gray',
                      marker='s', label='beta', zorder=0)
            
            # Lognormal line: kurtosis = skewness² + 3
            lognorm_skew_sq = np.linspace(0, 4, 100)
            lognorm_kurt = lognorm_skew_sq + 3
            ax.plot(lognorm_skew_sq, lognorm_kurt, 'c--', linewidth=1.5,
                   label='lognormal', zorder=2)
            ax.fill_between(lognorm_skew_sq, 1, lognorm_kurt, alpha=0.05, color='cyan')
            
            # Gamma line: kurtosis = 3 + 1.5*skewness²
            gamma_skew_sq = np.linspace(0, 4, 100)
            gamma_kurt = 3 + 1.5 * gamma_skew_sq
            ax.plot(gamma_skew_sq, gamma_kurt, 'm--', linewidth=1.5,
                   label='gamma', zorder=2)
            
            # Theoretical points
            # Normal: skewness=0, kurtosis=3
            ax.scatter(0, 3, marker='*', s=200, c='white',
                      label='normal', edgecolors='black', linewidths=1.5, zorder=5)
            # Uniform: skewness=0, kurtosis=1.8
            ax.scatter(0, 1.8, marker='s', s=100, c='white',
                      label='uniform', edgecolors='black', linewidths=1.5, zorder=5)
            # Exponential: skewness²=4, kurtosis=9
            ax.scatter(4, 9, marker='^', s=150, c='white',
                      label='exponential', edgecolors='black', linewidths=1.5, zorder=5)
            # Logistic: skewness=0, kurtosis=4.2
            ax.scatter(0, 4.2, marker='o', s=100, c='white',
                      label='logistic', edgecolors='black', linewidths=1.5, zorder=5)
            
            # Note about Weibull
            ax.text(3.5, 8.5, '(Weibull close to gamma and lognormal)',
                   fontsize=9, style='italic', color='purple')
        
        # Plot observed data point
        marker_map = {'o': 'o', '*': '*', 's': 's', '^': '^', 'd': 'd'}
        marker = marker_map.get(obs_pch, 'o')
        
        ax.scatter(data_skew ** 2, data_kurt, marker=marker, s=200, c=obs_col,
                  label='Empirical\ndata' + ('\nbootstrap' if boot else ''),
                  edgecolors='darkred', linewidths=2, zorder=6)
        
        # Labels and formatting
        ax.set_xlabel('skewness²', fontsize=11)
        ax.set_ylabel('kurtosis', fontsize=11)
        ax.set_title('Cullen and Frey graph', fontsize=13, fontweight='bold')
        ax.set_xlim(-0.5, 4.5)
        ax.set_ylim(1, 10)
        ax.invert_yaxis()  # Invertovat Y osu (10 nahoře, 1 dole) jako v R
        ax.legend(loc='upper right', fontsize=9, title='Theoretical')
        ax.grid(True, alpha=0.2, linestyle='-', linewidth=0.5)
        
        plt.tight_layout()
    
    # Return results dictionary
    return {
        "min": data_min,
        "max": data_max,
        "median": data_median,
        "mean": data_mean,
        "sd": data_sd,
        "skewness": data_skew,
        "kurtosis": data_kurt,
        "method": method
    }


def fit_dist(
    data: pd.Series,
    distributions: list[str] | None = None,
    sort_by: str = "AIC",
) -> pd.DataFrame:
    """Fit multiple distributions to data and compare using AIC/BIC.

    Fits specified distributions to the data using Maximum Likelihood Estimation
    and returns a comparison table sorted by information criterion.

    Args:
        data (pd.Series): Input data to fit distributions to
        distributions (list[str], optional): List of distributions to fit.
            Default: ["norm", "lognorm", "gamma", "expon", "weibull", "logistic"]
            Available: "norm", "lognorm", "gamma", "expon", "weibull", "logistic", "beta", "uniform"
        sort_by (str, optional): Sort results by "AIC" or "BIC". Default: "AIC"

    Returns:
        pd.DataFrame: Table with columns:
            - distribution: Name of distribution
            - AIC: Akaike Information Criterion (lower is better)
            - BIC: Bayesian Information Criterion (lower is better)
            - params: Fitted parameters as dict

    Example:
        ```python
        # Fit default distributions
        results = fit_dist(chol)
        print(results)

        # Fit specific distributions
        results = fit_dist(chol, distributions=["norm", "lognorm", "gamma"])

        # Sort by BIC instead of AIC
        results = fit_dist(chol, sort_by="BIC")
        ```

    Note:
        - Lower AIC/BIC values indicate better fit
        - AIC penalizes model complexity less than BIC
        - Use with plot_qq() to visually verify the best fit

    Reference:
        Similar to R's fitdistrplus::fitdist()
    """
    from scipy import stats

    # Clean data
    clean_data = data.dropna().values
    n = len(clean_data)

    if n < 5:
        raise ValueError("Need at least 5 data points to fit distributions")

    # Default distributions
    if distributions is None:
        distributions = ["norm", "lognorm", "gamma", "expon", "weibull", "logistic"]

    # Distribution mapping with scipy names and parameter counts
    # n_params is the number of FITTED parameters (for AIC/BIC)
    # Distributions with floc=0 have one less fitted parameter
    dist_map = {
        "norm": (stats.norm, "Normální", 2),
        "lognorm": (stats.lognorm, "Lognormální", 2),  # shape, scale (loc=0 fixed)
        "gamma": (stats.gamma, "Gamma", 2),  # shape, scale (loc=0 fixed)
        "expon": (stats.expon, "Exponenciální", 1),  # scale only (loc=0 fixed)
        "weibull": (stats.weibull_min, "Weibull", 2),  # shape, scale (loc=0 fixed)
        "logistic": (stats.logistic, "Logistické", 2),
        "beta": (stats.beta, "Beta", 4),
        "uniform": (stats.uniform, "Uniformní", 2),
    }

    # Distributions that should be fitted with loc=0 (no shift)
    # These are standard 2-parameter versions matching R behavior
    fix_loc_zero = {"lognorm", "gamma", "expon", "weibull"}

    results = []

    for dist_name in distributions:
        if dist_name not in dist_map:
            print(f"Warning: Unknown distribution '{dist_name}', skipping")
            continue

        dist, display_name, n_params = dist_map[dist_name]

        try:
            # Fit distribution
            # Fix loc=0 for distributions where shift doesn't make sense
            if dist_name in fix_loc_zero:
                params = dist.fit(clean_data, floc=0)
            else:
                params = dist.fit(clean_data)

            # Calculate log-likelihood
            log_likelihood = np.sum(dist.logpdf(clean_data, *params))

            # Calculate AIC and BIC
            aic = 2 * n_params - 2 * log_likelihood
            bic = n_params * np.log(n) - 2 * log_likelihood

            # Store parameter names
            param_dict = _get_param_dict(dist_name, params)

            results.append({
                "distribution": display_name,
                "dist_name": dist_name,
                "AIC": round(aic, 2),
                "BIC": round(bic, 2),
                "params": param_dict,
            })

        except Exception as e:
            print(f"Warning: Could not fit {display_name}: {e}")
            continue

    if not results:
        raise ValueError("Could not fit any distribution to the data")

    # Create DataFrame and sort
    df = pd.DataFrame(results)
    df = df.sort_values(sort_by).reset_index(drop=True)

    # Add delta from best (how much worse than best fit)
    best_aic = df["AIC"].min()
    best_bic = df["BIC"].min()
    df["ΔAIC"] = (df["AIC"] - best_aic).round(2)
    df["ΔBIC"] = (df["BIC"] - best_bic).round(2)

    # Reorder columns
    df = df[["distribution", "dist_name", "AIC", "ΔAIC", "BIC", "ΔBIC", "params"]]

    return df


def _get_param_dict(dist_name: str, params: tuple) -> dict:
    """Convert scipy fit params to dict matching q* function parameters.

    Maps scipy.stats.fit() output to parameter names used by kma_pas q* functions.
    """
    if dist_name == "norm":
        # qnorm(p, mean, sd)
        return {"mean": round(params[0], 4), "sd": round(params[1], 4)}
    elif dist_name == "lognorm":
        # scipy: (s, loc, scale) where s=shape, scale=exp(meanlog)
        # qlnorm(p, mean, sd) where mean=meanlog, sd=sdlog
        # mean = log(scale), sd = s (shape)
        s, loc, scale = params
        return {"mean": round(np.log(scale), 4), "sd": round(s, 4)}
    elif dist_name == "gamma":
        # scipy: (a, loc, scale) where a=shape
        # qgamma(p, shape, rate=None, scale=None)
        a, loc, scale = params
        return {"shape": round(a, 4), "scale": round(scale, 4)}
    elif dist_name == "expon":
        # scipy: (loc, scale)
        # qexp(p, rate) where rate = 1/scale
        loc, scale = params
        return {"rate": round(1 / scale, 4)}
    elif dist_name == "weibull":
        # scipy: (c, loc, scale) where c=shape
        # qweibull(p, shape, scale)
        c, loc, scale = params
        return {"shape": round(c, 4), "scale": round(scale, 4)}
    elif dist_name == "logistic":
        # scipy: (loc, scale)
        # qlogis(p, location, scale)
        return {"location": round(params[0], 4), "scale": round(params[1], 4)}
    elif dist_name == "beta":
        # scipy: (a, b, loc, scale)
        # qbeta(p, shape1, shape2)
        a, b, loc, scale = params
        return {"shape1": round(a, 4), "shape2": round(b, 4)}
    elif dist_name == "uniform":
        # scipy: (loc, scale) where min=loc, max=loc+scale
        return {"min": round(params[0], 4), "max": round(params[0] + params[1], 4)}
    else:
        return {"params": [round(p, 4) for p in params]}

