"""Tests for statistical testing functions (testing.py)."""

import pytest
import numpy as np
import pandas as pd
from scipy import stats

from kma_pas.testing import (
    shapiro_test,
    t_test,
    var_test,
    ks_test,
    lillie_test,
    anderson_test,
    wilcox_test,
    chi2_test,
    cramers_v,
)


# ============================================================================
# Shapiro-Wilk Test
# ============================================================================

def test_shapiro_test_normal(capsys):
    """Test Shapiro-Wilk test on normal data."""
    np.random.seed(42)
    data = pd.Series(np.random.normal(0, 1, 100))
    stat, p = shapiro_test(data)
    
    # Should not reject normality for normal data
    assert p > 0.05
    assert 0 <= stat <= 1
    
    # Check printed output
    captured = capsys.readouterr()
    assert "Shapiro-Wilk normality test" in captured.out
    assert "W =" in captured.out


def test_shapiro_test_non_normal(capsys):
    """Test Shapiro-Wilk test on non-normal data."""
    # Exponential data - clearly non-normal
    np.random.seed(42)
    data = pd.Series(np.random.exponential(1, 100))
    stat, p = shapiro_test(data)
    
    # Should reject normality for exponential data
    assert p < 0.05
    assert 0 <= stat <= 1


def test_shapiro_test_small_sample():
    """Test Shapiro-Wilk test with small sample."""
    data = pd.Series([1, 2, 3, 4, 5])
    stat, p = shapiro_test(data)
    
    # Should work with n >= 3
    assert isinstance(stat, float)
    assert isinstance(p, float)


def test_shapiro_test_too_small():
    """Test Shapiro-Wilk test with too small sample."""
    data = pd.Series([1, 2])
    
    with pytest.raises(ValueError, match="at least 3"):
        shapiro_test(data)


# ============================================================================
# One-Sample t-test
# ============================================================================

def test_t_test_one_sample_basic():
    """Test one-sample t-test."""
    data = pd.Series([10, 12, 11, 13, 12, 11, 14, 10, 11, 12])
    result = t_test(data, mu=10)
    
    assert "statistic" in result
    assert "p_value" in result
    assert "conf_int" in result
    assert isinstance(result["statistic"], float)
    assert isinstance(result["p_value"], float)


def test_t_test_one_sample_reject_h0():
    """Test one-sample t-test that should reject H0."""
    # Data clearly different from mu=0
    data = pd.Series([10, 11, 12, 13, 14, 15, 16, 17, 18, 19])
    result = t_test(data, mu=0)
    
    # Should strongly reject H0: mu = 0
    assert result["p_value"] < 0.001


def test_t_test_one_sample_fail_reject():
    """Test one-sample t-test that should not reject H0."""
    # Data centered around mu=10
    np.random.seed(42)
    data = pd.Series(np.random.normal(10, 0.5, 100))
    result = t_test(data, mu=10)
    
    # Should not reject H0: mu = 10
    assert result["p_value"] > 0.05


def test_t_test_one_sample_greater():
    """Test one-sample t-test with alternative='greater'."""
    data = pd.Series([15, 16, 17, 18, 19, 20])
    result = t_test(data, mu=10, alternative="greater")
    
    # Mean is clearly > 10
    assert result["p_value"] < 0.05


def test_t_test_one_sample_less():
    """Test one-sample t-test with alternative='less'."""
    data = pd.Series([1, 2, 3, 4, 5, 6])
    result = t_test(data, mu=10, alternative="less")
    
    # Mean is clearly < 10
    assert result["p_value"] < 0.05


# ============================================================================
# Two-Sample t-test
# ============================================================================

def test_t_test_two_sample_basic():
    """Test two-sample t-test."""
    group1 = pd.Series([10, 12, 11, 13, 12])
    group2 = pd.Series([8, 9, 10, 7, 9])
    result = t_test(group1, group2)
    
    assert "statistic" in result
    assert "p_value" in result
    assert isinstance(result["estimate"], tuple)
    assert len(result["estimate"]) == 2


def test_t_test_two_sample_equal_means():
    """Test two-sample t-test with equal means."""
    np.random.seed(42)
    group1 = pd.Series(np.random.normal(10, 2, 50))
    group2 = pd.Series(np.random.normal(10, 2, 50))
    result = t_test(group1, group2)
    
    # Should not reject H0: means are equal
    assert result["p_value"] > 0.05


