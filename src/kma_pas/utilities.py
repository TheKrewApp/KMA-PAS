from typing import List, Tuple
import pandas as pd

"""
Module with utility functions to mimic functionalities from R language.

Functions:
- unique: Get unique elements from a Series.
- table: Create a frequency table (like R's table()).
- prop_table: Create a proportion table (like R's prop.table()).
- cbind: Combine Series as columns (like R's cbind()).
- droplevels: Drop selected levels from a categorical Series. If not selected drop unused levels from all.
- min: Return the minimum value from the Series.
- max: Return the maximum value from the Series.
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


def prop_table(data: pd.Series, percetile: bool = True) -> pd.Series:
    """Create a proportion table (like R's prop.table())."""
    return data.value_counts(normalize=True).sort_index() * (100 if percetile else 1)


def cbind(data: List[Tuple[str, pd.Series]]) -> pd.DataFrame:
    """Combine Series as columns (like R's cbind())."""
    return pd.DataFrame({name: series for name, series in data})


def droplevels(data: pd.Series, categories: List[str]) -> pd.Series:
    """Drop selected levels from a categorical Series. If not selected drop unused levels from all."""

    if not pd.api.types.is_categorical_dtype(data):
        data = data.astype("category")
    if categories:
        data = data.cat.remove_categories(categories)
    else:
        data = data.cat.remove_unused_categories()
    return data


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
