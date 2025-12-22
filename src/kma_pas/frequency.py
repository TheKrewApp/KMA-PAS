import pandas as pd

"""
Module to analyze the frequency of elements in a list.

functions:
- freq_abs: Calculate absolute frequency of elements.
- freq_rel: Calculate relative frequency of elements.
- freq_cum_abs: Calculate cumulative absolute frequency of elements.
- freq_cum_rel: Calculate cumulative relative frequency of elements.
"""


def freq_abs(data: pd.Series, dropna: bool = False) -> pd.Series:
    """Calculate absolute frequency of elements in the list."""
    return data.value_counts(sort=False, dropna=dropna).sort_index()


def freq_rel(
    data: pd.Series, round: int = 2, percentile: bool = True, dropna: bool = False
) -> pd.Series:
    """Calculate relative frequency of elements in the list."""
    if percentile:
        counts = data.value_counts(normalize=True, dropna=dropna).sort_index() * 100
    else:
        counts = data.value_counts(normalize=True, dropna=dropna).sort_index()
    return counts.round(round)


def freq_cum_abs(data: pd.Series, dropna: bool = False) -> pd.Series:
    """Calculate cumulative absolute frequency of elements in the list."""
    abs_freq = freq_abs(data, dropna=dropna)
    cum_freq = pd.Series(dtype=int)
    cumulative = 0
    for k in abs_freq.keys():
        cumulative += abs_freq[k]
        cum_freq[k] = cumulative
    return cum_freq


def freq_cum_rel(
    data: pd.Series, round: int = 2, percentile: bool = True, dropna: bool = False
) -> pd.Series:
    """Calculate cumulative relative frequency of elements in the list."""
    rel_freq = freq_rel(data, round=round, percentile=percentile, dropna=dropna)
    cum_freq_rel = pd.Series(dtype=float)
    cumulative = 0.0
    for k in rel_freq.keys():
        cumulative += rel_freq[k]
        cum_freq_rel[k] = cumulative
    return cum_freq_rel
