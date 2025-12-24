from typing import List, Literal, Tuple, Optional, Union, Any
import pandas as pd
import numpy as np

"""
Module for mimicking R's table functionalities in Python using pandas.

Functions:
- unique: Get unique elements from a Series.
- table: Create a frequency table (like R's table()).
- prop_table: Create a proportion table (like R's prop.table()).
- cbind: Combine Series as columns (like R's cbind()).
- droplevels: Drop selected levels from a categorical Series. If not selected drop unused levels from all.
- crosstab: Create contingency tables for categorical data.
- pivot: Pivot continuous data by groups for plotting.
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


def crosstab(
    index: Union[pd.Series, list, np.ndarray],
    columns: Optional[Union[pd.Series, list, np.ndarray]] = None,
    margins: bool = False,
    margins_name: str = "All",
    normalize: Union[bool, Literal[0, 1, "all", "index", "columns"]] = False,
    **kwargs: Any,
) -> pd.DataFrame:
    """
    Compute a frequency or contingency table (mimics R's table()).

    Usage:
        crosstab(x)       -> Frequency counts of x
        crosstab(x, y)    -> Contingency table (Rows=x, Cols=y)

    Args:
        index: Data for rows (equivalent to table(row, ...)).
        columns: Data for columns (equivalent to table(..., col)).
                 If None, computes a simple frequency count of 'index'.
        margins: Add row/column subtotals (Default: False).
        margins_name: Name of the row/column that will contain the totals.
        normalize: Divide by sum to get proportions.
                   Values: True (all), 'index' (row), 'columns' (col).
        **kwargs: Additional arguments passed to pd.crosstab.

    Returns:
        pd.DataFrame: The resulting table.
    """

    if columns is None:
        col_name = getattr(index, "name", "count") or "count"
        return pd.crosstab(
            index=index,
            columns=col_name,
            margins=margins,
            margins_name=margins_name,
            normalize=normalize,
            **kwargs,
        )

    return pd.crosstab(
        index=index,
        columns=columns,
        margins=margins,
        margins_name=margins_name,
        normalize=normalize,
        **kwargs,
    )


def pivot(
    data: pd.Series,
    groups: pd.Series,
    dropna: bool = True,
) -> pd.DataFrame:
    """
    Pivot continuous data by categorical groups (for plotting).
    
    This creates a wide-format DataFrame where each column represents
    a group, useful for creating grouped/overlapping plots.
    
    Usage:
        # Create overlapping histograms by gender
        df = pivot(heights, gender)
        plot_histogram(ax, df)
        
        # Create grouped bar chart by category
        df = pivot(sales, region)
        plot_bar(ax, df.columns, df)
    
    Args:
        data: Continuous data values (e.g., heights, salaries, scores)
        groups: Categorical grouping variable (e.g., gender, region)
        dropna: Drop NA values before pivoting (Default: True)
    
    Returns:
        pd.DataFrame: Wide-format DataFrame with groups as columns
        
    Note:
        Groups may have different lengths - shorter groups are padded with NaN.
    
    Examples:
        >>> heights = pd.Series([170, 165, 180, 175, 168, 172])
        >>> gender = pd.Series(['M', 'F', 'M', 'M', 'F', 'F'])
        >>> pivot(heights, gender)
              F      M
        0   165  170.0
        1   168  180.0
        2   172  175.0
    """
    # Ensure inputs are Series
    if not isinstance(data, pd.Series):
        data = pd.Series(data)
    if not isinstance(groups, pd.Series):
        groups = pd.Series(groups)
    
    # Create DataFrame
    df = pd.DataFrame({"value": data, "group": groups})
    
    # Drop NA if requested
    if dropna:
        df = df.dropna()
    
    # Group and pivot to wide format with padding
    grouped_dict = {}
    for name, group in df.groupby("group", observed=True):
        grouped_dict[name] = group["value"].reset_index(drop=True)
    
    # Create DataFrame - pandas will automatically align and pad with NaN
    return pd.DataFrame(grouped_dict)
