from typing import Tuple, Literal
import pandas as pd
import numpy as np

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


def mean(data: pd.Series) -> float:
    """Return the mean value from the Series."""
    clean_data = clean_series(data)
    return float(clean_data.mean())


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
