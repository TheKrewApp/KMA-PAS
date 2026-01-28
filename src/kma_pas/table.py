from typing import List, Literal, Tuple, Optional, Union, Any, Callable
import pandas as pd
import numpy as np

"""
Module for mimicking R's table functionalities in Python using pandas.

Functions:
- unique: Get unique elements from a Series.
- table: Create a frequency table (like R's table()).
- prop_table: Create a proportion table (like R's prop.table()).
- addmargins: Add row and column totals (like R's addmargins()).
- cbind: Combine Series as columns (like R's cbind()).
- droplevels: Drop selected levels from a categorical Series. If not selected drop unused levels from all.
- crosstab: Create contingency tables for categorical data.
- pivot: Pivot continuous data by groups for plotting.
- tapply: Apply a function to data grouped by an index (like R's tapply()).
"""


def unique(data: pd.Series, dropna: bool = True) -> pd.Series:
    """Return unique elements from a Series (like R's unique()).

    Args:
        data (pd.Series): Input data series
        dropna (bool, optional): If True, remove NA/NaN values. Default: True

    Returns:
        pd.Series: Series containing only unique values with reset index

    Example:
        ```python
        data = pd.Series(['A', 'B', 'A', 'C', 'B', 'A', None])
        unique(data)
        # 0    A
        # 1    B
        # 2    C
        ```

        ```python
        unique(data, dropna=False)
        # 0    A
        # 1    B
        # 2    C
        # 3    None
        ```
    """
    d = data.drop_duplicates().reset_index(drop=True, inplace=False)
    if dropna:
        return d.dropna().reset_index(drop=True, inplace=False)
    return d


def table(
    data: pd.Series,
    *additional: pd.Series,
) -> Union[pd.Series, pd.DataFrame]:
    """Create a frequency table (like R's table()).
    
    Args:
        data (pd.Series): First variable for the table
        *additional (pd.Series): Additional variables for contingency tables
    
    Returns:
        pd.Series: If only one variable provided (frequency table)
        pd.DataFrame: If multiple variables provided (contingency table)
    
    Example:
        ```python
        # Single variable frequency table
        table(diam['cut'])
        # cut
        # Fair         1610
        # Good         4906
        # Ideal       21551
        # Premium     13791
        # Very Good   12082
        ```
        
        ```python
        # Two-way contingency table (like R)
        table(diam['cut'], diam['color'])
        # color       D     E     F     G     H     I     J
        # cut
        # Fair       163   224   312   314   303   175   119
        # Good       662   933   909   871   702   522   307
        # Ideal     2834  3903  3826  4884  3115  2093   896
        ```
    """
    if len(additional) == 0:
        # Single variable - return Series
        return data.value_counts().sort_index()
    elif len(additional) == 1:
        # Two variables - return DataFrame (contingency table)
        return pd.crosstab(index=data, columns=additional[0])
    else:
        # Multiple variables - use first as index, rest as columns
        return pd.crosstab(index=data, columns=list(additional))


def prop_table(
    data: Union[pd.Series, pd.DataFrame],
    margin: Optional[Union[int, Literal[0, 1]]] = None,
    percentile: bool = False,
    decimal: Optional[int] = None,
) -> Union[pd.Series, pd.DataFrame]:
    """Create a proportion table (like R's prop.table()).
    
    Args:
        data (pd.Series | pd.DataFrame): Input data or contingency table
            - Series: Frequency counts for single variable
            - DataFrame: Contingency table from table() or crosstab()
        margin (int | None, optional): Which margin to compute proportions over. Default: None
            - None: Proportions of total (all cells sum to 1)
            - 0 or 1: Row proportions (each row sums to 1)
            - 1 or 2: Column proportions (each column sums to 1)
        percentile (bool, optional): If True, multiply by 100 for percentages. Default: False
        decimal (int, optional): Round to n decimal places. Default: None
    
    Returns:
        pd.Series | pd.DataFrame: Proportion table matching input type
    
    Example:
        ```python
        # Single variable
        data = pd.Series(['A', 'A', 'B', 'B', 'B'])
        prop_table(data)  # Proportions
        # A    0.4
        # B    0.6
        ```
        
        ```python
        # Contingency table - all proportions
        tab = table(cut, color)
        prop_table(tab)  # Each cell / grand total
        ```
        
        ```python
        # Row proportions (R: prop.table(tab, 1))
        prop_table(tab, margin=1)  # Each row sums to 1.0
        ```
        
        ```python
        # Column proportions (R: prop.table(tab, 2))
        prop_table(tab, margin=2)  # Each column sums to 1.0
        ```
    
    Note:
        In R: prop.table(tab, 1) = row proportions, prop.table(tab, 2) = col proportions
        In Python: margin=1 = rows, margin=2 = columns (same as R!)
    """
    if isinstance(data, pd.Series):
        # Single variable - frequency proportions
        # If it's already a frequency table (from table()), just normalize
        if data.name == 'count':
            # This is output from table() - preserve index
            result = pd.Series(data.values / data.sum(), index=data.index, name='proportion')
        else:
            # Raw data - compute frequencies
            result = data.value_counts(normalize=True).sort_index()
    elif isinstance(data, pd.DataFrame):
        # Contingency table
        if margin is None:
            # Total proportions (all cells)
            result = data / data.sum().sum()
        elif margin == 1:
            # Row proportions (each row sums to 1)
            result = data.div(data.sum(axis=1), axis=0)
        elif margin == 2:
            # Column proportions (each column sums to 1)
            result = data.div(data.sum(axis=0), axis=1)
        else:
            raise ValueError("margin must be None, 1 (rows), or 2 (columns)")
    else:
        raise TypeError("data must be pd.Series or pd.DataFrame")
    
    if percentile:
        result = result * 100
    
    if decimal is not None:
        result = result.round(decimal)
    
    return result


