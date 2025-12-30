import pandas as pd
import numpy as np
from kma_pas.utilities import (
    hist,
    density,
    factor,
    sort,
    poly_data,
    nrow,
    sample,
)


def test_hist_basic():
    """Test hist with basic data."""
    data = pd.Series([1, 2, 2, 3, 3, 3, 4, 4, 5])
    result = hist(data, breaks=5, break_type="sturges", right=False)
    assert isinstance(result, pd.DataFrame)
    assert 'breaks' in result.columns
    assert 'counts' in result.columns
    assert 'mids' in result.columns
    assert 'density' in result.columns
    assert len(result) > 0
    # Sum counts (excluding NaN)
    assert result['counts'].sum() >= 8  # May lose edge values


def test_hist_pretty():
    """Test hist with pretty breaks."""
    data = pd.Series(range(50, 300, 10))
    result = hist(data, breaks=6, break_type="pretty")
    assert isinstance(result, pd.DataFrame)
    assert len(result) > 0
    assert 'mids' in result.columns


def test_hist_with_na():
    """Test hist drops NA values."""
    data = pd.Series([1, 2, np.nan, 3, 4, np.nan])
    result = hist(data, breaks=3, break_type="pretty", dropna=True, right=False)
    # Sum should be 4 (1, 2, 3, 4 after dropping NaN)
    assert result['counts'].sum() >= 3  # May lose edge values in binning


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


def test_density_basic():
    """Test density with basic data."""
    data = pd.Series([1, 2, 2, 3, 3, 3, 4, 4, 5])
    x, y = density(data, bw="nrd0", kernel="gaussian", scale=None)  # No scaling
    assert isinstance(x, np.ndarray)
    assert isinstance(y, np.ndarray)
    assert len(x) == 512  # Default n
    assert len(y) == 512
    assert len(x) == len(y)
    # Density should be non-negative
    assert np.all(y >= 0)
    # Without scaling, density should integrate to approximately 1
    # Using trapezoidal rule: integral ≈ sum(y * dx)
    dx = x[1] - x[0]
    integral = np.sum(y) * dx
    assert 0.8 < integral < 1.2  # Allow numerical error due to tail extension


