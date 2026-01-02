import pandas as pd
import numpy as np
from kma_pas.table import (
    unique,
    table,
    prop_table,
    addmargins,
    cbind,
    droplevels,
    pivot,
    crosstab,
    tapply,
)


def test_unique_basic():
    """Test unique function with basic data."""
    data = pd.Series([1, 2, 2, 3, 3, 3, 4])
    result = unique(data)
    expected = pd.Series([1, 2, 3, 4])
    pd.testing.assert_series_equal(result, expected)


def test_unique_strings():
    """Test unique function with string data."""
    data = pd.Series(["apple", "banana", "apple", "cherry", "banana"])
    result = unique(data)
    expected = pd.Series(["apple", "banana", "cherry"])
    pd.testing.assert_series_equal(result, expected)


def test_unique_with_na_drop():
    """Test unique function with NA values, dropping them."""
    data = pd.Series([1, 2, np.nan, 2, np.nan, 3])
    result = unique(data, dropna=True)
    assert len(result) == 3
    assert 1.0 in result.values
    assert 2.0 in result.values
    assert 3.0 in result.values


def test_unique_with_na_keep():
    """Test unique function keeping NA values."""
    data = pd.Series([1, 2, np.nan, 2, 3])
    result = unique(data, dropna=False)
    assert len(result) == 4
    assert result[0] == 1
    assert result[1] == 2
    assert pd.isna(result[2])
    assert result[3] == 3


def test_unique_all_same():
    """Test unique with all identical values."""
    data = pd.Series([5, 5, 5, 5])
    result = unique(data)
    expected = pd.Series([5])
    pd.testing.assert_series_equal(result, expected)


def test_unique_empty():
    """Test unique with empty series."""
    data = pd.Series([], dtype=int)
    result = unique(data)
    expected = pd.Series([], dtype=int)
    pd.testing.assert_series_equal(result, expected)


def test_table_basic():
    """Test table function with basic data."""
    data = pd.Series(["a", "b", "a", "c", "b", "a"])
    result = table(data)
    assert result["a"] == 3
    assert result["b"] == 2
    assert result["c"] == 1


def test_table_numeric():
    """Test table with numeric data."""
    data = pd.Series([1, 2, 1, 3, 2, 1])
    result = table(data)
    assert result[1] == 3
    assert result[2] == 2
    assert result[3] == 1


def test_table_single_value():
    """Test table with single unique value."""
    data = pd.Series([7, 7, 7, 7])
    result = table(data)
    assert len(result) == 1
    assert result[7] == 4


def test_table_with_na():
    """Test table with NA values."""
    data = pd.Series([1, np.nan, 2, 1, np.nan])
    result = table(data)
    assert result[1] == 2
    assert result[2] == 1


def test_table_two_variables():
    """Test table with two variables (contingency table)."""
    var1 = pd.Series(['A', 'A', 'B', 'B', 'A', 'B'])
    var2 = pd.Series(['X', 'Y', 'X', 'Y', 'X', 'Y'])
    result = table(var1, var2)
    # Should return DataFrame
    assert isinstance(result, pd.DataFrame)
    assert result.loc['A', 'X'] == 2
    assert result.loc['A', 'Y'] == 1
    assert result.loc['B', 'X'] == 1
    assert result.loc['B', 'Y'] == 2


def test_table_two_variables_like_r():
    """Test table(rez, barva) like R example."""
    rez = pd.Series(['Good', 'Ideal', 'Premium', 'Good', 'Ideal', 'Premium'])
    barva = pd.Series(['E', 'E', 'I', 'J', 'E', 'I'])
    tab = table(rez, barva)
    assert isinstance(tab, pd.DataFrame)
    assert 'E' in tab.columns
    assert 'I' in tab.columns
    assert 'J' in tab.columns
    assert 'Good' in tab.index
    assert 'Ideal' in tab.index
    assert 'Premium' in tab.index


def test_table_single_variable_returns_series():
    """Test that table with single variable returns Series."""
    data = pd.Series(['a', 'b', 'a', 'c'])
    result = table(data)
    assert isinstance(result, pd.Series)
    assert result['a'] == 2


def test_table_two_variables_returns_dataframe():
    """Test that table with two variables returns DataFrame."""
    var1 = pd.Series([1, 1, 2, 2])
    var2 = pd.Series(['A', 'B', 'A', 'B'])
    result = table(var1, var2)
    assert isinstance(result, pd.DataFrame)


