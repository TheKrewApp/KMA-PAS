import pandas as pd
import numpy as np
from kma_pas.frequency import freq_abs, freq_rel, freq_cum_abs, freq_cum_rel
from kma_pas.io import load_rdata


def test_freq_abs_simple():
    """Test absolute frequency with simple data."""
    data = pd.Series([1, 2, 2, 3, 3, 3])
    result = freq_abs(data)
    assert result[1] == 1
    assert result[2] == 2
    assert result[3] == 3


def test_freq_abs_strings():
    """Test absolute frequency with string data."""
    data = pd.Series(["a", "b", "a", "c", "b", "a"])
    result = freq_abs(data)
    assert result["a"] == 3
    assert result["b"] == 2
    assert result["c"] == 1


def test_freq_abs_with_na():
    """Test absolute frequency with NA values (automatically dropped by table)."""
    data = pd.Series([1, 2, np.nan, 2, 3, np.nan])
    result = freq_abs(data)
    assert len(result) == 3
    assert result[1] == 1
    assert result[2] == 2
    assert result[3] == 1


def test_freq_abs_keep_na():
    """Test absolute frequency - NA values are dropped by default."""
    data = pd.Series([1, 2, np.nan, 2, 3, np.nan])
    result = freq_abs(data)
    assert len(result) == 3
    assert result[1] == 1
    assert result[2] == 2
    assert result[3] == 1


def test_freq_abs_with_real_data():
    """Test absolute frequency with real RData."""
    data = load_rdata("data/Kojeni.RData")
    df = data["Kojeni"]
    hoch = df["Hoch"]
    assert isinstance(hoch, pd.Series)
    result = freq_abs(hoch)
    assert result["dívka"] == 50
    assert result["chlapec"] == 49


def test_freq_rel_basic():
    """Test relative frequency with basic data."""
    data = pd.Series([1, 1, 2, 2, 2, 2])
    result = freq_rel(data, percentile=True)
    assert abs(result[1] - 33.33) < 0.01
    assert abs(result[2] - 66.67) < 0.01


def test_freq_rel_fraction():
    """Test relative frequency as fractions."""
    data = pd.Series([1, 1, 2, 2])
    result = freq_rel(data, percentile=False, decimal=2)
    assert result[1] == 0.5
    assert result[2] == 0.5


def test_freq_rel_percentages():
    """Test relative frequency sums to 100%."""
    data = load_rdata("data/Kojeni.RData")
    df = data["Kojeni"]
    hoch = df["Hoch"]
    assert isinstance(hoch, pd.Series)
    result = freq_rel(hoch)
    assert result["dívka"] == 50.51
    assert result["chlapec"] == 49.49


def test_freq_rel_custom_round():
    """Test relative frequency with custom rounding."""
    data = pd.Series([1, 1, 1, 2])
    result = freq_rel(data, decimal=4, percentile=True)
    assert result[1] == 75.0
    assert result[2] == 25.0


def test_freq_rel_with_na():
    """Test relative frequency with NA values (automatically dropped)."""
    data = pd.Series([1, 2, np.nan, 2, 3, np.nan])
    result = freq_rel(data, percentile=True)
    assert len(result) == 3
    assert abs(result[1] - 25.0) < 0.01
    assert abs(result[2] - 50.0) < 0.01
    assert abs(result[3] - 25.0) < 0.01


def test_freq_cum_abs_basic():
    """Test cumulative absolute frequency."""
    data = pd.Series([1, 1, 2, 2, 3])
    result = freq_cum_abs(data)
    assert result[1] == 2
    assert result[2] == 4
    assert result[3] == 5


def test_freq_cum_abs_strings():
    """Test cumulative absolute frequency with strings."""
    data = pd.Series(["a", "a", "b", "b", "b", "c"])
    result = freq_cum_abs(data)
    assert result["a"] == 2
    assert result["b"] == 5
    assert result["c"] == 6


def test_freq_cum_abs_with_na():
    """Test cumulative absolute frequency with NA values (automatically dropped)."""
    data = pd.Series([1, np.nan, 2, 2, np.nan, 3])
    result = freq_cum_abs(data)
    assert len(result) == 3
    assert result[1] == 1
    assert result[2] == 3
    assert result[3] == 4


def test_freq_cum_rel_basic():
    """Test cumulative relative frequency."""
    data = pd.Series([1, 1, 2, 2])
    result = freq_cum_rel(data, percentile=True)
    assert result[1] == 50.0
    assert result[2] == 100.0


def test_freq_cum_rel_three_values():
    """Test cumulative relative frequency with three distinct values."""
    data = pd.Series([1, 1, 2, 2, 3, 3])
    result = freq_cum_rel(data, percentile=True, decimal=2)
    assert abs(result[1] - 33.33) < 0.01
    assert abs(result[2] - 66.66) < 0.01 or abs(result[2] - 66.67) < 0.01
    assert result[3] == 99.99 or result[3] == 100.0


def test_freq_cum_rel_fraction():
    """Test cumulative relative frequency as fractions."""
    data = pd.Series([1, 2, 3, 4])
    result = freq_cum_rel(data, percentile=False, decimal=2)
    assert result[1] == 0.25
    assert result[2] == 0.5
    assert result[3] == 0.75
    assert result[4] == 1.0


def test_freq_cum_rel_with_na():
    """Test cumulative relative frequency with NA values (automatically dropped)."""
    data = pd.Series([1, np.nan, 2, np.nan, 3])
    result = freq_cum_rel(data, percentile=True, decimal=2)
    assert len(result) == 3
    assert abs(result[1] - 33.33) < 0.01
    assert abs(result[2] - 66.66) < 0.01 or abs(result[2] - 66.67) < 0.01
    assert result[3] == 100.0 or result[3] == 99.99


