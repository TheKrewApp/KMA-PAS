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
- shapiro_test: Perform Shapiro-Wilk test for normality.
"""


def min(data: pd.Series) -> float:
    """Return the minimum value from the Series."""
    # Convert non-numeric data to numeric, coercing errors to NaN
    if not pd.api.types.is_numeric_dtype(data):
        numeric_data = pd.to_numeric(data, errors="coerce")
        clean_data = pd.Series(numeric_data).dropna()
    else:
        clean_data = data.dropna()
    return float(clean_data.min())


def max(data: pd.Series) -> float:
    """Return the maximum value from the Series."""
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
    """Return the median value from the Series."""
    clean_data = clean_series(data)
    return float(clean_data.median())


def fivenum(data: pd.Series) -> pd.Series:
    """Return Tukey's five-number summary: min, Q1, median, Q3, max."""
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
        >>> data = pd.Series([1, 2, 3, 4, 5, 100])  # 100 is outlier
        >>> mean(data)  # Regular mean
        19.166666666666668
        >>> mean(data, trim=0.1)  # Trim 10% from each end
        3.5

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
    """Return the variance of the Series."""
    clean_data = clean_series(data)
    return float(clean_data.var())


def sd(data: pd.Series) -> float:
    """Return the standard deviation of the Series."""
    clean_data = clean_series(data)
    return float(clean_data.std())


def IQR(data: pd.Series) -> float:
    """Return the interquartile range (IQR) of the Series."""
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
    """Return the coefficient of variation (CV) of the Series."""
    clean_data = clean_series(data)
    mean_value = clean_data.mean()
    std_dev = clean_data.std()
    if mean_value == 0:
        return float("nan")
    cv = std_dev / mean_value
    return float(cv)


def summary(data: pd.Series) -> pd.Series:
    """Return a summary of statistics for the Series."""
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
    """Return a standardized Series (z-scores)."""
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
    """Return the mode(s) of the Series.

    Args:
        data: Input data series

    Returns:
        Mode value. If multiple modes exist, returns all modes as a Series.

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
        >>> x = pd.Series([1, 2, 3, 4, 5])
        >>> y = pd.Series([2, 4, 5, 4, 5])
        >>> cov(x, y)
        1.5

        >>> # With missing values
        >>> x = pd.Series([1, 2, np.nan, 4, 5])
        >>> y = pd.Series([2, 4, 5, 4, 5])
        >>> cov(x, y, use="complete.obs")  # Removes NA pairs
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
        >>> x = pd.Series([1, 2, 3, 4, 5])
        >>> y = pd.Series([2, 4, 6, 8, 10])
        >>> cor(x, y)
        1.0  # Perfect positive correlation

        >>> # With missing values
        >>> x = pd.Series([1, 2, np.nan, 4, 5])
        >>> y = pd.Series([2, 4, 5, 4, 5])
        >>> cor(x, y, use="complete.obs")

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
        return float(df["x"].corr(df["y"], method=method))
    else:  # "everything"
        # Return NaN if any NA values
        if x.isna().any() or y.isna().any():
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
        >>> s = pd.Series([1, 2, 3, 4, 5, 100])
        >>> trimmed_mean(s, trim=0.1)  # Removes lowest and highest 10%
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
    trimmed_data = sorted_data.iloc[n_trim:(n - n_trim)]
    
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
        >>> s = pd.Series([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
        >>> bowley(s)  # Should be close to 0 for symmetric data
        >>> bowley(s, alpha=0.125)  # Use octiles instead of quartiles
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


def shapiro_test(data: pd.Series) -> Tuple[float, float]:
    """
    Perform Shapiro-Wilk test for normality.
    
    The Shapiro-Wilk test tests the null hypothesis that the data was drawn
    from a normal distribution.
    
    Args:
        data: Input Series (sample size should be between 3 and 5000)
    
    Returns:
        Tuple of (statistic, p_value)
        - statistic: W statistic (closer to 1 indicates more normal)
        - p_value: p-value for the hypothesis test
                   If p < 0.05, reject null hypothesis (data not normal)
                   If p >= 0.05, fail to reject (data could be normal)
    
    Example:
        >>> s = pd.Series(np.random.normal(0, 1, 100))
        >>> stat, p = shapiro_test(s)
        >>> if p < 0.05:
        ...     print("Data is not normally distributed")
        ... else:
        ...     print("Data could be normally distributed")
    
    Note:
        - For small samples (n < 50), the test may lack power
        - For large samples (n > 5000), even small deviations from normality
          may lead to rejection of the null hypothesis
    """
    clean_data = clean_series(data)
    
    if len(clean_data) < 3:
        raise ValueError("Sample size must be at least 3")
    
    if len(clean_data) > 5000:
        import warnings
        warnings.warn(
            "Sample size is large (>5000). Test may be too sensitive to minor deviations.",
            UserWarning
        )
    
    # Perform Shapiro-Wilk test
    statistic, p_value = stats.shapiro(clean_data)
    
    return float(statistic), float(p_value)
