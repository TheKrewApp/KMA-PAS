import pandas as pd
import numpy as np
from kma_pas.descriptive import (
    min,
    max,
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
    HuberM,
    sum_location,
    sum_variability,
    sum_shape,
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
    # Single mode returns the value directly, not a Series
    assert not isinstance(result, pd.Series)
    assert result == 3


def test_modus_multiple_modes():
    """Test modus with multiple modes (bimodal)."""
    data = pd.Series([1, 1, 2, 2, 3])
    result = modus(data)
    # Multiple modes returns a Series
    assert isinstance(result, pd.Series)
    assert len(result) == 2
    assert 1 in result.values
    assert 2 in result.values


def test_modus_all_unique():
    """Test modus when all values are unique."""
    data = pd.Series([1, 2, 3, 4, 5])
    result = modus(data)
    # When all are equally frequent, all are modes - returns Series
    assert isinstance(result, pd.Series)
    assert len(result) == 5


def test_modus_with_na():
    """Test modus with NA values."""
    data = pd.Series([1, 2, 2, np.nan, 3, 2, np.nan])
    result = modus(data)
    # Single mode (2) returns the value directly
    assert not isinstance(result, pd.Series)
    assert result == 2


def test_modus_strings():
    """Test modus with string data."""
    data = pd.Series(["a", "b", "b", "c", "b", "a"])
    result = modus(data)
    # Single mode ("b") returns the value directly
    assert not isinstance(result, pd.Series)
    assert result == "b"


def test_HuberM_basic():
    """Test HuberM with normal data."""
    data = pd.Series([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    result = HuberM(data)
    assert isinstance(result, float)
    # Should be close to mean for normal data
    assert 4.0 <= result <= 7.0


def test_HuberM_with_outliers():
    """Test HuberM with outliers (should be more robust than mean)."""
    data = pd.Series([1, 2, 3, 4, 5, 100])  # 100 is outlier
    result = HuberM(data)
    mean_val = data.mean()
    # HuberM should be less affected by outlier than mean
    assert result < mean_val
    assert 2.0 <= result <= 6.0


def test_HuberM_with_na():
    """Test HuberM with NA values."""
    data = pd.Series([1, 2, np.nan, 4, 5])
    result = HuberM(data)
    assert isinstance(result, float)
    assert not np.isnan(result)


def test_HuberM_constant_data():
    """Test HuberM with constant data (MAD=0)."""
    data = pd.Series([5, 5, 5, 5, 5])
    result = HuberM(data)
    assert result == 5.0


def test_sum_location_basic():
    """Test sum_location with basic data."""
    data = pd.Series([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    result = sum_location(data)
    assert isinstance(result, pd.Series)
    assert "min" in result.index
    assert "Q1" in result.index
    assert "median" in result.index
    assert "mean" in result.index
    assert "Q3" in result.index
    assert "max" in result.index
    assert result["min"] == 1
    assert result["max"] == 10
    assert result["median"] == 5.5
    assert result["mean"] == 5.5


def test_sum_location_with_na():
    """Test sum_location with NA values."""
    data = pd.Series([1, 2, np.nan, 4, 5])
    result = sum_location(data)
    assert isinstance(result, pd.Series)
    assert not result.isna().any()  # Should not have NaN values
    assert result["min"] == 1
    assert result["max"] == 5


def test_sum_variability_basic():
    """Test sum_variability with basic data."""
    data = pd.Series([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    result = sum_variability(data)
    assert isinstance(result, pd.Series)
    assert "std" in result.index
    assert "var" in result.index
    assert "IQR" in result.index
    assert "MAD" in result.index
    assert "CoefVar" in result.index
    assert result["var"] > 0
    assert result["std"] > 0
    assert result["IQR"] > 0


def test_sum_variability_with_na():
    """Test sum_variability with NA values."""
    data = pd.Series([1, 2, np.nan, 4, 5])
    result = sum_variability(data)
    assert isinstance(result, pd.Series)
    assert not result.isna().any()
    assert result["var"] > 0


def test_sum_variability_constant():
    """Test sum_variability with constant data."""
    data = pd.Series([5, 5, 5, 5, 5])
    result = sum_variability(data)
    assert isinstance(result, pd.Series)
    assert result["var"] == 0.0
    assert result["std"] == 0.0
    assert result["IQR"] == 0.0


def test_sum_shape_basic():
    """Test sum_shape with basic data."""
    data = pd.Series([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    result = sum_shape(data)
    assert isinstance(result, pd.Series)
    assert "skew" in result.index
    assert "kurt" in result.index
    # Symmetric data should have skewness near 0
    assert abs(result["skew"]) < 1.0


def test_sum_shape_skewed():
    """Test sum_shape with skewed data."""
    data = pd.Series([1, 1, 1, 2, 2, 3, 10])  # Right-skewed
    result = sum_shape(data)
    assert isinstance(result, pd.Series)
    # Right-skewed should have positive skewness
    assert result["skew"] > 0


def test_sum_shape_with_na():
    """Test sum_shape with NA values."""
    data = pd.Series([1, 2, np.nan, 4, 5, 6])
    result = sum_shape(data)
    assert isinstance(result, pd.Series)
    assert not result.isna().any()
