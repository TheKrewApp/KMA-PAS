from typing import Union, Literal
import pandas as pd
import numpy as np

from kma_pas.internal import clean_series

"""
Module for mathematical transformations on pandas Series.

Functions:
- log: Natural logarithm (base e)
- log10: Logarithm base 10
- log2: Logarithm base 2
- sqrt: Square root
- pow: Power/exponentiation
- exp: Exponential (e^x)
- abs: Absolute value
- round: Round to n decimal places
- floor: Round down to nearest integer
- ceil: Round up to nearest integer
- reciprocal: Reciprocal (1/x)
"""


def log(
    data: pd.Series | list | np.ndarray,
    base: Union[float, Literal["e", "natural"]] = "e",
) -> pd.Series:
    """Apply logarithm transformation to data.
    
    Args:
        data (pd.Series | list | np.ndarray): Input data to transform
        base (float | "e" | "natural", optional): Logarithm base. Default: "e"
            - "e" or "natural": Natural logarithm (ln)
            - 10: Common logarithm (log10)
            - 2: Binary logarithm (log2)
            - Any positive number: Custom base
    
    Returns:
        pd.Series: Transformed data with logarithm applied
    
    Note:
        - Returns NaN for negative values and zero
        - Removes NA values before transformation
    
    Example:
        ```python
        data = pd.Series([1, 10, 100, 1000])
        log(data, base=10)  # Returns [0, 1, 2, 3]
        ```
        
        ```python
        log(data)  # Natural log (base e)
        ```
    """
    clean_data = clean_series(data)
    
    if base == "e" or base == "natural":
        return pd.Series(np.log(clean_data))
    elif base == 10:
        return pd.Series(np.log10(clean_data))
    elif base == 2:
        return pd.Series(np.log2(clean_data))
    else:
        return pd.Series(np.log(clean_data) / np.log(base))


def log10(data: pd.Series | list | np.ndarray) -> pd.Series:
    """Apply base-10 logarithm transformation to data.
    
    Args:
        data (pd.Series | list | np.ndarray): Input data to transform
    
    Returns:
        pd.Series: Transformed data with log10 applied
    
    Example:
        ```python
        data = pd.Series([1, 10, 100, 1000])
        log10(data)  # Returns [0, 1, 2, 3]
        ```
    """
    clean_data = clean_series(data)
    return pd.Series(np.log10(clean_data))


def log2(data: pd.Series | list | np.ndarray) -> pd.Series:
    """Apply base-2 logarithm transformation to data.
    
    Args:
        data (pd.Series | list | np.ndarray): Input data to transform
    
    Returns:
        pd.Series: Transformed data with log2 applied
    
    Example:
        ```python
        data = pd.Series([1, 2, 4, 8, 16])
        log2(data)  # Returns [0, 1, 2, 3, 4]
        ```
    """
    clean_data = clean_series(data)
    return pd.Series(np.log2(clean_data))


def sqrt(data: pd.Series | list | np.ndarray) -> pd.Series:
    """Apply square root transformation to data.
    
    Args:
        data (pd.Series | list | np.ndarray): Input data to transform
    
    Returns:
        pd.Series: Transformed data with square root applied
    
    Note:
        Returns NaN for negative values
    
    Example:
        ```python
        data = pd.Series([1, 4, 9, 16, 25])
        sqrt(data)  # Returns [1, 2, 3, 4, 5]
        ```
    """
    clean_data = clean_series(data)
    return pd.Series(np.sqrt(clean_data))


