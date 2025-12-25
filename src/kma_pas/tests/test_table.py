import pandas as pd
import numpy as np
from kma_pas.table import (
    unique,
    table,
    prop_table,
    cbind,
    droplevels,
    pivot,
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
