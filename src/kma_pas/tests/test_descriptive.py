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
    cov,
    cor,
    trimmed_mean,
    bowley,
    moors,
    outliers,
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


def test_mean_trimmed_10_percent():
    """Test trimmed mean with 10% trim."""
    # With outlier
    data = pd.Series([1, 2, 3, 4, 5, 100])
    result = mean(data, trim=0.1)
    # Trims 0 from each end (10% of 6 = 0.6, rounds to 0)
    # So it's same as regular mean with small dataset
    assert result > 0
    
    # Larger dataset
    data = pd.Series([1, 2, 3, 4, 5, 6, 7, 8, 9, 100])
    result = mean(data, trim=0.1)
    # Trims 1 value from each end: [2,3,4,5,6,7,8,9]
    expected = (2+3+4+5+6+7+8+9) / 8
    assert abs(result - expected) < 0.001


def test_mean_trimmed_25_percent():
    """Test trimmed mean with 25% trim (interquartile mean)."""
    data = pd.Series([1, 2, 3, 4, 5, 6, 7, 8])
    result = mean(data, trim=0.25)
    # Trims 2 values from each end: [3,4,5,6]
    expected = (3+4+5+6) / 4
    assert result == expected


def test_mean_trimmed_zero():
    """Test trimmed mean with trim=0 (same as regular mean)."""
    data = pd.Series([1, 2, 3, 4, 5])
    result_trimmed = mean(data, trim=0.0)
    result_regular = mean(data)
    assert result_trimmed == result_regular


def test_mean_trimmed_outlier_resistance():
    """Test that trimmed mean is resistant to outliers."""
    # Data with outliers
    data = pd.Series([1, 2, 3, 4, 5, 6, 7, 8, 9, 1000])
    
    regular_mean = mean(data, trim=0.0)
    trimmed_mean = mean(data, trim=0.1)
    
    # Trimmed mean should be much lower (less affected by outlier)
    assert trimmed_mean < regular_mean
    assert trimmed_mean < 10  # Should be close to median range


def test_mean_trimmed_invalid_negative():
    """Test that negative trim raises error."""
    data = pd.Series([1, 2, 3, 4, 5])
    try:
        mean(data, trim=-0.1)
        assert False, "Should raise ValueError"
    except ValueError as e:
        assert "trim must be between 0 and 0.5" in str(e)


def test_mean_trimmed_invalid_too_large():
    """Test that trim >= 0.5 raises error."""
    data = pd.Series([1, 2, 3, 4, 5])
    try:
        mean(data, trim=0.5)
        assert False, "Should raise ValueError"
    except ValueError as e:
        assert "trim must be between 0 and 0.5" in str(e)


def test_mean_trimmed_small_dataset():
    """Test trimmed mean with small dataset."""
    data = pd.Series([1, 2, 3])
    # With trim=0.1, 10% of 3 = 0.3, rounds to 0
    result = mean(data, trim=0.1)
    # Should return regular mean since trim_count is 0
    assert result == 2.0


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


# Tests for cov function
def test_cov_basic():
    """Test covariance with basic data."""
    x = pd.Series([1, 2, 3, 4, 5])
    y = pd.Series([2, 4, 6, 8, 10])
    result = cov(x, y)
    assert isinstance(result, float)
    assert result > 0  # Positive covariance


def test_cov_negative():
    """Test covariance with negative correlation."""
    x = pd.Series([1, 2, 3, 4, 5])
    y = pd.Series([10, 8, 6, 4, 2])
    result = cov(x, y)
    assert result < 0  # Negative covariance


def test_cov_with_na_everything():
    """Test covariance with NA values using 'everything' mode."""
    x = pd.Series([1, 2, np.nan, 4, 5])
    y = pd.Series([2, 4, 6, 8, 10])
    result = cov(x, y, use="everything")
    assert np.isnan(result)


def test_cov_with_na_complete_obs():
    """Test covariance with NA values using 'complete.obs' mode."""
    x = pd.Series([1, 2, np.nan, 4, 5])
    y = pd.Series([2, 4, 6, 8, 10])
    result = cov(x, y, use="complete.obs")
    assert isinstance(result, float)
    assert not np.isnan(result)


def test_cov_identical():
    """Test covariance of identical series equals variance."""
    x = pd.Series([1, 2, 3, 4, 5])
    cov_result = cov(x, x)
    var_result = var(x)
    assert abs(cov_result - var_result) < 0.01


# Tests for cor function
def test_cor_perfect_positive():
    """Test correlation with perfect positive correlation."""
    x = pd.Series([1, 2, 3, 4, 5])
    y = pd.Series([2, 4, 6, 8, 10])
    result = cor(x, y)
    assert abs(result - 1.0) < 0.01


def test_cor_perfect_negative():
    """Test correlation with perfect negative correlation."""
    x = pd.Series([1, 2, 3, 4, 5])
    y = pd.Series([10, 8, 6, 4, 2])
    result = cor(x, y)
    assert abs(result - (-1.0)) < 0.01