def pow(
    data: pd.Series | list | np.ndarray,
    exponent: float,
) -> pd.Series:
    """Raise data to a power (exponentiation).
    
    Args:
        data (pd.Series | list | np.ndarray): Input data (base values)
        exponent (float): Power to raise data to
    
    Returns:
        pd.Series: Transformed data raised to the specified power
    
    Example:
        ```python
        data = pd.Series([1, 2, 3, 4, 5])
        pow(data, 2)  # Returns [1, 4, 9, 16, 25] (squares)
        pow(data, 0.5)  # Returns [1, 1.414, 1.732, 2, 2.236] (square roots)
        pow(data, 3)  # Returns [1, 8, 27, 64, 125] (cubes)
        ```
    """
    clean_data = clean_series(data)
    # Convert to float to handle negative exponents
    return pd.Series(np.power(clean_data.astype(float), exponent))


def exp(data: pd.Series | list | np.ndarray) -> pd.Series:
    """Apply exponential function (e^x) to data.
    
    Args:
        data (pd.Series | list | np.ndarray): Input data (exponents)
    
    Returns:
        pd.Series: Transformed data with e^x applied
    
    Example:
        ```python
        data = pd.Series([0, 1, 2, 3])
        exp(data)  # Returns [1, 2.718, 7.389, 20.086]
        ```
    """
    clean_data = clean_series(data)
    return pd.Series(np.exp(clean_data))


def abs(data: pd.Series | list | np.ndarray) -> pd.Series:
    """Apply absolute value transformation to data.
    
    Args:
        data (pd.Series | list | np.ndarray): Input data to transform
    
    Returns:
        pd.Series: Transformed data with absolute values
    
    Example:
        ```python
        data = pd.Series([-5, -3, 0, 3, 5])
        abs(data)  # Returns [5, 3, 0, 3, 5]
        ```
    """
    clean_data = clean_series(data)
    return pd.Series(np.abs(clean_data))


def round(
    data: pd.Series | list | np.ndarray,
    decimals: int = 0,
) -> pd.Series:
    """Round data to specified number of decimal places.
    
    Args:
        data (pd.Series | list | np.ndarray): Input data to round
        decimals (int, optional): Number of decimal places. Default: 0
    
    Returns:
        pd.Series: Rounded data
    
    Example:
        ```python
        data = pd.Series([1.234, 5.678, 9.012])
        round(data, 2)  # Returns [1.23, 5.68, 9.01]
        round(data)  # Returns [1, 6, 9]
        ```
    """
    clean_data = clean_series(data)
    return pd.Series(np.round(clean_data, decimals))


def floor(data: pd.Series | list | np.ndarray) -> pd.Series:
    """Round down to nearest integer (floor function).
    
    Args:
        data (pd.Series | list | np.ndarray): Input data to floor
    
    Returns:
        pd.Series: Data rounded down to nearest integer
    
    Example:
        ```python
        data = pd.Series([1.2, 2.7, -1.5, -2.8])
        floor(data)  # Returns [1, 2, -2, -3]
        ```
    """
    clean_data = clean_series(data)
    return pd.Series(np.floor(clean_data))


def ceil(data: pd.Series | list | np.ndarray) -> pd.Series:
    """Round up to nearest integer (ceiling function).
    
    Args:
        data (pd.Series | list | np.ndarray): Input data to ceil
    
    Returns:
        pd.Series: Data rounded up to nearest integer
    
    Example:
        ```python
        data = pd.Series([1.2, 2.7, -1.5, -2.8])
        ceil(data)  # Returns [2, 3, -1, -2]
        ```
    """
    clean_data = clean_series(data)
    return pd.Series(np.ceil(clean_data))


def reciprocal(data: pd.Series | list | np.ndarray) -> pd.Series:
    """Calculate reciprocal (1/x) of data.
    
    Args:
        data (pd.Series | list | np.ndarray): Input data
    
    Returns:
        pd.Series: Reciprocal values (1/x)
    
    Note:
        Returns infinity for zero values
    
    Example:
        ```python
        data = pd.Series([1, 2, 4, 5, 10])
        reciprocal(data)  # Returns [1, 0.5, 0.25, 0.2, 0.1]
        ```
    """
    clean_data = clean_series(data)
    return pd.Series(1.0 / clean_data)