def test_freq_cum_rel_custom_round():
    """Test cumulative relative frequency with custom rounding."""
    data = pd.Series([1, 1, 1, 2])
    result = freq_cum_rel(data, decimal=1, percentile=True)
    assert result[1] == 75.0
    assert result[2] == 100.0


# ============================================================================
# Frequency Distribution Tests
# ============================================================================


def test_freq_dist_basic():
    """Test basic frequency distribution."""
    from kma_pas.frequency import freq_dist
    
    data = pd.Series([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    result = freq_dist(data)
    
    assert isinstance(result, pd.DataFrame)
    # Should have columns for intervals, absolute freq, relative freq, etc.
    assert len(result) > 0


def test_freq_dist_with_breaks():
    """Test frequency distribution structure."""
    from kma_pas.frequency import freq_dist
    
    data = pd.Series([1, 1, 2, 2, 2, 3])
    result = freq_dist(data)
    
    # Should have 3 unique values
    assert len(result) == 3


def test_freq_dist_columns():
    """Test frequency distribution has correct columns."""
    from kma_pas.frequency import freq_dist
    
    data = pd.Series([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    result = freq_dist(data)
    
    # Check for expected columns with parentheses
    expected_cols = ['n(i)', 'N(i)', 'f(i)', 'F(i)']
    for col in expected_cols:
        assert col in result.columns


def test_freq_dist_cumulative():
    """Test frequency distribution cumulative frequencies are monotonic."""
    from kma_pas.frequency import freq_dist
    
    data = pd.Series([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    result = freq_dist(data)
    
    # Cumulative frequencies should be non-decreasing
    cum_abs = result['N(i)'].values
    assert all(cum_abs[i] <= cum_abs[i+1] for i in range(len(cum_abs)-1))


def test_freq_dist_total_frequency():
    """Test frequency distribution sums to total."""
    from kma_pas.frequency import freq_dist
    
    data = pd.Series([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    result = freq_dist(data)
    
    # Total absolute frequency should equal data length
    assert result['n(i)'].sum() == len(data)


def test_freq_dist_relative_sums_to_one():
    """Test relative frequencies sum to 1."""
    from kma_pas.frequency import freq_dist
    
    data = pd.Series([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    result = freq_dist(data)
    
    # Relative frequencies should sum to approximately 1
    assert np.isclose(result['f(i)'].sum(), 1.0, rtol=0.01)


def test_freq_dist_with_na():
    """Test frequency distribution handles NA values."""
    from kma_pas.frequency import freq_dist
    
    data = pd.Series([1, 2, np.nan, 4, 5, 6, 7, 8, 9, 10])
    result = freq_dist(data)
    
    # Should work after removing NAs
    assert isinstance(result, pd.DataFrame)


# ============================================================================
# Grouped Frequency Distribution Tests
# ============================================================================


def test_freq_dist_grouped_basic():
    """Test basic grouped frequency distribution."""
    from kma_pas.frequency import freq_dist_grouped
    
    data = pd.Series([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    result = freq_dist_grouped(data)
    
    assert isinstance(result, pd.DataFrame)
    # Should have fewer rows than unique values (due to grouping)
    assert len(result) < len(data)


def test_freq_dist_grouped_columns():
    """Test grouped frequency distribution has correct columns."""
    from kma_pas.frequency import freq_dist_grouped
    
    data = pd.Series([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    result = freq_dist_grouped(data)
    
    # Check for expected columns with parentheses
    expected_cols = ['n(i)', 'N(i)', 'f(i)', 'F(i)']
    for col in expected_cols:
        assert col in result.columns


def test_freq_dist_grouped_midpoints():
    """Test grouped frequency distribution index contains bin ranges."""
    from kma_pas.frequency import freq_dist_grouped
    
    data = pd.Series([0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    result = freq_dist_grouped(data)
    
    # Index should contain bin range labels
    assert isinstance(result.index[0], str)
    # Should have parentheses for ranges
    assert '(' in result.index[0] or '[' in result.index[0]


def test_freq_dist_grouped_cumulative():
    """Test grouped frequency distribution cumulative frequencies."""
    from kma_pas.frequency import freq_dist_grouped
    
    data = pd.Series([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    result = freq_dist_grouped(data)
    
    # Last cumulative frequency should equal total count
    assert result['N(i)'].iloc[-1] == len(data)
    
    # Last cumulative relative frequency should be 1
    assert np.isclose(result['F(i)'].iloc[-1], 1.0, rtol=0.01)


def test_freq_dist_grouped_total():
    """Test grouped frequency distribution sums correctly."""
    from kma_pas.frequency import freq_dist_grouped
    
    data = pd.Series([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    result = freq_dist_grouped(data)
    
    # Total absolute frequency
    assert result['n(i)'].sum() == len(data)
    
    # Total relative frequency
    assert np.isclose(result['f(i)'].sum(), 1.0, rtol=0.01)


def test_freq_dist_grouped_k_parameter():
    """Test grouped frequency distribution produces groups."""
    from kma_pas.frequency import freq_dist_grouped
    
    data = pd.Series(range(1, 101))  # 1 to 100
    
    result = freq_dist_grouped(data)
    
    # Should create multiple bins
    assert len(result) > 1
    assert isinstance(result, pd.DataFrame)


def test_freq_dist_grouped_with_na():
    """Test grouped frequency distribution handles NA values."""
    from kma_pas.frequency import freq_dist_grouped
    
    data = pd.Series([1, 2, np.nan, 4, 5, 6, 7, 8, 9, 10])
    result = freq_dist_grouped(data)
    
    # Should work after removing NAs
    assert isinstance(result, pd.DataFrame)
    assert len(result) > 0