def test_prop_table_percentile():
    """Test prop_table with percentile."""
    data = pd.Series([1, 1, 2, 2, 2, 2])
    result = prop_table(data, percentile=True)
    assert abs(result[1] - 33.33) < 0.01 or abs(result[1] - 33.34) < 0.01
    assert abs(result[2] - 66.66) < 0.01 or abs(result[2] - 66.67) < 0.01


def test_prop_table_fraction():
    """Test prop_table without percentile."""
    data = pd.Series([1, 1, 2, 2])
    result = prop_table(data, percentile=False)
    assert result[1] == 0.5
    assert result[2] == 0.5


def test_prop_table_three_values():
    """Test prop_table with three distinct values."""
    data = pd.Series([1, 2, 2, 3, 3, 3])
    result = prop_table(data, percentile=False)
    assert abs(result[1] - 1 / 6) < 0.01
    assert abs(result[2] - 2 / 6) < 0.01
    assert abs(result[3] - 3 / 6) < 0.01


def test_prop_table_single_value():
    """Test prop_table with single value."""
    data = pd.Series([1, 1, 1])
    result = prop_table(data, percentile=True)
    assert result[1] == 100.0


def test_prop_table_dataframe_total():
    """Test prop_table with DataFrame (total proportions)."""
    df = pd.DataFrame({'A': [10, 20], 'B': [30, 40]}, index=['X', 'Y'])
    result = prop_table(df)
    assert isinstance(result, pd.DataFrame)
    # Should sum to 1.0
    assert abs(result.sum().sum() - 1.0) < 0.001


def test_prop_table_dataframe_rows():
    """Test prop_table with DataFrame (row proportions - margin=1)."""
    df = pd.DataFrame({'A': [10, 20], 'B': [30, 40]}, index=['X', 'Y'])
    result = prop_table(df, margin=1)
    # Each row should sum to 1.0
    assert abs(result.loc['X'].sum() - 1.0) < 0.001
    assert abs(result.loc['Y'].sum() - 1.0) < 0.001


def test_prop_table_dataframe_columns():
    """Test prop_table with DataFrame (column proportions - margin=2)."""
    df = pd.DataFrame({'A': [10, 20], 'B': [30, 40]}, index=['X', 'Y'])
    result = prop_table(df, margin=2)
    # Each column should sum to 1.0
    assert abs(result['A'].sum() - 1.0) < 0.001
    assert abs(result['B'].sum() - 1.0) < 0.001


def test_prop_table_like_r():
    """Test prop_table(tab, 1) and prop_table(tab, 2) like R."""
    # Create contingency table
    var1 = pd.Series(['A', 'A', 'B', 'B'])
    var2 = pd.Series(['X', 'Y', 'X', 'Y'])
    tab = pd.crosstab(var1, var2)
    
    # Row proportions (R: prop.table(tab, 1))
    row_prop = prop_table(tab, margin=1)
    assert abs(row_prop.loc['A'].sum() - 1.0) < 0.001
    
    # Column proportions (R: prop.table(tab, 2))
    col_prop = prop_table(tab, margin=2)
    assert abs(col_prop['X'].sum() - 1.0) < 0.001


def test_addmargins_basic():
    """Test addmargins with basic DataFrame."""
    df = pd.DataFrame({'A': [10, 20], 'B': [30, 40]}, index=['X', 'Y'])
    result = addmargins(df)
    # Should have Sum row and column
    assert 'Sum' in result.index
    assert 'Sum' in result.columns
    # Check totals
    assert result.loc['X', 'Sum'] == 40  # 10 + 30
    assert result.loc['Sum', 'A'] == 30  # 10 + 20
    assert result.loc['Sum', 'Sum'] == 100  # Grand total


def test_addmargins_with_proportions():
    """Test addmargins with proportion table."""
    df = pd.DataFrame({'A': [0.1, 0.2], 'B': [0.3, 0.4]}, index=['X', 'Y'])
    result = addmargins(df)
    # Sum row and column should be added
    assert abs(result.loc['Sum', 'Sum'] - 1.0) < 0.001  # Should sum to 1.0