def test_cor_no_correlation():
    """Test correlation with uncorrelated data."""
    x = pd.Series([1, 2, 3, 4, 5])
    y = pd.Series([3, 1, 4, 1, 5])  # Random-ish
    result = cor(x, y)
    assert -1 <= result <= 1


def test_cor_spearman():
    """Test Spearman correlation."""
    x = pd.Series([1, 2, 3, 4, 5])
    y = pd.Series([1, 4, 9, 16, 25])  # Monotonic but not linear
    result = cor(x, y, method="spearman")
    assert abs(result - 1.0) < 0.01  # Perfect monotonic


def test_cor_kendall():
    """Test Kendall correlation."""
    x = pd.Series([1, 2, 3, 4, 5])
    y = pd.Series([2, 4, 6, 8, 10])
    result = cor(x, y, method="kendall")
    assert abs(result - 1.0) < 0.01


def test_cor_with_na_complete_obs():
    """Test correlation with NA values using 'complete.obs' mode."""
    x = pd.Series([1, 2, np.nan, 4, 5])
    y = pd.Series([2, 4, 6, 8, 10])
    result = cor(x, y, use="complete.obs")
    assert isinstance(result, float)
    assert not np.isnan(result)


# Tests for trimmed_mean function
def test_trimmed_mean_no_trim():
    """Test trimmed_mean with no trim equals regular mean."""
    data = pd.Series([1, 2, 3, 4, 5])
    result = trimmed_mean(data, trim=0)
    assert result == 3.0


def test_trimmed_mean_with_outliers():
    """Test trimmed_mean is robust to outliers."""
    data = pd.Series([1, 2, 3, 4, 5, 6, 7, 8, 9, 1000])
    regular = mean(data)
    trimmed = trimmed_mean(data, trim=0.1)
    assert trimmed < regular
    assert trimmed < 10


def test_trimmed_mean_25_percent():
    """Test trimmed_mean with 25% trim."""
    data = pd.Series([1, 2, 3, 4, 5, 6, 7, 8])
    result = trimmed_mean(data, trim=0.25)
    # Trims 2 values from each end: [3,4,5,6]
    expected = (3 + 4 + 5 + 6) / 4
    assert result == expected


def test_trimmed_mean_invalid():
    """Test trimmed_mean with invalid trim value."""
    data = pd.Series([1, 2, 3, 4, 5])
    try:
        trimmed_mean(data, trim=0.5)
        assert False, "Should raise ValueError"
    except ValueError:
        pass


# Tests for bowley function
def test_bowley_symmetric():
    """Test Bowley skewness with symmetric data."""
    data = pd.Series([1, 2, 3, 4, 5, 6, 7, 8, 9])
    result = bowley(data)
    assert abs(result) < 0.1  # Near zero for symmetric


def test_bowley_right_skewed():
    """Test Bowley skewness with right-skewed data."""
    data = pd.Series([1, 1, 1, 2, 2, 3, 10, 20, 50])
    result = bowley(data)
    assert result > 0  # Positive for right skew


def test_bowley_left_skewed():
    """Test Bowley skewness with left-skewed data."""
    data = pd.Series([1, 2, 3, 15, 16, 17, 18, 19, 20])
    result = bowley(data)
    assert result < 0  # Negative for left skew


