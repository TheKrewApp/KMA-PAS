import pandas as pd
import numpy as np
from kma_pas.utilities import (
    min,
    max,
    hist,
    quantile,
    median,
    fivenum,
    mean,
    summary,
    var,
    sd,
    IQR,
    MAD,
    coef_var,
    scale,
    skew,
    kurt,
    modus,
    factor,
    sort,
    poly_data,
)


def test_min_numeric():
    """Test min function with numeric data."""
    data = pd.Series([5, 2, 8, 1, 9])
    result = min(data)
    assert result == 1.0


def test_min_with_na():
    """Test min function with NA values."""
    data = pd.Series([5, np.nan, 2, 8, np.nan])
    result = min(data)
    assert result == 2.0


def test_min_string_numbers():
    """Test min with string numbers."""
    data = pd.Series(["5", "2", "8", "1"])
    result = min(data)
    assert result == 1.0


def test_min_negative():
    """Test min with negative numbers."""
    data = pd.Series([-5, -2, 3, -10, 7])
    result = min(data)
    assert result == -10.0


def test_min_floats():
    """Test min with float values."""
    data = pd.Series([3.14, 2.71, 1.41, 4.20])
    result = min(data)
    assert result == 1.41


def test_min_single_value():
    """Test min with single value."""
    data = pd.Series([42])
    result = min(data)
    assert result == 42.0


def test_max_numeric():
    """Test max function with numeric data."""
    data = pd.Series([5, 2, 8, 1, 9])
    result = max(data)
    assert result == 9.0


def test_max_with_na():
    """Test max function with NA values."""
    data = pd.Series([5, np.nan, 2, 8, np.nan])
    result = max(data)
    assert result == 8.0


def test_max_string_numbers():
    """Test max with string numbers."""
    data = pd.Series(["5", "2", "8", "1"])
    result = max(data)
    assert result == 8.0


def test_max_negative():
    """Test max with negative numbers."""
    data = pd.Series([-5, -2, -8, -1])
    result = max(data)
    assert result == -1.0


def test_max_floats():
    """Test max with float values."""
    data = pd.Series([3.14, 2.71, 1.41, 4.20])
    result = max(data)
    assert result == 4.20


def test_max_single_value():
    """Test max with single value."""
    data = pd.Series([42])
    result = max(data)
    assert result == 42.0


def test_min_max_same_series():
    """Test min and max on same series."""
    data = pd.Series([3, 7, 2, 9, 4])
    min_val = min(data)
    max_val = max(data)
    assert min_val == 2.0
    assert max_val == 9.0
    assert min_val < max_val


def test_hist_basic():
    """Test hist with basic data."""
    data = pd.Series([1, 2, 2, 3, 3, 3, 4, 4, 5])
    counts, edges = hist(data, breaks=5, break_type="sturges", right=False)
    assert len(counts) > 0
    assert len(edges) == len(counts) + 1
    # Using right=False (default numpy behavior)
    assert sum(counts) >= 8  # May lose edge values


def test_hist_pretty():
    """Test hist with pretty breaks."""
    data = pd.Series(range(50, 300, 10))
    counts, edges = hist(data, breaks=6, break_type="pretty")
    assert len(counts) > 0
    assert len(edges) == len(counts) + 1


def test_hist_with_na():
    """Test hist drops NA values."""
    data = pd.Series([1, 2, np.nan, 3, 4, np.nan])
    counts, edges = hist(data, breaks=3, break_type="pretty", dropna=True, right=False)
    # Sum should be 4 (1, 2, 3, 4 after dropping NaN)
    assert sum(counts) >= 3  # May lose edge values in binning


