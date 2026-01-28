import pandas as pd
import numpy as np
from typing import List

from kma_pas.table import cbind, prop_table, table
from kma_pas.utilities import hist

"""
Module to analyze the frequency of elements in a list.

functions:
- freq_abs: Calculate absolute frequency of elements.
- freq_rel: Calculate relative frequency of elements.
- freq_cum_abs: Calculate cumulative absolute frequency of elements.
- freq_cum_rel: Calculate cumulative relative frequency of elements.
- freq_dist: Generate a frequency distribution table.
- freq_dist_grouped: Generate a frequency distribution table with grouping.
"""


def freq_abs(data: pd.Series) -> pd.Series:
    """Calculate absolute frequency (count) of each unique value.

    Args:
        data (pd.Series): Input data series

    Returns:
        pd.Series: Frequency table with unique values as index and counts as values

    Example:
        ```python
        data = pd.Series(['A', 'B', 'A', 'C', 'B', 'A'])
        freq_abs(data)
        # A    3
        # B    2
        # C    1
        ```
    """
    return table(data)


def freq_rel(data: pd.Series, decimal: int = 2, percentile: bool = True) -> pd.Series:
    """Calculate relative frequency (proportion or percentage) of each unique value.

    Args:
        data (pd.Series): Input data series
        decimal (int, optional): Number of decimal places for rounding. Default: 2
        percentile (bool, optional): If True, returns percentages (0-100);
            if False, returns proportions (0-1). Default: True

    Returns:
        pd.Series: Relative frequency table with unique values as index

    Example:
        ```python
        data = pd.Series(['A', 'B', 'A', 'C', 'B', 'A'])
        freq_rel(data, percentile=True)
        # A    50.0
        # B    33.33
        # C    16.67
        ```

        ```python
        freq_rel(data, percentile=False)
        # A    0.50
        # B    0.33
        # C    0.17
        ```
    """
    rc = table(data) / table(data).sum()
    if percentile:
        rc = rc * 100
    if decimal is not None:
        rc = rc.round(decimal)
    return rc


def freq_cum_abs(data: pd.Series) -> pd.Series:
    """Calculate cumulative absolute frequency (running total of counts).

    Args:
        data (pd.Series): Input data series

    Returns:
        pd.Series: Cumulative frequency table with running totals

    Example:
        ```python
        data = pd.Series(['A', 'B', 'A', 'C', 'B', 'A'])
        freq_cum_abs(data)
        # A    3
        # B    5
        # C    6
        ```

    Note:
        The last value equals the total number of observations.
    """
    return table(data).cumsum()


def freq_cum_rel(
    data: pd.Series, decimal: int = 2, percentile: bool = True
) -> pd.Series:
    """Calculate cumulative relative frequency (running total of proportions/percentages).

    Args:
        data (pd.Series): Input data series
        decimal (int, optional): Number of decimal places for rounding. Default: 2
        percentile (bool, optional): If True, returns percentages (0-100);
            if False, returns proportions (0-1). Default: True

    Returns:
        pd.Series: Cumulative relative frequency table

    Example:
        ```python
        data = pd.Series(['A', 'B', 'A', 'C', 'B', 'A'])
        freq_cum_rel(data, percentile=True)
        # A    50.0
        # B    83.33
        # C   100.0
        ```

    Note:
        The last value is always 1.0 (100%) representing the entire dataset.
    """
    rel_freq = freq_rel(data, decimal=decimal, percentile=percentile)
    return rel_freq.cumsum()