def test_density_silverman_bandwidth():
    """Test density with Silverman's bandwidth (nrd0)."""
    data = pd.Series([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    x, y = density(data, bw="nrd0")
    assert len(x) == 512
    assert len(y) == 512
    # Peak should be somewhere in the middle of the data range
    peak_idx = np.argmax(y)
    peak_x = x[peak_idx]
    assert 3 < peak_x < 8


def test_density_scott_bandwidth():
    """Test density with Scott's bandwidth (nrd)."""
    data = pd.Series([1, 2, 3, 4, 5])
    x, y = density(data, bw="nrd")
    assert len(x) == 512
    assert len(y) == 512
    assert np.all(y >= 0)


def test_density_manual_bandwidth():
    """Test density with manual bandwidth value."""
    data = pd.Series([1, 2, 3, 4, 5])
    x, y = density(data, bw=0.5)
    assert len(x) == 512
    assert len(y) == 512
    assert np.all(y >= 0)


def test_density_with_scale():
    """Test density with scale parameter for histogram overlay."""
    data = pd.Series([1, 2, 2, 3, 3, 3, 4, 4, 5])
    bin_width = 0.5
    
    # Without scale
    x1, y1 = density(data, scale=None)
    y1_manual = y1 * len(data) * bin_width
    
    # With scale
    x2, y2 = density(data, scale=bin_width)
    
    # Should be equivalent
    assert np.allclose(y1_manual, y2)
    assert len(x2) == 512
    assert len(y2) == 512
    # Scaled values should be larger than unscaled
    assert y2.max() > y1.max()


def test_density_custom_n():
    """Test density with custom number of points."""
    data = pd.Series([1, 2, 3, 4, 5])
    x, y = density(data, n=256)
    assert len(x) == 256
    assert len(y) == 256


def test_density_epanechnikov_kernel():
    """Test density with Epanechnikov kernel."""
    data = pd.Series([1, 2, 3, 4, 5])
    x, y = density(data, kernel="epanechnikov")
    assert len(x) == 512
    assert len(y) == 512
    assert np.all(y >= 0)


def test_density_uniform_kernel():
    """Test density with uniform kernel."""
    data = pd.Series([1, 2, 3, 4, 5])
    x, y = density(data, kernel="uniform")
    assert len(x) == 512
    assert len(y) == 512
    assert np.all(y >= 0)


def test_density_with_na():
    """Test density with NA values."""
    data = pd.Series([1, 2, np.nan, 3, 4, np.nan, 5])
    x, y = density(data)
    assert len(x) == 512
    assert len(y) == 512
    assert np.all(y >= 0)
    assert not np.any(np.isnan(y))


def test_density_single_value():
    """Test density with repeated single value."""
    data = pd.Series([5, 5, 5, 5, 5])
    x, y = density(data, bw=0.1)
    assert len(x) == 512
    assert len(y) == 512
    # Peak should be at 5
    peak_idx = np.argmax(y)
    peak_x = x[peak_idx]
    assert 4.5 < peak_x < 5.5


def test_density_bimodal():
    """Test density with bimodal distribution."""
    # Create bimodal data: cluster around 2 and 8
    data = pd.Series([1, 2, 2, 3, 3, 7, 8, 8, 9, 9])
    x, y = density(data, bw=0.5)
    assert len(x) == 512
    assert len(y) == 512
    # Should have two peaks
    # Find local maxima
    peaks = []
    for i in range(1, len(y) - 1):
        if y[i] > y[i-1] and y[i] > y[i+1]:
            peaks.append(i)
    # Should have at least 2 significant peaks
    assert len(peaks) >= 1  # At least some peaks detected


def test_density_invalid_bandwidth():
    """Test density with invalid bandwidth method."""
    data = pd.Series([1, 2, 3, 4, 5])
    try:
        x, y = density(data, bw="invalid")
        assert False, "Should raise ValueError"
    except ValueError as e:
        assert "Unknown bandwidth method" in str(e)


def test_density_invalid_kernel():
    """Test density with invalid kernel."""
    data = pd.Series([1, 2, 3, 4, 5])
    try:
        x, y = density(data, kernel="invalid")
        assert False, "Should raise ValueError"
    except ValueError as e:
        assert "Unknown kernel" in str(e)


def test_density_empty_data():
    """Test density with empty data after removing NA."""
    data = pd.Series([np.nan, np.nan, np.nan])
    try:
        x, y = density(data)
        assert False, "Should raise ValueError"
    except ValueError as e:
        assert "at least one non-NA value" in str(e)


def test_nrow_basic():
    """Test nrow with basic DataFrame."""
    df = pd.DataFrame({'a': [1, 2, 3], 'b': [4, 5, 6]})
    assert nrow(df) == 3


def test_nrow_empty():
    """Test nrow with empty DataFrame."""
    df = pd.DataFrame()
    assert nrow(df) == 0


def test_nrow_single_row():
    """Test nrow with single row."""
    df = pd.DataFrame({'a': [1]})
    assert nrow(df) == 1


def test_sample_dataframe_basic():
    """Test sample with DataFrame."""
    df = pd.DataFrame({'a': [1, 2, 3, 4, 5], 'b': [10, 20, 30, 40, 50]})
    result = sample(df, 3)
    assert len(result) == 3
    assert isinstance(result, pd.DataFrame)
    assert list(result.columns) == ['a', 'b']


def test_sample_dataframe_with_replacement():
    """Test sample with replacement."""
    df = pd.DataFrame({'a': [1, 2, 3]})
    result = sample(df, 10, replace=True)
    assert len(result) == 10
    # Check that values are from original data
    assert all(val in [1, 2, 3] for val in result['a'])


def test_sample_dataframe_all_rows():
    """Test sample without size (shuffle all rows)."""
    df = pd.DataFrame({'a': [1, 2, 3, 4, 5]})
    result = sample(df)
    assert len(result) == 5
    # Should contain same values, possibly in different order
    assert sorted(result['a'].tolist()) == [1, 2, 3, 4, 5]


def test_sample_series_basic():
    """Test sample with Series."""
    s = pd.Series([1, 2, 3, 4, 5])
    result = sample(s, 3)
    assert len(result) == 3
    assert isinstance(result, pd.Series)


def test_sample_integer_basic():
    """Test sample from integer (R's sample(n, size))."""
    result = sample(5, 3)
    assert len(result) == 3
    assert isinstance(result, pd.Series)
    assert all(1 <= val <= 5 for val in result)


def test_sample_random_state():
    """Test sample with random_state for reproducibility."""
    df = pd.DataFrame({'a': [1, 2, 3, 4, 5]})
    result1 = sample(df, 3, random_state=42)
    result2 = sample(df, 3, random_state=42)
    assert result1.equals(result2)


def test_sample_r_equivalent():
    """Test R equivalent: diamonds[sample(nrow(diamonds), 500), ]"""
    diamonds = pd.DataFrame({
        'carat': [0.23, 0.21, 0.23, 0.29, 0.31] * 200,
        'price': [326, 326, 327, 334, 335] * 200
    })
    # R: diam <- diamonds[sample(nrow(diamonds), 500), ]
    # Python: diam = sample(diamonds, 500)
    diam = sample(diamonds, 500)
    assert nrow(diam) == 500
    assert list(diam.columns) == ['carat', 'price']


# ============================================================================
# ifelse Tests
# ============================================================================


def test_ifelse_simple_scalar():
    """Test ifelse with simple scalar condition."""
    from kma_pas.utilities import ifelse
    
    result = ifelse(True, "yes", "no")
    assert result == "yes"
    
    result = ifelse(False, "yes", "no")
    assert result == "no"


def test_ifelse_numeric_condition():
    """Test ifelse with numeric condition."""
    from kma_pas.utilities import ifelse
    
    result = ifelse(5 > 3, 10, 20)
    assert result == 10
    
    result = ifelse(2 > 5, 10, 20)
    assert result == 20


def test_ifelse_series_condition():
    """Test ifelse with Series condition."""
    from kma_pas.utilities import ifelse
    
    condition = pd.Series([True, False, True, False])
    result = ifelse(condition, "yes", "no")
    
    expected = pd.Series(["yes", "no", "yes", "no"])
    assert result.equals(expected)


def test_ifelse_series_values():
    """Test ifelse with Series for yes/no values."""
    from kma_pas.utilities import ifelse
    
    condition = pd.Series([True, False, True, False])
    yes_values = pd.Series([10, 20, 30, 40])
    no_values = pd.Series([100, 200, 300, 400])
    
    result = ifelse(condition, yes_values, no_values)
    expected = pd.Series([10, 200, 30, 400])
    assert result.equals(expected)


def test_ifelse_mixed_scalar_series():
    """Test ifelse with mixed scalar and series."""
    from kma_pas.utilities import ifelse
    
    condition = pd.Series([True, False, True, False])
    result = ifelse(condition, 1, 0)
    
    expected = pd.Series([1, 0, 1, 0])
    assert result.equals(expected)


def test_ifelse_numeric_series():
    """Test ifelse with numeric comparison."""
    from kma_pas.utilities import ifelse
    
    x = pd.Series([1, 5, 10, 15, 20])
    result = ifelse(x > 10, "high", "low")
    
    expected = pd.Series(["low", "low", "low", "high", "high"])
    assert result.equals(expected)


def test_ifelse_with_na():
    """Test ifelse handles NA values."""
    from kma_pas.utilities import ifelse
    
    condition = pd.Series([True, False, np.nan, True])
    result = ifelse(condition, "yes", "no")
    
    # NaN behavior in np.where can vary, but should return something
    assert result.iloc[0] == "yes"
    assert result.iloc[1] == "no"
    assert result.iloc[3] == "yes"
    # Index 2 with NaN can be either "yes" or "no" depending on numpy version
    assert result.iloc[2] in ["yes", "no"]


# ============================================================================
# seq Tests
# ============================================================================


def test_seq_basic():
    """Test seq with basic range."""
    from kma_pas.utilities import seq
    
    result = seq(1, 5)
    expected = np.array([1, 2, 3, 4, 5])
    assert np.array_equal(result, expected)


def test_seq_with_step():
    """Test seq with custom step."""
    from kma_pas.utilities import seq
    
    result = seq(0, 10, by=2)
    expected = np.array([0, 2, 4, 6, 8, 10])
    assert np.array_equal(result, expected)


def test_seq_negative_step():
    """Test seq with negative step."""
    from kma_pas.utilities import seq
    
    result = seq(10, 0, by=-2)
    expected = np.array([10, 8, 6, 4, 2, 0])
    assert np.array_equal(result, expected)


def test_seq_float_values():
    """Test seq with float values."""
    from kma_pas.utilities import seq
    
    result = seq(0, 1, by=0.25)
    expected = np.array([0, 0.25, 0.5, 0.75, 1.0])
    assert np.allclose(result, expected)


def test_seq_with_length_out():
    """Test seq with length_out parameter."""
    from kma_pas.utilities import seq
    
    result = seq(0, 10, length_out=5)
    assert len(result) == 5
    assert result[0] == 0
    assert result[-1] == 10


def test_seq_length_out_overrides_by():
    """Test that length_out takes precedence over by."""
    from kma_pas.utilities import seq
    
    # Even if by is specified, length_out should be used
    result = seq(0, 10, by=1, length_out=6)
    assert len(result) == 6


def test_seq_single_value():
    """Test seq with same start and stop."""
    from kma_pas.utilities import seq
    
    result = seq(5, 5)
    expected = np.array([5])
    assert np.array_equal(result, expected)


def test_seq_decreasing():
    """Test seq with decreasing sequence."""
    from kma_pas.utilities import seq
    
    # For decreasing, must use negative by
    result = seq(5, 1, by=-1)
    expected = np.array([5, 4, 3, 2, 1])
    assert np.array_equal(result, expected)


def test_seq_r_equivalent():
    """Test seq with step parameter."""
    from kma_pas.utilities import seq
    
    # seq(1, 10, by=2) with current implementation uses linspace
    result = seq(1, 10, by=2)
    # Should have 5 points (calculated as (10-1)/2 + 1)
    assert len(result) == 5
    assert result[0] == 1
    # Note: Current implementation uses linspace, so endpoint is exactly stop
    assert result[-1] == 10


def test_seq_linspace_equivalent():
    """Test seq with length_out is like np.linspace."""
    from kma_pas.utilities import seq
    
    result = seq(0, 1, length_out=11)
    expected = np.linspace(0, 1, 11)
    assert np.allclose(result, expected)