def test_addmargins_custom_name():
    """Test addmargins with custom margin name."""
    df = pd.DataFrame({'A': [10, 20]}, index=['X', 'Y'])
    result = addmargins(df, margins_name="Total")
    assert 'Total' in result.index
    assert 'Total' in result.columns


def test_cbind_basic():
    """Test cbind function with two series."""
    s1 = pd.Series([1, 2, 3])
    s2 = pd.Series([4, 5, 6])
    result = cbind([("col1", s1), ("col2", s2)])
    assert isinstance(result, pd.DataFrame)
    assert list(result.columns) == ["col1", "col2"]
    assert result["col1"].tolist() == [1, 2, 3]
    assert result["col2"].tolist() == [4, 5, 6]


def test_cbind_three_columns():
    """Test cbind with three series."""
    s1 = pd.Series([1, 2])
    s2 = pd.Series([3, 4])
    s3 = pd.Series([5, 6])
    result = cbind([("a", s1), ("b", s2), ("c", s3)])
    assert isinstance(result, pd.DataFrame)
    assert list(result.columns) == ["a", "b", "c"]
    assert len(result) == 2


def test_cbind_single_column():
    """Test cbind with single column."""
    s1 = pd.Series([1, 2, 3])
    result = cbind([("only", s1)])
    assert isinstance(result, pd.DataFrame)
    assert list(result.columns) == ["only"]
    assert len(result) == 3


def test_cbind_different_types():
    """Test cbind with different data types."""
    s1 = pd.Series([1, 2, 3])
    s2 = pd.Series(["a", "b", "c"])
    s3 = pd.Series([1.1, 2.2, 3.3])
    result = cbind([("int", s1), ("str", s2), ("float", s3)])
    assert result["int"].dtype == int
    assert result["str"].dtype == object
    assert result["float"].dtype == float


def test_droplevels_categorical_unused():
    """Test droplevels removing unused categories."""
    data = pd.Series(["a", "b", "c", "a", "b"], dtype="category")
    data = data[data != "c"]
    result = droplevels(data, [])
    assert "c" not in result.cat.categories
    assert "a" in result.cat.categories
    assert "b" in result.cat.categories


def test_droplevels_specific_categories():
    """Test droplevels with specific categories to remove."""
    data = pd.Series(["a", "b", "c", "d"], dtype="category")
    result = droplevels(data, ["b", "d"])
    assert "b" not in result.cat.categories
    assert "d" not in result.cat.categories
    assert "a" in result.cat.categories
    assert "c" in result.cat.categories


def test_droplevels_non_categorical():
    """Test droplevels converts non-categorical to categorical."""
    data = pd.Series(["a", "b", "c"])
    result = droplevels(data, [])
    assert isinstance(result.dtype, pd.CategoricalDtype)


def test_droplevels_single_category():
    """Test droplevels removing single category."""
    data = pd.Series(["x", "y", "z"], dtype="category")
    result = droplevels(data, ["y"])
    assert "y" not in result.cat.categories
    assert len(result.cat.categories) == 2


def test_pivot_basic():
    """Test pivot with equal group sizes."""
    data = pd.Series([170, 165, 180, 175, 168, 172])
    groups = pd.Series(['M', 'F', 'M', 'M', 'F', 'F'])
    result = pivot(data, groups)
    
    assert isinstance(result, pd.DataFrame)
    assert list(result.columns) == ['F', 'M']
    assert result.shape == (3, 2)
    assert result['F'].tolist() == [165, 168, 172]
    assert result['M'].tolist() == [170, 180, 175]


