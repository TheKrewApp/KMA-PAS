from typing import List, Tuple, Optional
import pandas as pd

"""
Module for mimicking R's table functionalities in Python using pandas.

Functions:
- unique: Get unique elements from a Series.
- table: Create a frequency table (like R's table()).
- prop_table: Create a proportion table (like R's prop.table()).
- cbind: Combine Series as columns (like R's cbind()).
- droplevels: Drop selected levels from a categorical Series. If not selected drop unused levels from all.
"""


def unique(data: pd.Series, dropna: bool = True) -> pd.Series:
    """Return unique elements from the Series."""
    d = data.drop_duplicates().reset_index(drop=True, inplace=False)
    if dropna:
        return d.dropna().reset_index(drop=True, inplace=False)
    return d


def table(data: pd.Series) -> pd.Series:
    """Create a frequency table (like R's table())."""
    return data.value_counts().sort_index()


def prop_table(
    data: pd.Series, percentile: bool = True, decimal: Optional[int] = None
) -> pd.Series:
    """Create a proportion table (like R's prop.table())."""

    result = data.value_counts(normalize=True).sort_index()

    if percentile:
        result = result * 100

    if decimal is not None:
        result = result.round(decimal)
    return result


def cbind(data: List[Tuple[str, pd.Series]]) -> pd.DataFrame:
    """Combine Series as columns (like R's cbind())."""
    return pd.DataFrame({name: series for name, series in data})


def droplevels(data: pd.Series, categories: List[str]) -> pd.Series:
    """Drop selected levels from a categorical Series. If not selected drop unused levels from all."""

    if not isinstance(data.dtype, pd.CategoricalDtype):
        data = data.astype("category")
    if categories:
        data = data.cat.remove_categories(categories)
    else:
        data = data.cat.remove_unused_categories()
    return data