def test_t_test_two_sample_different_means():
    """Test two-sample t-test with different means."""
    np.random.seed(42)
    group1 = pd.Series(np.random.normal(10, 1, 100))
    group2 = pd.Series(np.random.normal(15, 1, 100))
    result = t_test(group1, group2)
    
    # Should reject H0: means are different
    assert result["p_value"] < 0.001


def test_t_test_welch():
    """Test Welch's t-test (unequal variances)."""
    group1 = pd.Series([10, 12, 11, 13, 12])
    group2 = pd.Series([8, 9, 10, 7, 9])
    result = t_test(group1, group2, var_equal=False)
    
    assert "Welch" in result["method"]
    assert "statistic" in result


# ============================================================================
# Paired t-test
# ============================================================================

def test_t_test_paired():
    """Test paired t-test."""
    before = pd.Series([120, 135, 128, 142, 138, 125, 130, 145])
    after = pd.Series([115, 130, 125, 138, 135, 120, 128, 140])
    result = t_test(before, after, paired=True)
    
    # Before should be higher than after
    assert result["statistic"] > 0
    assert "statistic" in result


def test_t_test_paired_length_mismatch():
    """Test paired t-test with mismatched lengths."""
    before = pd.Series([120, 135, 128])
    after = pd.Series([115, 130])
    
    with pytest.raises(ValueError, match="same length"):
        t_test(before, after, paired=True)


# ============================================================================
# F-test for Variance
# ============================================================================

def test_var_test_equal_variances():
    """Test F-test with equal variances."""
    np.random.seed(42)
    group1 = pd.Series(np.random.normal(10, 2, 100))
    group2 = pd.Series(np.random.normal(15, 2, 100))
    result = var_test(group1, group2)
    
    # Should not reject H0: variances are equal
    assert result["p_value"] > 0.05


def test_var_test_different_variances():
    """Test F-test with different variances."""
    np.random.seed(42)
    group1 = pd.Series(np.random.normal(10, 1, 100))
    group2 = pd.Series(np.random.normal(10, 5, 100))
    result = var_test(group1, group2)
    
    # Should reject H0: variances are different
    assert result["p_value"] < 0.05


def test_var_test_components():
    """Test F-test returns correct components."""
    group1 = pd.Series([1, 2, 3, 4, 5])
    group2 = pd.Series([2, 4, 6, 8, 10])
    result = var_test(group1, group2)
    
    assert "statistic" in result
    assert "p_value" in result
    assert "conf_int" in result
    assert "estimate" in result
    assert "df" in result
    assert len(result["df"]) == 2


# ============================================================================
# Kolmogorov-Smirnov Test
# ============================================================================

def test_ks_test_normal():
    """Test KS test against normal distribution."""
    np.random.seed(42)
    data = pd.Series(np.random.normal(0, 1, 100))
    stat, p = ks_test(data, "norm")
    
    # Should not reject normality for normal data
    assert p > 0.05
    assert 0 <= stat <= 1


def test_ks_test_non_normal():
    """Test KS test against normal distribution with non-normal data."""
    np.random.seed(42)
    data = pd.Series(np.random.exponential(1, 100))
    stat, p = ks_test(data, "norm")
    
    # Should reject normality for exponential data
    assert p < 0.05


def test_ks_test_uniform():
    """Test KS test against uniform distribution."""
    np.random.seed(42)
    data = pd.Series(np.random.uniform(0, 1, 100))
    stat, p = ks_test(data, "uniform")
    
    # Should not reject uniformity for uniform data
    assert p > 0.05


def test_ks_test_two_sample():
    """Test two-sample KS test."""
    np.random.seed(42)
    sample1 = pd.Series(np.random.normal(0, 1, 50))
    sample2 = pd.Series(np.random.normal(0, 1, 50))
    stat, p = ks_test(sample1, sample2)
    
    # Should not reject H0: same distribution
    assert p > 0.05


def test_ks_test_two_sample_different():
    """Test two-sample KS test with different distributions."""
    np.random.seed(42)
    sample1 = pd.Series(np.random.normal(0, 1, 100))
    sample2 = pd.Series(np.random.normal(5, 1, 100))
    stat, p = ks_test(sample1, sample2)
    
    # Should reject H0: distributions are different
    assert p < 0.001


# ============================================================================
# Lilliefors Test
# ============================================================================

def test_lillie_test_normal(capsys):
    """Test Lilliefors test on normal data."""
    np.random.seed(42)
    data = pd.Series(np.random.normal(0, 1, 100))
    stat, p = lillie_test(data)
    
    # Should not reject normality
    assert p > 0.05
    assert 0 <= stat <= 1
    
    # Check printed output
    captured = capsys.readouterr()
    assert "Lilliefors" in captured.out


