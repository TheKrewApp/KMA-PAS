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
    """Calculate absolute frequency of elements in the list."""
    return table(data)


def freq_rel(data: pd.Series, decimal: int = 2, percentile: bool = True) -> pd.Series:
    """Calculate relative frequency of elements in the list."""
    rc = table(data) / table(data).sum()
    if percentile:
        rc = rc * 100
    if decimal is not None:
        rc = rc.round(decimal)
    return rc


def freq_cum_abs(data: pd.Series) -> pd.Series:
    """Calculate cumulative absolute frequency of elements in the list."""
    return table(data).cumsum()


def freq_cum_rel(
    data: pd.Series, decimal: int = 2, percentile: bool = True
) -> pd.Series:
    """Calculate cumulative relative frequency of elements in the list."""
    rel_freq = freq_rel(data, decimal=decimal, percentile=percentile)
    return rel_freq.cumsum()


def freq_dist(
    data: pd.Series,
    labels: List[str] = ["n(i)", "N(i)", "f(i)", "F(i)"],
    decimal: int | None = None,
    percentile=False,
) -> pd.DataFrame:
    """Generate a frequency distribution table."""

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
    """Generate a frequency distribution table with grouping."""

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
