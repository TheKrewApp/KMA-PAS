from typing import List, Tuple, Literal, Union, Optional
import pandas as pd
import numpy as np

from kma_pas.internal import clean_series

"""
Module with utility functions to mimic functionalities from R language.

Functions:
- min: Return the minimum value from the Series.
- max: Return the maximum value from the Series.
- histogram: Generate histogram data.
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
- factor: Mimics R's factor() function.
- sort: Sort the Series.
- poly_data: Generate frequency polygon data.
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


def _pretty_breaks(data: pd.Series, breaks: int = 6) -> np.ndarray:
    """Create pretty bin edges like R's hist() default.

    Creates approximately 'breaks' number of bins with nice round step sizes.
    Extends range slightly to include all data with round boundaries.

    Args:
        data: Input data series
        breaks: Suggested number of bins/subsections
    """
    data_clean = data.dropna()

    data_min = data_clean.min()
    data_max = data_clean.max()

    # Calculate the range
    range_size = data_max - data_min

    # If range is 0, return simple breaks
    if range_size == 0:
        return np.array([data_min - 0.5, data_min + 0.5])

    # Calculate target step size to get approximately 'breaks' bins
    target_step = range_size / breaks

    # Find the magnitude (power of 10)
    magnitude = 10 ** np.floor(np.log10(target_step))

    # Normalize to range [1, 10)
    normalized = target_step / magnitude

    # Round to nice number - now including 2.5 and expanded options
    if normalized <= 1.5:
        nice_step = 1 * magnitude
    elif normalized <= 2.25:
        nice_step = 2 * magnitude
    elif normalized <= 3.75:
        nice_step = 2.5 * magnitude  # Added 2.5 for cases like 25
    elif normalized <= 7.5:
        nice_step = 5 * magnitude
    else:
        nice_step = 10 * magnitude

    # Find nice start and end points that encompass the data
    start = np.floor(data_min / nice_step) * nice_step
    end = np.ceil(data_max / nice_step) * nice_step

    # Generate breaks
    breaks_array = np.arange(start, end + nice_step / 2, nice_step)

    return breaks_array


def hist(
    data: pd.Series,
    breaks: int = 6,
    break_type: str = "pretty",
    dropna: bool = True,
    right: bool = True,
) -> Tuple[np.ndarray, np.ndarray]:
    """Generate histogram data.

    Args:
        data: Input data series
        breaks: Number of bins/subsections (default 6)
        break_type: Binning method - "auto", "sturges", "fd", "doane", "scott", "rice", "sqrt", "uniform", "pretty" (default "pretty")
        dropna: Whether to drop NA values
        right: If True, bins are right-closed (a, b] like R. If False, left-closed [a, b)
    """
    allowed_break_types = [
        "auto",
        "sturges",
        "fd",
        "doane",
        "scott",
        "rice",
        "sqrt",
        "uniform",
        "pretty",
    ]

    if break_type not in allowed_break_types:
        raise ValueError(
            "break_type must be one of the allowed strings: ["
            + ", ".join(allowed_break_types)
            + "]"
        )

    if dropna:
        data = data.dropna()

    # Get bin edges
    if break_type == "pretty":
        bin_edges = _pretty_breaks(data, breaks=breaks)
    else:
        # For non-pretty types, use the break_type as method but force the number of bins
        _, bin_edges = np.histogram(data, bins=breaks)

    # Use digitize for explicit control over interval sides
    if right:
        # Right-closed: (a, b]
        indices = np.digitize(data, bin_edges, right=True)
        counts = np.bincount(indices, minlength=len(bin_edges) + 1)[1:-1]
    else:
        # Left-closed: [a, b) - NumPy default
        counts, bin_edges = np.histogram(data, bins=bin_edges)

    return counts, bin_edges


def quantile(
    data: pd.Series,
    prob: float | list[float],
    interpolation: Literal[
        "linear", "lower", "higher", "midpoint", "nearest"
    ] = "linear",
) -> float | pd.Series:
    """Calculate quantiles of the Series."""
    clean_data = clean_series(data)
    return clean_data.quantile(q=prob, interpolation=interpolation)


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


def modus(data: pd.Series) -> pd.Series:
    """Return the mode(s) of the Series."""
    clean_data = clean_series(data)
    mode_series = clean_data.mode()
    return mode_series


def factor(
    data: Union[pd.Series, list, np.ndarray],
    labels: List[str],
    levels: Optional[List[Union[int, float, str]]] = None,
    ordered: bool = False,
) -> pd.Series:
    """
    Mimics R's factor() function.

    Args:
        data: The input data (Pandas Series, list, or array).
        labels: The new human-readable labels.
        levels: (Optional) The specific values in 'data' to map.
                If None, unique values in 'data' are sorted and used.
        ordered: (Optional) Whether the categorical data is ordinal.

    Returns:
        pd.Series: A Series with 'category' dtype.
    """
    # Ensure it's a Series
    if not isinstance(data, pd.Series):
        s = pd.Series(data)
    else:
        s = data.copy()

    # R Logic: If levels are missing, find sorted unique values
    if levels is None:
        # We drop NA values for finding levels, just like R
        levels = sorted(s.dropna().unique())

    # Validation: R throws error if lengths differ
    if len(levels) != len(labels):
        raise ValueError(
            f"Length mismatch: {len(levels)} levels found vs {len(labels)} labels provided."
        )

    # Create the mapping dictionary
    mapping = dict(zip(levels, labels))

    # Apply mapping
    new_s = s.map(mapping)

    # Convert to explicit categorical type with specific order
    cat_array = pd.Categorical(new_s, categories=labels, ordered=ordered)
    return pd.Series(cat_array)


def sort(data: pd.Series, ascending: bool = True) -> pd.Series:
    """Sort the Series."""
    clean_data = clean_series(data)
    return clean_data.sort_values(ascending=ascending).reset_index(drop=True)


def poly_data(labels: pd.Series, values: pd.Series) -> pd.DataFrame:
    """Generate frequency polygon data.

    Args:
        labels: Series of x values (bin centers)
        values: Series of y values (frequencies)

    Returns:
        pd.DataFrame: DataFrame with 'x' and 'y' columns for frequency polygon.
    """
    x_min, x_max = min(labels), max(labels)

    bins = list(range(int(x_min), int(x_max) + 1))
    data = pd.Series(None, index=bins, dtype=object)

    for k in values.index:
        data[k] = values[k]

    frame = pd.DataFrame({"labels": data.index, "values": data.values})
    return frame