def test_lillie_test_non_normal():
    """Test Lilliefors test on non-normal data."""
    np.random.seed(42)
    data = pd.Series(np.random.exponential(1, 100))
    stat, p = lillie_test(data)
    
    # Should reject normality
    assert p < 0.05


def test_lillie_test_too_small():
    """Test Lilliefors test with too small sample."""
    data = pd.Series([1, 2, 3, 4])
    
    with pytest.raises(ValueError, match="at least 5"):
        lillie_test(data)


# ============================================================================
# Anderson-Darling Test
# ============================================================================

def test_anderson_test_normal(capsys):
    """Test Anderson-Darling test on normal data."""
    np.random.seed(42)
    data = pd.Series(np.random.normal(0, 1, 100))
    result = anderson_test(data)
    
    # Should not reject normality at 5% level
    assert result["p_value"] > 0.05
    assert "statistic" in result
    assert "critical_values" in result
    assert "significance_levels" in result
    
    # Check printed output
    captured = capsys.readouterr()
    assert "Anderson-Darling" in captured.out


def test_anderson_test_non_normal():
    """Test Anderson-Darling test on non-normal data."""
    np.random.seed(42)
    # Create strongly skewed data
    data = pd.Series(np.random.exponential(1, 100))
    result = anderson_test(data)
    
    # Should reject normality
    assert result["p_value"] < 0.05


def test_anderson_test_with_params():
    """Test Anderson-Darling test with specified parameters."""
    np.random.seed(42)
    data = pd.Series(np.random.normal(5, 2, 100))
    result = anderson_test(data, mean=5, sd=2)
    
    assert "statistic" in result
    assert "p_value" in result


def test_anderson_test_too_small():
    """Test Anderson-Darling test with too small sample."""
    data = pd.Series([1, 2, 3, 4, 5, 6, 7])
    
    with pytest.raises(ValueError, match="at least 8"):
        anderson_test(data)


# ============================================================================
# Wilcoxon Test
# ============================================================================

def test_wilcox_test_one_sample():
    """Test one-sample Wilcoxon signed rank test."""
    data = pd.Series([12, 15, 18, 21, 24, 19, 16])
    result = wilcox_test(data, mu=20)
    
    assert "statistic" in result
    assert "p_value" in result
    assert "method" in result
    assert "Wilcoxon" in result["method"]


def test_wilcox_test_one_sample_less():
    """Test one-sample Wilcoxon test with alternative='less'."""
    data = pd.Series([5, 6, 7, 8, 9, 10])
    result = wilcox_test(data, mu=20, alternative="less")
    
    # Median clearly < 20
    assert result["p_value"] < 0.05


def test_wilcox_test_two_sample():
    """Test two-sample Wilcoxon rank sum test (Mann-Whitney U)."""
    group1 = pd.Series([23, 25, 27, 29, 31])
    group2 = pd.Series([18, 20, 22, 24, 26])
    result = wilcox_test(group1, group2)
    
    assert "statistic" in result
    assert "p_value" in result


def test_wilcox_test_two_sample_same_median():
    """Test two-sample Wilcoxon with same median."""
    np.random.seed(42)
    group1 = pd.Series(np.random.normal(10, 2, 50))
    group2 = pd.Series(np.random.normal(10, 2, 50))
    result = wilcox_test(group1, group2)
    
    # Should not reject H0: medians are equal
    assert result["p_value"] > 0.05


def test_wilcox_test_paired():
    """Test paired Wilcoxon signed rank test."""
    before = pd.Series([120, 135, 128, 142, 138])
    after = pd.Series([115, 130, 125, 138, 135])
    result = wilcox_test(before, after, paired=True)
    
    assert "statistic" in result
    assert "p_value" in result


def test_wilcox_test_paired_length_mismatch():
    """Test paired Wilcoxon test with mismatched lengths."""
    before = pd.Series([120, 135, 128])
    after = pd.Series([115, 130])
    
    with pytest.raises(ValueError, match="same length"):
        wilcox_test(before, after, paired=True)


# ============================================================================
# Edge Cases and Integration Tests
# ============================================================================

def test_t_test_with_na():
    """Test t-test handles NA values correctly."""
    data = pd.Series([10, 12, np.nan, 13, 12, 11])
    result = t_test(data, mu=10)
    
    # Should work after removing NAs
    assert "statistic" in result
    assert not np.isnan(result["statistic"])


def test_shapiro_test_series_with_name(capsys):
    """Test Shapiro test uses series name in output."""
    data = pd.Series([1, 2, 3, 4, 5], name="test_data")
    shapiro_test(data)
    
    captured = capsys.readouterr()
    assert "test_data" in captured.out


