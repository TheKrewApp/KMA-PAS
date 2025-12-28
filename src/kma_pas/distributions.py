import numpy as np
import pandas as pd
from scipy import stats
from typing import Union

"""
Statistical distribution functions (like R's d*, p*, q*, r* functions).

Functions for common distributions:
- dnorm: Normal distribution density
- pnorm: Normal distribution cumulative probability
- qnorm: Normal distribution quantiles
- rnorm: Random normal variates
"""


def dnorm(
    x: Union[float, np.ndarray, pd.Series], mean: float = 0, sd: float = 1
) -> Union[float, np.ndarray]:
    """Calculate normal distribution density (like R's dnorm()).

    Returns the probability density function (PDF) value at x for a normal distribution.

    Args:
        x (float | np.ndarray | pd.Series): Value(s) at which to evaluate density
        mean (float, optional): Mean of the normal distribution. Default: 0
        sd (float, optional): Standard deviation. Default: 1

    Returns:
        float | np.ndarray: Density value(s) at x

    Example:
        >>> # Single value
        >>> dnorm(0)  # Density at mean
        0.3989422804014327

        >>> # Array of values
        >>> x = np.array([0, 1, 2])
        >>> dnorm(x, mean=0, sd=1)

        >>> # For plotting
        >>> x = seq(-3, 3, by=0.1)
        >>> y = dnorm(x, mean=0, sd=1)
        >>> plot_line(ax, y, x=x)

    Note:
        This is the probability density, not probability!
        For cumulative probability, use pnorm().
    """
    return stats.norm.pdf(x, loc=mean, scale=sd)


def pnorm(
    q: Union[float, np.ndarray, pd.Series],
    mean: float = 0,
    sd: float = 1,
    lower_tail: bool = True,
) -> Union[float, np.ndarray]:
    """Calculate normal distribution cumulative probability (like R's pnorm()).

    Returns P(X <= q) for a normal distribution.

    Args:
        q (float | np.ndarray | pd.Series): Quantile value(s)
        mean (float, optional): Mean of the normal distribution. Default: 0
        sd (float, optional): Standard deviation. Default: 1
        lower_tail (bool, optional): If True, returns P(X <= q), else P(X > q). Default: True

    Returns:
        float | np.ndarray: Probability value(s)

    Example:
        >>> # Probability of value <= 0 in standard normal
        >>> pnorm(0)
        0.5

        >>> # Probability of value <= 1.96 in standard normal
        >>> pnorm(1.96)  # ~0.975 (95% confidence)

        >>> # Upper tail probability
        >>> pnorm(1.96, lower_tail=False)  # P(X > 1.96) = 0.025
    """
    if lower_tail:
        return stats.norm.cdf(q, loc=mean, scale=sd)
    else:
        return stats.norm.sf(q, loc=mean, scale=sd)


def qnorm(
    p: Union[float, np.ndarray, pd.Series],
    mean: float = 0,
    sd: float = 1,
    lower_tail: bool = True,
) -> Union[float, np.ndarray]:
    """Calculate normal distribution quantiles (like R's qnorm()).

    Returns the value x such that P(X <= x) = p for a normal distribution.

    Args:
        p (float | np.ndarray | pd.Series): Probability value(s) between 0 and 1
        mean (float, optional): Mean of the normal distribution. Default: 0
        sd (float, optional): Standard deviation. Default: 1
        lower_tail (bool, optional): If True, p is P(X <= x), else P(X > x). Default: True

    Returns:
        float | np.ndarray: Quantile value(s)

    Example:
        >>> # 50th percentile (median) of standard normal
        >>> qnorm(0.5)
        0.0

        >>> # 97.5th percentile (for 95% confidence interval)
        >>> qnorm(0.975)
        1.959963984540054

        >>> # Multiple quantiles
        >>> qnorm([0.025, 0.5, 0.975])
        array([-1.96,  0.  ,  1.96])
    """
    if lower_tail:
        return stats.norm.ppf(p, loc=mean, scale=sd)
    else:
        return stats.norm.isf(p, loc=mean, scale=sd)


def rnorm(n: int, mean: float = 0, sd: float = 1) -> np.ndarray:
    """Generate random normal variates (like R's rnorm()).

    Args:
        n (int): Number of observations to generate
        mean (float, optional): Mean of the normal distribution. Default: 0
        sd (float, optional): Standard deviation. Default: 1

    Returns:
        np.ndarray: Array of n random values from normal distribution

    Example:
        >>> # Generate 10 random values from standard normal
        >>> rnorm(10)

        >>> # Generate 100 values from N(5, 2)
        >>> rnorm(100, mean=5, sd=2)

    Note:
        Use np.random.seed() to set seed for reproducibility.
    """
    return stats.norm.rvs(loc=mean, scale=sd, size=n)


def dunif(
    x: Union[float, np.ndarray, pd.Series], min: float = 0, max: float = 1
) -> Union[float, np.ndarray]:
    """Calculate uniform distribution density (like R's dunif()).

    Args:
        x (float | np.ndarray | pd.Series): Value(s) at which to evaluate density
        min (float, optional): Minimum value of uniform distribution. Default: 0
        max (float, optional): Maximum value of uniform distribution. Default: 1

    Returns:
        float | np.ndarray: Density value(s)
    """
    return stats.uniform.pdf(x, loc=min, scale=max - min)


def punif(
    q: Union[float, np.ndarray, pd.Series],
    min: float = 0,
    max: float = 1,
    lower_tail: bool = True,
) -> Union[float, np.ndarray]:
    """Calculate uniform distribution cumulative probability (like R's punif()).

    Args:
        q (float | np.ndarray | pd.Series): Quantile value(s)
        min (float, optional): Minimum value of uniform distribution. Default: 0
        max (float, optional): Maximum value of uniform distribution. Default: 1
        lower_tail (bool, optional): If True, returns P(X <= q). Default: True

    Returns:
        float | np.ndarray: Probability value(s)
    """
    if lower_tail:
        return stats.uniform.cdf(q, loc=min, scale=max - min)
    else:
        return stats.uniform.sf(q, loc=min, scale=max - min)


def runif(n: int, min: float = 0, max: float = 1) -> np.ndarray:
    """Generate random uniform variates (like R's runif()).

    Args:
        n (int): Number of observations to generate
        min (float, optional): Minimum value. Default: 0
        max (float, optional): Maximum value. Default: 1

    Returns:
        np.ndarray: Array of n random values from uniform distribution
    """
    return stats.uniform.rvs(loc=min, scale=max - min, size=n)