def test_bowley_range():
    """Test Bowley skewness is in valid range."""
    data = pd.Series([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    result = bowley(data)
    assert -1 <= result <= 1


def test_bowley_custom_alpha():
    """Test Bowley skewness with custom alpha (octiles)."""
    data = pd.Series(range(1, 101))
    result = bowley(data, alpha=0.125)
    assert isinstance(result, float)
    assert -1 <= result <= 1


def test_bowley_invalid_alpha():
    """Test Bowley skewness with invalid alpha."""
    data = pd.Series([1, 2, 3, 4, 5])
    try:
        bowley(data, alpha=0.5)
        assert False, "Should raise ValueError"
    except ValueError:
        pass


# Tests for moors function
def test_moors_basic():
    """Test Moors kurtosis with basic data."""
    data = pd.Series(range(1, 101))
    result = moors(data)
    assert isinstance(result, float)


def test_moors_normal_distribution():
    """Test Moors kurtosis with normal distribution."""
    np.random.seed(42)
    data = pd.Series(np.random.normal(0, 1, 10000))
    result = moors(data)
    # Should be close to 1.23 for normal distribution
    assert 1.0 < result < 1.5


def test_moors_leptokurtic():
    """Test Moors kurtosis with heavy-tailed data."""
    np.random.seed(42)
    # t-distribution with low df has heavy tails
    data = pd.Series(np.random.standard_t(df=3, size=10000))
    result = moors(data)
    # Should be > 1.23 for leptokurtic
    assert result > 1.2


def test_moors_uniform():
    """Test Moors kurtosis with uniform distribution."""
    data = pd.Series(np.linspace(0, 100, 1000))
    result = moors(data)
    # Uniform is platykurtic, should be < 1.23
    assert result < 1.3


def test_moors_with_na():
    """Test Moors kurtosis with NA values."""
    data = pd.Series([1, 2, np.nan, 4, 5, 6, 7, 8, 9, 10, 11, 12])
    result = moors(data)
    assert isinstance(result, float)
    assert not np.isnan(result)


def test_moors_constant_data():
    """Test Moors kurtosis with constant data returns NaN."""
    data = pd.Series([5, 5, 5, 5, 5, 5, 5, 5])
    result = moors(data)
    assert np.isnan(result)


# Tests for outliers function
def test_outliers_iqr_basic():
    """Test outliers detection with IQR method."""
    data = pd.Series([1, 2, 3, 4, 5, 6, 7, 8, 9, 100])
    clean, outlier_vals = outliers(data, method="IQR")
    assert isinstance(outlier_vals, pd.Series)
    assert isinstance(clean, pd.Series)
    assert 100 in outlier_vals.values
    assert 100 not in clean.values


def test_outliers_iqr_no_outliers():
    """Test outliers detection when no outliers exist."""
    data = pd.Series([1, 2, 3, 4, 5])
    clean, outlier_vals = outliers(data, method="IQR")
    assert len(outlier_vals) == 0
    assert len(clean) == 5


def test_outliers_std_basic():
    """Test outliers detection with STD method."""
    # Use data where outlier is detectable with 3 SD
    data = pd.Series([10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 100])
    clean, outlier_vals = outliers(data, method="STD")
    assert isinstance(outlier_vals, pd.Series)
    assert 100 in outlier_vals.values


def test_outliers_default_factors():
    """Test outliers uses correct default factors."""
    data = pd.Series([1, 2, 3, 4, 5, 6, 7, 8, 9, 50])
    # IQR default factor is 1.5
    clean_iqr, outlier_iqr = outliers(data, method="IQR")
    # STD default factor is 3
    clean_std, outlier_std = outliers(data, method="STD")
    assert isinstance(outlier_iqr, pd.Series)
    assert isinstance(outlier_std, pd.Series)


def test_outliers_custom_factor():
    """Test outliers with custom factor."""
    data = pd.Series([1, 2, 3, 4, 5, 6, 7, 8, 9, 20])
    # With factor=1, more values should be outliers
    _, outlier_strict = outliers(data, method="IQR", factor=1)
    _, outlier_relaxed = outliers(data, method="IQR", factor=3)
    assert len(outlier_strict) >= len(outlier_relaxed)


def test_outliers_returns_tuple():
    """Test outliers returns tuple with all values when bounds=True."""
    data = pd.Series([1, 2, 3, 4, 5, 6, 7, 8, 9, 100])
    result = outliers(data, method="IQR", bounds=True)
    assert isinstance(result, tuple)
    assert len(result) == 4
    clean, outlier_vals, upper, lower = result
    assert isinstance(clean, pd.Series)
    assert isinstance(outlier_vals, pd.Series)
    assert isinstance(upper, float)
    assert isinstance(lower, float)
    assert lower < upper


def test_outliers_returns_tuple_no_bounds():
    """Test outliers returns tuple without bounds by default."""
    data = pd.Series([1, 2, 3, 4, 5, 6, 7, 8, 9, 100])
    result = outliers(data, method="IQR")
    assert isinstance(result, tuple)
    assert len(result) == 2
    clean, outlier_vals = result
    assert isinstance(clean, pd.Series)
    assert isinstance(outlier_vals, pd.Series)


def test_outliers_val_upper_only():
    """Test outliers with VAL method (upper bound only)."""
    data = pd.Series([1, 2, 3, 4, 5, 60, 70, 80])
    clean, outlier_vals = outliers(data, method="VAL", threshold=50)
    assert len(outlier_vals) == 3
    assert all(v > 50 for v in outlier_vals.values)


def test_outliers_val_both_bounds():
    """Test outliers with VAL method (both bounds)."""
    data = pd.Series([1, 2, 10, 20, 30, 40, 50, 100])
    clean, outlier_vals = outliers(data, method="VAL", threshold=(5, 45))
    assert 1 in outlier_vals.values or 2 in outlier_vals.values  # Below 5
    assert 50 in outlier_vals.values or 100 in outlier_vals.values  # Above 45


def test_outliers_val_no_threshold():
    """Test outliers with VAL method without threshold raises error."""
    data = pd.Series([1, 2, 3, 4, 5])
    try:
        outliers(data, method="VAL")
        assert False, "Should raise ValueError"
    except ValueError:
        pass


def test_outliers_invalid_method():
    """Test outliers with invalid method raises error."""
    data = pd.Series([1, 2, 3, 4, 5])
    try:
        outliers(data, method="INVALID")
        assert False, "Should raise ValueError"
    except ValueError:
        pass