def addmargins(
    data: pd.DataFrame,
    margins_name: str = "Sum",
) -> pd.DataFrame:
    """Add row and column totals to a table (like R's addmargins()).
    
    Args:
        data (pd.DataFrame): Input table (frequencies or proportions)
        margins_name (str, optional): Name for the margin row/column. Default: "Sum"
    
    Returns:
        pd.DataFrame: Table with row and column totals added
    
    Example:
        ```python
        tab = table(cut, color)
        addmargins(tab)
        # color      D    E    F    G    H    I    J  Sum
        # cut
        # Fair      10   20   15   18   22   25   12  122
        # Good      30   40   35   38   42   45   32  262
        # Sum      100  150  120  140  160  180  110  960
        ```
        
        ```python
        # With proportions
        prop_tab = prop_table(tab)
        addmargins(prop_tab)  # Margins will sum to 1.0
        ```
    """
    result = data.copy()
    
    # Add row totals
    result[margins_name] = result.sum(axis=1)
    
    # Add column totals (including the new margin column)
    result.loc[margins_name] = result.sum(axis=0)
    
    return result


def cbind(data: List[Tuple[str, pd.Series]]) -> pd.DataFrame:
    """Combine Series as columns into a DataFrame (like R's cbind()).

    Args:
        data (List[Tuple[str, pd.Series]]): List of (column_name, Series) tuples

    Returns:
        pd.DataFrame: DataFrame with Series combined as columns

    Example:
        ```python
        col1 = pd.Series([1, 2, 3], name='a')
        col2 = pd.Series([4, 5, 6], name='b')
        cbind([('x', col1), ('y', col2)])
        #    x  y
        # 0  1  4
        # 1  2  5
        # 2  3  6
        ```

    Note:
        This mimics R's cbind() function for column-binding.
        Series lengths must be compatible.
    """
    return pd.DataFrame({name: series for name, series in data})


def droplevels(data: pd.Series, categories: List[str] = []) -> pd.Series:
    """Drop unused or specified levels from a categorical Series (like R's droplevels()).

    Args:
        data (pd.Series): Input categorical series
        categories (List[str], optional): Specific categories to remove.
            If empty list (default), removes all unused categories. Default: []

    Returns:
        pd.Series: Categorical series with specified levels removed

    Example:
        ```python
        # Create categorical with unused levels
        data = pd.Categorical(['A', 'B', 'A'], categories=['A', 'B', 'C', 'D'])
        data = pd.Series(data)

        # Drop all unused levels
        droplevels(data)
        # Categories: ['A', 'B']  (C and D removed)
        ```

        ```python
        # Drop specific levels
        droplevels(data, categories=['C'])
        # Categories: ['A', 'B', 'D']  (only C removed)
        ```

    Note:
        If data is not categorical, it will be converted to categorical first.
    """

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
        ```python
        heights = pd.Series([170, 165, 180, 175, 168, 172])
        gender = pd.Series(['M', 'F', 'M', 'M', 'F', 'F'])
        pivot(heights, gender)
        # F      M
        # 0   165  170.0
        # 1   168  180.0
        # 2   172  175.0
        ```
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


def tapply(
    data: pd.Series,
    index: pd.Series,
    func: Union[Callable, str],
    **kwargs: Any,
) -> pd.Series:
    """
    Apply a function to data grouped by an index (like R's tapply()).
    
    Usage:
        tapply(cena, puvod, summary)      -> Summary statistics by puvod
        tapply(values, groups, np.mean)   -> Mean values by groups
        tapply(values, groups, 'sum')     -> Sum values by groups
    
    Args:
        data: The data to apply the function to (numeric values)
        index: Grouping variable (categorical/factor)
        func: Function to apply to each group. Can be:
              - Callable (e.g., np.mean, summary, custom function)
              - String name of pandas aggregation (e.g., 'mean', 'sum', 'count')
        **kwargs: Additional arguments passed to the function
    
    Returns:
        pd.Series or pd.DataFrame: Results indexed by unique values of index
        
    Examples:
        ```python
        prices = pd.Series([100, 150, 120, 200, 180, 90])
        origin = pd.Series(['US', 'EU', 'US', 'EU', 'EU', 'US'])
        tapply(prices, origin, np.mean)
        # origin
        # EU     176.666667
        # US     103.333333
        # dtype: float64
        ```
        
        ```python
        from kma_pas.utilities import summary
        tapply(prices, origin, summary)
        # # Returns summary statistics for each group
        ```
    """
    # Ensure inputs are Series
    if not isinstance(data, pd.Series):
        data = pd.Series(data)
    if not isinstance(index, pd.Series):
        index = pd.Series(index)
    
    # Group data by index
    grouped = data.groupby(index, observed=True)
    
    # Apply function
    if isinstance(func, str):
        # Use pandas built-in aggregation
        result = grouped.agg(func, **kwargs)
    else:
        # Use custom function
        result = grouped.apply(func, **kwargs)
    
    return result