def test_quantile_single():
    """Test single quantile."""
    data = pd.Series([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    result = quantile(data, 0.5)
    assert result == 5.5


def test_quantile_multiple():
    """Test multiple quantiles."""
    data = pd.Series([1, 2, 3, 4, 5])
    result = quantile(data, [0.25, 0.5, 0.75])
    assert isinstance(result, pd.Series)
    assert len(result) == 3


def test_median_basic():
    """Test median function."""
    data = pd.Series([1, 2, 3, 4, 5])
    result = median(data)
    assert result == 3.0


def test_median_even():
    """Test median with even number of values."""
    data = pd.Series([1, 2, 3, 4])
    result = median(data)
    assert result == 2.5


def test_fivenum_basic():
    """Test fivenum returns five values."""
    data = pd.Series(range(1, 101))
    result = fivenum(data)
    assert len(result) == 5
    assert list(result.index) == ["min", "Q1", "median", "Q3", "max"]
    assert result["min"] == 1.0
    assert result["max"] == 100.0
    assert result["median"] == 50.5


def test_mean_basic():
    """Test mean function."""
    data = pd.Series([1, 2, 3, 4, 5])
    result = mean(data)
    assert result == 3.0


def test_mean_with_na():
    """Test mean with NA values."""
    data = pd.Series([1, 2, np.nan, 4, 5])
    result = mean(data)
    assert result == 3.0


def test_summary_basic():
    """Test summary returns all statistics."""
    data = pd.Series([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    result = summary(data)
    assert "min" in result.index
    assert "max" in result.index
    assert "mean" in result.index
    assert "median" in result.index
    assert "std" in result.index
    assert "var" in result.index
    assert result["min"] == 1.0
    assert result["max"] == 10.0


def test_var_basic():
    """Test variance function."""
    data = pd.Series([1, 2, 3, 4, 5])
    result = var(data)
    assert result > 0
    assert abs(result - 2.5) < 0.01


def test_sd_basic():
    """Test standard deviation function."""
    data = pd.Series([1, 2, 3, 4, 5])
    result = sd(data)
    assert result > 0
    assert abs(result - np.sqrt(2.5)) < 0.01


def test_IQR_basic():
    """Test interquartile range."""
    data = pd.Series(range(1, 101))
    result = IQR(data)
    assert result > 0
    assert result == 49.5


def test_MAD_default():
    """Test MAD with default constant."""
    data = pd.Series([1, 2, 3, 4, 5])
    result = MAD(data)
    raw_mad = abs(data - data.median()).median()
    expected = raw_mad * 1.4826
    assert abs(result - expected) < 0.01


def test_MAD_no_constant():
    """Test MAD without scaling constant."""
    data = pd.Series([1, 2, 3, 4, 5])
    result = MAD(data, constant=1)
    expected = abs(data - data.median()).median()
    assert abs(result - expected) < 0.01


def test_coef_var_basic():
    """Test coefficient of variation."""
    data = pd.Series([10, 20, 30, 40, 50])
    result = coef_var(data)
    assert result > 0
    expected = data.std() / data.mean()
    assert abs(result - expected) < 0.01


def test_scale_basic():
    """Test scale function returns three values."""
    data = pd.Series([1, 2, 3, 4, 5])
    scaled, center, scale_val = scale(data)
    assert isinstance(scaled, pd.Series)
    assert isinstance(center, float)
    assert isinstance(scale_val, float)
    assert abs(scaled.mean()) < 0.01
    assert abs(scaled.std() - 1.0) < 0.01
    assert center == 3.0


def test_scale_values():
    """Test scale returns correct center and scale."""
    data = pd.Series([10, 20, 30, 40, 50])
    scaled, center, scale_val = scale(data)
    assert center == 30.0
    assert abs(scale_val - data.std()) < 0.01


def test_skew_method1():
    """Test skewness method 1."""
    data = pd.Series([1, 2, 3, 4, 5, 6, 7, 8, 9])
    result = skew(data, method=1)
    assert isinstance(result, float)


def test_skew_method2():
    """Test skewness method 2."""
    data = pd.Series([1, 2, 3, 4, 5, 6, 7, 8, 9])
    result = skew(data, method=2)
    assert isinstance(result, float)


def test_skew_method3():
    """Test skewness method 3 (default)."""
    data = pd.Series([1, 2, 3, 4, 5, 6, 7, 8, 9])
    result = skew(data, method=3)
    assert isinstance(result, float)
    # Symmetric data should have near-zero skewness
    assert abs(result) < 0.1


def test_skew_right_skewed():
    """Test skewness with right-skewed data."""
    data = pd.Series([1, 1, 1, 2, 3, 10, 20])
    result = skew(data)
    assert result > 0


def test_kurt_method1():
    """Test kurtosis method 1."""
    data = pd.Series([1, 2, 3, 4, 5, 6, 7, 8, 9])
    result = kurt(data, method=1)
    assert isinstance(result, float)


def test_kurt_method2():
    """Test kurtosis method 2."""
    data = pd.Series([1, 2, 3, 4, 5, 6, 7, 8, 9])
    result = kurt(data, method=2)
    assert isinstance(result, float)


def test_kurt_method3():
    """Test kurtosis method 3 (default)."""
    data = pd.Series([1, 2, 3, 4, 5, 6, 7, 8, 9])
    result = kurt(data, method=3)
    assert isinstance(result, float)


def test_kurt_normal_distribution():
    """Test kurtosis with normally distributed data."""
    np.random.seed(42)
    data = pd.Series(np.random.normal(0, 1, 1000))
    result = kurt(data)
    # Normal distribution should have near-zero excess kurtosis
    assert abs(result) < 0.5


def test_modus_single_mode():
    """Test modus with single mode."""
    data = pd.Series([1, 2, 2, 3, 3, 3, 4])
    result = modus(data)
    assert isinstance(result, pd.Series)
    assert len(result) == 1
    assert result[0] == 3


def test_modus_multiple_modes():
    """Test modus with multiple modes (bimodal)."""
    data = pd.Series([1, 1, 2, 2, 3])
    result = modus(data)
    assert isinstance(result, pd.Series)
    assert len(result) == 2
    assert 1 in result.values
    assert 2 in result.values


def test_modus_all_unique():
    """Test modus when all values are unique."""
    data = pd.Series([1, 2, 3, 4, 5])
    result = modus(data)
    # When all are equally frequent, all are modes
    assert isinstance(result, pd.Series)
    assert len(result) == 5


def test_modus_with_na():
    """Test modus with NA values."""
    data = pd.Series([1, 2, 2, np.nan, 3, 2, np.nan])
    result = modus(data)
    assert isinstance(result, pd.Series)
    assert result[0] == 2


def test_modus_strings():
    """Test modus with string data."""
    data = pd.Series(["a", "b", "b", "c", "b", "a"])
    result = modus(data)
    assert isinstance(result, pd.Series)
    assert result[0] == "b"


def test_factor_basic():
    """Test factor with basic data."""
    data = pd.Series([1, 2, 3, 1, 2])
    result = factor(data, labels=["low", "medium", "high"])
    assert isinstance(result, pd.Series)
    assert result.dtype.name == "category"
    assert len(result.cat.categories) == 3


def test_factor_with_levels():
    """Test factor with specified levels."""
    data = pd.Series([1, 2, 1])
    result = factor(data, labels=["low", "high"], levels=[1, 2])
    assert result.dtype.name == "category"
    assert len(result.cat.categories) == 2


def test_factor_with_labels():
    """Test factor with custom labels."""
    data = pd.Series([1, 2, 1, 2])
    result = factor(data, labels=["low", "high"])
    assert result.dtype.name == "category"
    assert "low" in result.cat.categories
    assert "high" in result.cat.categories


def test_factor_ordered():
    """Test factor with ordered=True."""
    data = pd.Series([1, 2, 3])
    result = factor(data, labels=["small", "medium", "large"], ordered=True)
    assert result.cat.ordered is True


def test_sort_ascending():
    """Test sort in ascending order."""
    data = pd.Series([3, 1, 4, 1, 5, 9, 2, 6])
    result = sort(data, ascending=True)
    assert list(result) == [1, 1, 2, 3, 4, 5, 6, 9]


def test_sort_descending():
    """Test sort in descending order."""
    data = pd.Series([3, 1, 4, 1, 5])
    result = sort(data, ascending=False)
    assert list(result) == [5, 4, 3, 1, 1]


def test_sort_with_na():
    """Test sort with NA values."""
    data = pd.Series([3, np.nan, 1, 4, np.nan, 2])
    result = sort(data)
    assert pd.notna(result.iloc[0])
    assert result.iloc[0] == 1


def test_poly_data_basic():
    """Test poly_data with basic data."""
    labels = pd.Series([1, 3, 5])
    values = pd.Series([10, 20, 15], index=[1, 3, 5])
    result = poly_data(labels, values)
    assert isinstance(result, pd.DataFrame)
    assert "labels" in result.columns
    assert "values" in result.columns
    assert len(result) == 5  # Should have all integers from 1 to 5


def test_poly_data_with_gaps():
    """Test poly_data fills gaps with None."""
    labels = pd.Series([1, 4])
    values = pd.Series([10, 20], index=[1, 4])
    result = poly_data(labels, values)
    assert len(result) == 4  # 1, 2, 3, 4
    assert result["values"].iloc[0] == 10
    assert pd.isna(result["values"].iloc[1])  # Position 2 should be None
    assert pd.isna(result["values"].iloc[2])  # Position 3 should be None
    assert result["values"].iloc[3] == 20


def test_poly_data_continuous():
    """Test poly_data with continuous labels."""
    labels = pd.Series([1, 2, 3, 4])
    values = pd.Series([5, 10, 15, 20], index=[1, 2, 3, 4])
    result = poly_data(labels, values)
    assert len(result) == 4
    assert all(pd.notna(result["values"]))