def test_pivot_unequal_groups():
    """Test pivot with unequal group sizes (padding with NaN)."""
    data = pd.Series([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    groups = pd.Series(['A', 'A', 'B', 'B', 'B', 'A', 'C', 'C', 'C', 'C'])
    result = pivot(data, groups)
    
    assert isinstance(result, pd.DataFrame)
    assert list(result.columns) == ['A', 'B', 'C']
    assert result.shape == (4, 3)  # Max group size is 4 (group C)
    # Check that shorter groups are padded with NaN
    assert pd.isna(result['A'].iloc[3])
    assert pd.isna(result['B'].iloc[3])
    assert not pd.isna(result['C'].iloc[3])


def test_pivot_with_na():
    """Test pivot drops NA values when dropna=True."""
    data = pd.Series([1, 2, np.nan, 3, 4, 5])
    groups = pd.Series(['A', 'A', 'A', 'B', 'B', 'B'])
    result = pivot(data, groups, dropna=True)
    
    # Group A has 2 values (one NA dropped), Group B has 3 values
    # DataFrame will have 3 rows (max group size) with NaN padding
    assert result.shape == (3, 2)
    assert result['A'].notna().sum() == 2  # Group A has 2 non-NA
    assert result['B'].notna().sum() == 3  # Group B has 3 non-NA


def test_pivot_single_group():
    """Test pivot with only one group."""
    data = pd.Series([1, 2, 3, 4, 5])
    groups = pd.Series(['A', 'A', 'A', 'A', 'A'])
    result = pivot(data, groups)
    
    assert isinstance(result, pd.DataFrame)
    assert list(result.columns) == ['A']
    assert result.shape == (5, 1)


# ============================================================================
# Crosstab Tests
# ============================================================================


def test_crosstab_basic():
    """Test basic crosstab functionality."""
    row_var = pd.Series(['A', 'A', 'B', 'B', 'A'])
    col_var = pd.Series(['X', 'Y', 'X', 'Y', 'X'])
    
    result = crosstab(row_var, col_var)
    
    assert isinstance(result, pd.DataFrame)
    assert result.shape == (2, 2)  # 2 rows (A, B), 2 columns (X, Y)
    assert result.loc['A', 'X'] == 2
    assert result.loc['A', 'Y'] == 1
    assert result.loc['B', 'X'] == 1
    assert result.loc['B', 'Y'] == 1


def test_crosstab_row_names():
    """Test crosstab with custom row/column names."""
    row_var = pd.Series(['Male', 'Female', 'Male', 'Female'])
    col_var = pd.Series(['Yes', 'No', 'Yes', 'Yes'])
    
    result = crosstab(row_var, col_var, rownames=['Gender'], colnames=['Response'])
    
    assert result.index.name == 'Gender'
    assert result.columns.name == 'Response'


def test_crosstab_margins():
    """Test crosstab with margins (totals)."""
    row_var = pd.Series(['A', 'A', 'B', 'B', 'A'])
    col_var = pd.Series(['X', 'Y', 'X', 'Y', 'X'])
    
    result = crosstab(row_var, col_var, margins=True)
    
    # Should have 'All' row and column
    assert 'All' in result.index
    assert 'All' in result.columns
    assert result.loc['All', 'All'] == 5  # Total count


def test_crosstab_normalize_all():
    """Test crosstab with normalization over all."""
    row_var = pd.Series(['A', 'A', 'B', 'B'])
    col_var = pd.Series(['X', 'Y', 'X', 'Y'])
    
    result = crosstab(row_var, col_var, normalize='all')
    
    # All cells should sum to 1
    assert np.isclose(result.sum().sum(), 1.0)
    assert result.loc['A', 'X'] == 0.25


def test_crosstab_normalize_columns():
    """Test crosstab with column normalization."""
    row_var = pd.Series(['A', 'A', 'B', 'B'])
    col_var = pd.Series(['X', 'X', 'X', 'Y'])
    
    result = crosstab(row_var, col_var, normalize='columns')
    
    # Each column should sum to 1
    assert np.isclose(result['X'].sum(), 1.0)
    assert np.isclose(result['Y'].sum(), 1.0)


def test_crosstab_normalize_index():
    """Test crosstab with row normalization."""
    row_var = pd.Series(['A', 'A', 'B', 'B'])
    col_var = pd.Series(['X', 'Y', 'X', 'Y'])
    
    result = crosstab(row_var, col_var, normalize='index')
    
    # Each row should sum to 1
    assert np.isclose(result.loc['A'].sum(), 1.0)
    assert np.isclose(result.loc['B'].sum(), 1.0)


def test_crosstab_with_na():
    """Test crosstab handles NA values."""
    row_var = pd.Series(['A', 'A', np.nan, 'B', 'A'])
    col_var = pd.Series(['X', 'Y', 'X', 'Y', 'X'])
    
    result = crosstab(row_var, col_var, dropna=True)
    
    # Should drop rows with NaN
    assert result.shape[0] == 2  # Only A and B


def test_crosstab_three_way():
    """Test crosstab can handle multiple variables."""
    # Note: crosstab in pandas can handle multiple row/col variables
    row1 = pd.Series(['A', 'A', 'B', 'B'])
    row2 = pd.Series(['M', 'F', 'M', 'F'])
    col = pd.Series(['X', 'Y', 'X', 'Y'])
    
    result = crosstab([row1, row2], col)
    
    assert isinstance(result, pd.DataFrame)
    # Should have MultiIndex
    assert isinstance(result.index, pd.MultiIndex)


# ============================================================================
# Tapply Tests
# ============================================================================


def test_tapply_mean():
    """Test tapply with mean function."""
    values = pd.Series([10, 20, 30, 40, 50, 60])
    groups = pd.Series(['A', 'A', 'B', 'B', 'C', 'C'])
    
    result = tapply(values, groups, func='mean')
    
    assert result['A'] == 15.0  # mean of 10, 20
    assert result['B'] == 35.0  # mean of 30, 40
    assert result['C'] == 55.0  # mean of 50, 60


def test_tapply_sum():
    """Test tapply with sum function."""
    values = pd.Series([1, 2, 3, 4, 5, 6])
    groups = pd.Series(['A', 'A', 'B', 'B', 'C', 'C'])
    
    result = tapply(values, groups, func='sum')
    
    assert result['A'] == 3   # 1 + 2
    assert result['B'] == 7   # 3 + 4
    assert result['C'] == 11  # 5 + 6


def test_tapply_custom_function():
    """Test tapply with custom function."""
    values = pd.Series([1, 2, 3, 4, 5, 6])
    groups = pd.Series(['A', 'A', 'B', 'B', 'C', 'C'])
    
    # Custom function: range (max - min)
    result = tapply(values, groups, func=lambda x: x.max() - x.min())
    
    assert result['A'] == 1  # 2 - 1
    assert result['B'] == 1  # 4 - 3
    assert result['C'] == 1  # 6 - 5


def test_tapply_median():
    """Test tapply with median function."""
    values = pd.Series([1, 2, 3, 4, 5, 6, 7])
    groups = pd.Series(['A', 'A', 'A', 'B', 'B', 'B', 'B'])
    
    result = tapply(values, groups, func='median')
    
    assert result['A'] == 2.0  # median of 1, 2, 3
    assert result['B'] == 5.5  # median of 4, 5, 6, 7


def test_tapply_count():
    """Test tapply with count function."""
    values = pd.Series([10, 20, 30, 40, 50])
    groups = pd.Series(['A', 'A', 'B', 'B', 'B'])
    
    result = tapply(values, groups, func='count')
    
    assert result['A'] == 2
    assert result['B'] == 3


def test_tapply_with_na():
    """Test tapply handles NA values."""
    values = pd.Series([10, 20, np.nan, 40, 50])
    groups = pd.Series(['A', 'A', 'B', 'B', 'B'])
    
    result = tapply(values, groups, func='mean')
    
    # Group A: mean of 10, 20 = 15
    assert result['A'] == 15.0
    # Group B: mean of 40, 50 (NaN ignored) = 45
    assert result['B'] == 45.0


def test_tapply_single_group():
    """Test tapply with single group."""
    values = pd.Series([1, 2, 3, 4, 5])
    groups = pd.Series(['A', 'A', 'A', 'A', 'A'])
    
    result = tapply(values, groups, func='sum')
    
    assert result['A'] == 15


def test_tapply_r_equivalent():
    """Test R equivalent: tapply(x, g, mean)."""
    # R: x <- c(10, 20, 30, 40)
    # R: g <- c('A', 'A', 'B', 'B')
    # R: tapply(x, g, mean)
    x = pd.Series([10, 20, 30, 40])
    g = pd.Series(['A', 'A', 'B', 'B'])
    
    result = tapply(x, g, func='mean')
    
    assert result['A'] == 15.0
    assert result['B'] == 35.0


def test_tapply_std():
    """Test tapply with standard deviation."""
    values = pd.Series([1, 2, 3, 10, 11, 12])
    groups = pd.Series(['A', 'A', 'A', 'B', 'B', 'B'])
    
    result = tapply(values, groups, func='std')
    
    # Both groups should have same std (since values are 1,2,3 and 10,11,12)
    assert np.isclose(result['A'], result['B'])

