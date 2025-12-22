from typing import Sequence, Union
import pandas as pd

"""
Internal utility functions for data cleaning.

Functions:
- clean_series: Remove NaN values from a pandas Series.
"""


def clean_series(data: pd.Series | Sequence[Union[int, float]]) -> pd.Series:
    """Remove NaN values from a pandas Series."""
    if isinstance(data, pd.Series):
        clean_data = data.dropna()
        return clean_data
    else:
        clean_data = [x for x in data if x is not None and pd.notna(x)]
        return pd.Series(clean_data)