def freq_dist(
    data: pd.Series,
    labels: List[str] = ["n(i)", "N(i)", "f(i)", "F(i)"],
    decimal: int | None = None,
    percentile=False,
) -> pd.DataFrame:
    """Generate a complete frequency distribution table with all frequency types.

    Creates a comprehensive frequency table with absolute frequencies, cumulative
    absolute frequencies, relative frequencies, and cumulative relative frequencies.

    Args:
        data (pd.Series): Input data series
        labels (List[str], optional): Column names for the output table. Default:
            - "n(i)": Absolute frequency
            - "N(i)": Cumulative absolute frequency
            - "f(i)": Relative frequency
            - "F(i)": Cumulative relative frequency
        decimal (int, optional): Number of decimal places for relative frequencies.
            If None, uses full precision. Default: None
        percentile (bool, optional): If True, shows relative frequencies as percentages;
            if False, as proportions. Default: False

    Returns:
        pd.DataFrame: Frequency distribution table with 4 columns

    Example:
        ```python
        data = pd.Series(['A', 'B', 'A', 'C', 'B', 'A'])
        freq_dist(data, percentile=True, decimal=2)
        #    n(i)  N(i)   f(i)   F(i)
        # A     3     3  50.00  50.00
        # B     2     5  33.33  83.33
        # C     1     6  16.67 100.00
        ```
    """

    ac = table(data)
    kac = ac.cumsum()
    rc = prop_table(data, decimal=decimal, percentile=percentile)
    krc = rc.cumsum()

    freq_table = cbind(
        [
            (labels[0], ac),
            (labels[1], kac),
            (labels[2], rc),
            (labels[3], krc),
        ]
    )

    return freq_table


def freq_dist_grouped(
    data: pd.Series,
    labels: List[str] = ["n(i)", "N(i)", "f(i)", "F(i)"],
    decimal: int | None = None,
    percentile=False,
) -> pd.DataFrame:
    """Generate a frequency distribution table for continuous data using bins/intervals.

    Automatically groups continuous data into bins using histogram algorithm,
    then creates a frequency distribution table for the binned data.

    Args:
        data (pd.Series): Input data series (continuous values)
        labels (List[str], optional): Column names for the output table. Default:
            - "n(i)": Absolute frequency per bin
            - "N(i)": Cumulative absolute frequency
            - "f(i)": Relative frequency per bin
            - "F(i)": Cumulative relative frequency
        decimal (int, optional): Number of decimal places for relative frequencies.
            If None, uses full precision. Default: None
        percentile (bool, optional): If True, shows relative frequencies as percentages;
            if False, as proportions. Default: False

    Returns:
        pd.DataFrame: Frequency distribution table with bins as row labels

    Example:
        ```python
        data = pd.Series([23, 45, 67, 34, 56, 78, 89, 12, 34, 56])
        freq_dist_grouped(data, percentile=True, decimal=1)
        #              n(i)  N(i)  f(i)   F(i)
        # (10, 30]        1     1  10.0   10.0
        # (30, 50]        3     4  30.0   40.0
        # (50, 70]        4     8  40.0   80.0
        # (70, 90]        2    10  20.0  100.0
        ```

    Note:
        Bins are created using histogram algorithm (Sturges' formula by default).
        Bin labels show intervals in format (lower, upper].
    """

    hist_data = hist(data)

    # Remove NaN row (last row)
    hist_clean = hist_data.dropna()

    counts = hist_clean['counts'].values
    breaks = hist_data['breaks'].values  # All edges including last

    # Create bin labels using consecutive breaks
    created_bins = []
    for i in range(len(counts)):
        created_bins.append(f"({breaks[i]}, {breaks[i+1]}]")

    ac = pd.Series(counts, index=created_bins)
    kac = ac.cumsum()
    rc = ac / ac.sum()
    krc = rc.cumsum()

    if percentile:
        rc = (rc * 100).round(decimal) if decimal is not None else rc * 100
        krc = (krc * 100).round(decimal) if decimal is not None else krc * 100

    if decimal is not None:
        rc = rc.round(decimal)
        krc = krc.round(decimal)

    freq_table = cbind(
        [
            (labels[0], ac),
            (labels[1], kac),
            (labels[2], rc),
            (labels[3], krc),
        ]
    )

    return freq_table
