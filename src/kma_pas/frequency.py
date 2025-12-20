import pandas as pd
from typing import Dict

"""
Module to analyze the frequency of elements in a list.

functions:
- freq_abs: Calculate absolute frequency of elements.
- freq_rel: Calculate relative frequency of elements.
- freq_cum: Calculate cumulative frequency of elements.
"""


def freq_abs(data: pd.Series) -> Dict[str, int]:
    """Calculate absolute frequency of elements in the list."""
    return data.value_counts().sort_index().to_dict()


def freq_rel(data: pd.Series, round: int = 2) -> Dict[str, float]:
    """Calculate relative frequency of elements in the list."""
    # normalize=True gives fractions (0.5), multiply by 100 for %
    counts = data.value_counts(normalize=True).sort_index() * 100
    return counts.round(round).to_dict()


def freq_cum(data: pd.Series) -> Dict[str, int]:
    """Calculate cumulative frequency of elements in the list."""
    abs_freq = freq_abs(data)
    cum_freq = {}
    cumulative = 0
    for k in sorted(abs_freq.keys()):
        cumulative += abs_freq[k]
        cum_freq[k] = cumulative
    return cum_freq