def test_var_test_alternative_greater():
    """Test F-test with alternative='greater'."""
    group1 = pd.Series([1, 2, 3, 4, 5])
    group2 = pd.Series([1, 1.5, 2, 2.5, 3])
    result = var_test(group1, group2, alternative="greater")
    
    assert "statistic" in result
    assert "p_value" in result


def test_var_test_alternative_less():
    """Test F-test with alternative='less'."""
    group1 = pd.Series([1, 1.5, 2, 2.5, 3])
    group2 = pd.Series([1, 2, 3, 4, 5])
    result = var_test(group1, group2, alternative="less")
    
    assert "statistic" in result
    assert "p_value" in result


def test_comparison_t_vs_wilcox():
    """Compare t-test and Wilcoxon test on same data."""
    np.random.seed(42)
    data = pd.Series(np.random.normal(10, 2, 30))

    t_result = t_test(data, mu=10)
    w_result = wilcox_test(data, mu=10)

    # Both should give similar conclusions for normal data
    # (both should not reject H0: location = 10)
    assert t_result["p_value"] > 0.05
    assert w_result["p_value"] > 0.05


# Tests for chi2_test
def test_chi2_test_independent(capsys):
    """Test chi2_test with independent variables."""
    # Create a table where variables are roughly independent
    data = pd.DataFrame(
        [[10, 10, 10], [10, 10, 10], [10, 10, 10]],
        index=["A", "B", "C"],
        columns=["X", "Y", "Z"],
    )
    result = chi2_test(data)

    assert "statistic" in result
    assert "p_value" in result
    assert "dof" in result
    assert "expected" in result
    assert result["p_value"] > 0.05  # Should not reject independence


def test_chi2_test_dependent(capsys):
    """Test chi2_test with dependent variables."""
    # Create a table with clear dependency (diagonal dominance)
    data = pd.DataFrame(
        [[50, 1, 1], [1, 50, 1], [1, 1, 50]],
        index=["A", "B", "C"],
        columns=["X", "Y", "Z"],
    )
    result = chi2_test(data)

    assert result["p_value"] < 0.05  # Should reject independence


def test_chi2_test_returns_expected(capsys):
    """Test chi2_test returns expected frequencies."""
    data = pd.DataFrame(
        [[10, 20], [30, 40]],
        index=["A", "B"],
        columns=["X", "Y"],
    )
    result = chi2_test(data)

    assert isinstance(result["expected"], pd.DataFrame)
    assert result["expected"].shape == data.shape


def test_chi2_test_dof(capsys):
    """Test chi2_test degrees of freedom calculation."""
    # dof = (rows - 1) * (cols - 1)
    data = pd.DataFrame(
        [[10, 20, 30], [40, 50, 60]],
        index=["A", "B"],
        columns=["X", "Y", "Z"],
    )
    result = chi2_test(data)

    # (2-1) * (3-1) = 2
    assert result["dof"] == 2


# Tests for cramers_v
def test_cramers_v_independent(capsys):
    """Test cramers_v with independent variables."""
    data = pd.DataFrame(
        [[10, 10, 10], [10, 10, 10], [10, 10, 10]],
        index=["A", "B", "C"],
        columns=["X", "Y", "Z"],
    )
    result = cramers_v(data)

    assert isinstance(result, float)
    assert result < 0.1  # Negligible association


def test_cramers_v_strong_association(capsys):
    """Test cramers_v with strong association."""
    # Perfect diagonal association
    data = pd.DataFrame(
        [[50, 0, 0], [0, 50, 0], [0, 0, 50]],
        index=["A", "B", "C"],
        columns=["X", "Y", "Z"],
    )
    result = cramers_v(data)

    assert result > 0.9  # Should be very high (close to 1)


def test_cramers_v_range(capsys):
    """Test cramers_v is in valid range [0, 1]."""
    data = pd.DataFrame(
        [[5, 15, 10], [20, 10, 5], [15, 5, 20]],
        index=["A", "B", "C"],
        columns=["X", "Y", "Z"],
    )
    result = cramers_v(data)

    assert 0 <= result <= 1


def test_cramers_v_2x2_table(capsys):
    """Test cramers_v with 2x2 table."""
    data = pd.DataFrame(
        [[30, 10], [10, 30]],
        index=["A", "B"],
        columns=["X", "Y"],
    )
    result = cramers_v(data)

    assert isinstance(result, float)
    assert result > 0.3  # Should show moderate association
