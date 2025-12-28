import pandas as pd
import numpy as np
from kma_pas.math import (
    log,
    log10,
    log2,
    sqrt,
    pow,
    exp,
    abs,
    round,
    floor,
    ceil,
    reciprocal,
)


def test_log_natural():
    """Test natural logarithm (base e)."""
    data = pd.Series([1, np.e, np.e**2, np.e**3])
    result = log(data)
    expected = pd.Series([0.0, 1.0, 2.0, 3.0])
    assert np.allclose(result, expected)


def test_log_base10():
    """Test logarithm base 10."""
    data = pd.Series([1, 10, 100, 1000])
    result = log(data, base=10)
    expected = pd.Series([0.0, 1.0, 2.0, 3.0])
    assert np.allclose(result, expected)


def test_log_base2():
    """Test logarithm base 2."""
    data = pd.Series([1, 2, 4, 8, 16])
    result = log(data, base=2)
    expected = pd.Series([0.0, 1.0, 2.0, 3.0, 4.0])
    assert np.allclose(result, expected)


def test_log_custom_base():
    """Test logarithm with custom base."""
    data = pd.Series([1, 5, 25, 125])
    result = log(data, base=5)
    expected = pd.Series([0.0, 1.0, 2.0, 3.0])
    assert np.allclose(result, expected)


def test_log10_function():
    """Test log10 convenience function."""
    data = pd.Series([1, 10, 100, 1000])
    result = log10(data)
    expected = pd.Series([0.0, 1.0, 2.0, 3.0])
    assert np.allclose(result, expected)


def test_log2_function():
    """Test log2 convenience function."""
    data = pd.Series([1, 2, 4, 8])
    result = log2(data)
    expected = pd.Series([0.0, 1.0, 2.0, 3.0])
    assert np.allclose(result, expected)


def test_sqrt_basic():
    """Test square root transformation."""
    data = pd.Series([1, 4, 9, 16, 25])
    result = sqrt(data)
    expected = pd.Series([1.0, 2.0, 3.0, 4.0, 5.0])
    assert np.allclose(result, expected)


def test_sqrt_with_list():
    """Test sqrt with list input."""
    data = [1, 4, 9, 16]
    result = sqrt(data)
    expected = pd.Series([1.0, 2.0, 3.0, 4.0])
    assert np.allclose(result, expected)


def test_pow_square():
    """Test power function with exponent 2 (squaring)."""
    data = pd.Series([1, 2, 3, 4, 5])
    result = pow(data, 2)
    expected = pd.Series([1, 4, 9, 16, 25])
    assert np.allclose(result, expected)


def test_pow_cube():
    """Test power function with exponent 3 (cubing)."""
    data = pd.Series([1, 2, 3, 4])
    result = pow(data, 3)
    expected = pd.Series([1, 8, 27, 64])
    assert np.allclose(result, expected)


def test_pow_fractional():
    """Test power function with fractional exponent."""
    data = pd.Series([1, 4, 9, 16])
    result = pow(data, 0.5)
    expected = pd.Series([1, 2, 3, 4])
    assert np.allclose(result, expected)


def test_pow_negative():
    """Test power function with negative exponent."""
    data = pd.Series([1, 2, 4, 10])
    result = pow(data, -1)
    expected = pd.Series([1, 0.5, 0.25, 0.1])
    assert np.allclose(result, expected)


def test_exp_basic():
    """Test exponential function."""
    data = pd.Series([0, 1, 2])
    result = exp(data)
    expected = pd.Series([1.0, np.e, np.e**2])
    assert np.allclose(result, expected)


def test_abs_positive():
    """Test absolute value with positive numbers."""
    data = pd.Series([1, 2, 3, 4])
    result = abs(data)
    assert np.allclose(result, data)


def test_abs_negative():
    """Test absolute value with negative numbers."""
    data = pd.Series([-5, -3, 0, 3, 5])
    result = abs(data)
    expected = pd.Series([5, 3, 0, 3, 5])
    assert np.allclose(result, expected)


def test_abs_mixed():
    """Test absolute value with mixed positive and negative."""
    data = pd.Series([-10, -5, 0, 5, 10])
    result = abs(data)
    expected = pd.Series([10, 5, 0, 5, 10])
    assert np.allclose(result, expected)


def test_round_default():
    """Test rounding to nearest integer (default)."""
    data = pd.Series([1.234, 2.567, 3.891, 4.123])
    result = round(data)
    expected = pd.Series([1.0, 3.0, 4.0, 4.0])
    assert np.allclose(result, expected)


def test_round_decimals():
    """Test rounding to specific decimal places."""
    data = pd.Series([1.23456, 2.34567, 3.45678])
    result = round(data, decimals=2)
    expected = pd.Series([1.23, 2.35, 3.46])
    assert np.allclose(result, expected)


def test_round_negative_decimals():
    """Test rounding to tens, hundreds, etc."""
    data = pd.Series([123, 456, 789])
    result = round(data, decimals=-1)
    expected = pd.Series([120, 460, 790])
    assert np.allclose(result, expected)


def test_floor_positive():
    """Test floor with positive numbers."""
    data = pd.Series([1.2, 2.7, 3.5, 4.9])
    result = floor(data)
    expected = pd.Series([1, 2, 3, 4])
    assert np.allclose(result, expected)


def test_floor_negative():
    """Test floor with negative numbers."""
    data = pd.Series([-1.2, -2.7, -3.5])
    result = floor(data)
    expected = pd.Series([-2, -3, -4])
    assert np.allclose(result, expected)


def test_ceil_positive():
    """Test ceiling with positive numbers."""
    data = pd.Series([1.2, 2.7, 3.5, 4.1])
    result = ceil(data)
    expected = pd.Series([2, 3, 4, 5])
    assert np.allclose(result, expected)


def test_ceil_negative():
    """Test ceiling with negative numbers."""
    data = pd.Series([-1.2, -2.7, -3.5])
    result = ceil(data)
    expected = pd.Series([-1, -2, -3])
    assert np.allclose(result, expected)


def test_reciprocal_basic():
    """Test reciprocal (1/x)."""
    data = pd.Series([1, 2, 4, 5, 10])
    result = reciprocal(data)
    expected = pd.Series([1.0, 0.5, 0.25, 0.2, 0.1])
    assert np.allclose(result, expected)


def test_reciprocal_fractions():
    """Test reciprocal with fractional inputs."""
    data = pd.Series([0.5, 0.25, 0.1])
    result = reciprocal(data)
    expected = pd.Series([2.0, 4.0, 10.0])
    assert np.allclose(result, expected)


def test_with_na_values():
    """Test that NA values are removed before transformation."""
    data = pd.Series([1, np.nan, 4, np.nan, 9])
    result = sqrt(data)
    # Should only return sqrt of non-NA values
    assert len(result) == 3
    assert np.allclose(result, [1, 2, 3])


def test_log_with_numpy_array():
    """Test log with numpy array input."""
    data = np.array([1, 10, 100])
    result = log10(data)
    expected = pd.Series([0.0, 1.0, 2.0])
    assert np.allclose(result, expected)


def test_pow_with_list():
    """Test pow with list input."""
    data = [2, 3, 4]
    result = pow(data, 2)
    expected = pd.Series([4, 9, 16])
    assert np.allclose(result, expected)


def test_chaining_transformations():
    """Test chaining multiple transformations."""
    data = pd.Series([1, 4, 9, 16])
    # sqrt then square should give original
    result = pow(sqrt(data), 2)
    assert np.allclose(result, data)


def test_log_exp_inverse():
    """Test that log and exp are inverse operations."""
    data = pd.Series([1, 2, 3, 4, 5])
    # exp(log(x)) should equal x
    result = exp(log(data))
    assert np.allclose(result, data)
