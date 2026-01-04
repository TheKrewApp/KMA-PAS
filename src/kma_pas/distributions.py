import numpy as np
import pandas as pd
from scipy import stats
from typing import Union, Protocol, Any

"""
Statistical distribution functions (like R's d*, p*, q*, r* functions).

Functions for common distributions:
- dnorm: Normal distribution density
- pnorm: Normal distribution cumulative probability
- qnorm: Normal distribution quantiles
- rnorm: Random normal variates
- dlnorm: Lognormal distribution density
- plnorm: Lognormal distribution cumulative probability
- qlnorm: Lognormal distribution quantiles
- dexp: Exponential distribution density
- pexp: Exponential distribution cumulative probability
- qexp: Exponential distribution quantiles
- dunif: Uniform distribution density
- punif: Uniform distribution cumulative probability
- runif: Random uniform variates
- dbinom: Binomial distribution probability mass function
- pbinom: Binomial distribution cumulative probability
- qbinom: Binomial distribution quantiles
- rbinom: Random binomial variates
- dpois: Poisson distribution probability mass function
- ppois: Poisson distribution cumulative probability
- qpois: Poisson distribution quantiles
- rpois: Random Poisson variates
- dgeom: Geometric distribution probability mass function
- pgeom: Geometric distribution cumulative probability
- qgeom: Geometric distribution quantiles
- rgeom: Random geometric variates
- dhyper: Hypergeometric distribution probability mass function
- phyper: Hypergeometric distribution cumulative probability
- qhyper: Hypergeometric distribution quantiles
- rhyper: Random hypergeometric variates
"""

# =====================================================
# Interface for distribution functions
# =====================================================


class DensityFunction(Protocol):
    """Protocol for density/mass functions (d*).

    All d* functions take x value(s) and distribution-specific parameters.
    """

    def __call__(
        self,
        x: Union[float, np.ndarray, pd.Series],
        *args: Any,
        **kwargs: Any,
    ) -> Union[float, np.ndarray]: ...


class CumulativeFunction(Protocol):
    """Protocol for cumulative distribution functions (p*).

    All p* functions take q value(s), distribution-specific parameters,
    and lower_tail parameter.
    """

    def __call__(
        self,
        q: Union[float, np.ndarray, pd.Series],
        *args: Any,
        lower_tail: bool = True,
        **kwargs: Any,
    ) -> Union[float, np.ndarray]: ...


class QuantileFunction(Protocol):
    """Protocol for quantile functions (q*).

    All q* functions take p value(s), distribution-specific parameters,
    and lower_tail parameter.
    """

    def __call__(
        self,
        p: Union[float, np.ndarray, pd.Series],
        *args: Any,
        lower_tail: bool = True,
        **kwargs: Any,
    ) -> Union[float, np.ndarray]: ...


class RandomFunction(Protocol):
    """Protocol for random variate generators (r*).

    All r* functions take n (number of samples) and distribution-specific parameters.
    """

    def __call__(
        self,
        n: int,
        *args: Any,
        **kwargs: Any,
    ) -> np.ndarray: ...


# =====================================================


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
        ```python
        # Single value
        dnorm(0)  # Density at mean
        # 0.3989422804014327
        ```

        ```python
        # Array of values
        x = np.array([0, 1, 2])
        dnorm(x, mean=0, sd=1)
        ```

        ```python
        # For plotting
        x = seq(-3, 3, by=0.1)
        y = dnorm(x, mean=0, sd=1)
        plot_line(ax, y, x=x)
        ```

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
        ```python
        # Probability of value <= 0 in standard normal
        pnorm(0)
        # 0.5
        ```

        ```python
        # Probability of value <= 1.96 in standard normal
        pnorm(1.96)  # ~0.975 (95% confidence)
        ```

        ```python
        # Upper tail probability
        pnorm(1.96, lower_tail=False)  # P(X > 1.96) = 0.025
        ```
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
        ```python
        # 50th percentile (median) of standard normal
        qnorm(0.5)
        # 0.0
        ```

        ```python
        # 97.5th percentile (for 95% confidence interval)
        qnorm(0.975)
        # 1.959963984540054
        ```

        ```python
        # Multiple quantiles
        qnorm([0.025, 0.5, 0.975])
        # array([-1.96,  0.  ,  1.96])
        ```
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
        ```python
        # Generate 10 random values from standard normal
        rnorm(10)
        ```

        ```python
        # Generate 100 values from N(5, 2)
        rnorm(100, mean=5, sd=2)
        ```

    Note:
        Use np.random.seed() to set seed for reproducibility.
    """
    return stats.norm.rvs(loc=mean, scale=sd, size=n)


def qt(
    p: Union[float, np.ndarray, pd.Series],
    df: float,
    lower_tail: bool = True,
) -> Union[float, np.ndarray]:
    """Calculate t-distribution quantiles (like R's qt()).

    Returns the value x such that P(X <= x) = p for a Student's t-distribution.

    Args:
        p (float | np.ndarray | pd.Series): Probability value(s) between 0 and 1
        df (float): Degrees of freedom
        lower_tail (bool, optional): If True, p is P(X <= x), else P(X > x). Default: True

    Returns:
        float | np.ndarray: Quantile value(s)

    Example:
        ```py
        # 97.5th percentile with 10 degrees of freedom
        qt(0.975, df=10)
        # 2.228138852
        ```

        ```py
        # For 95% confidence interval with 20 df
        qt([0.025, 0.975], df=20)
        # array([-2.08596, 2.08596])
        ```

        ```py
        # Critical value for one-sided test
        qt(0.95, df=30)
        # 1.697260887
        ```
    """
    if lower_tail:
        return stats.t.ppf(p, df)
    else:
        return stats.t.isf(p, df)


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


# Binomial distribution
def dbinom(
    x: Union[int, np.ndarray, pd.Series], size: int, prob: float
) -> Union[float, np.ndarray]:
    """Calculate binomial distribution probability mass function (like R's dbinom()).

    Args:
        x (int | np.ndarray | pd.Series): Number of successes
        size (int): Number of trials
        prob (float): Probability of success (0 to 1)

    Returns:
        float | np.ndarray: Probability mass at x

    Example:
        ```python
        # P(X = 3) for 10 coin flips
        dbinom(3, 10, 0.5)
        ```

        ```python
        # Probabilities for 0 to 5 successes
        dbinom(np.arange(0, 6), 10, 0.5)
        ```

    R equivalent:
        dbinom(0:5, 10, 0.5)
    """
    return stats.binom.pmf(x, n=size, p=prob)


def pbinom(
    q: Union[int, np.ndarray, pd.Series],
    size: int,
    prob: float,
    lower_tail: bool = True,
) -> Union[float, np.ndarray]:
    """Calculate binomial distribution cumulative probability (like R's pbinom()).

    Args:
        q (int | np.ndarray | pd.Series): Quantile (number of successes)
        size (int): Number of trials
        prob (float): Probability of success
        lower_tail (bool, optional): If True, P(X <= q), else P(X > q). Default: True

    Returns:
        float | np.ndarray: Cumulative probability

    Example:
        ```python
        # P(X <= 3) for 10 coin flips
        pbinom(3, 10, 0.5)
        ```

        ```python
        # P(X > 3)
        pbinom(3, 10, 0.5, lower_tail=False)
        ```

    R equivalent:
        pbinom(3, 10, 0.5)
    """
    if lower_tail:
        return stats.binom.cdf(q, n=size, p=prob)
    else:
        return stats.binom.sf(q, n=size, p=prob)


def qbinom(
    p: Union[float, np.ndarray, pd.Series],
    size: int,
    prob: float,
    lower_tail: bool = True,
) -> Union[int, np.ndarray]:
    """Calculate binomial distribution quantiles (like R's qbinom()).

    Args:
        p (float | np.ndarray | pd.Series): Probability (0 to 1)
        size (int): Number of trials
        prob (float): Probability of success
        lower_tail (bool, optional): If True, returns q where P(X <= q) = p. Default: True

    Returns:
        int | np.ndarray: Quantile value(s)

    Example:
        ```python
        # How many successes for 50th percentile?
        qbinom(0.5, 10, 0.5)
        ```
    """
    if lower_tail:
        return stats.binom.ppf(p, n=size, p=prob)
    else:
        return stats.binom.isf(p, n=size, p=prob)


def rbinom(n: int, size: int, prob: float) -> np.ndarray:
    """Generate random binomial variates (like R's rbinom()).

    Args:
        n (int): Number of observations to generate
        size (int): Number of trials for each observation
        prob (float): Probability of success

    Returns:
        np.ndarray: Array of n random values

    Example:
        ```python
        # Simulate 100 sets of 10 coin flips
        rbinom(100, 10, 0.5)
        ```
    """
    return stats.binom.rvs(n=size, p=prob, size=n)


# Poisson distribution
def dpois(
    x: Union[int, np.ndarray, pd.Series], lambda_: float
) -> Union[float, np.ndarray]:
    """Calculate Poisson distribution probability mass function (like R's dpois()).

    Args:
        x (int | np.ndarray | pd.Series): Number of events
        lambda_ (float): Average rate (mean) of events

    Returns:
        float | np.ndarray: Probability mass at x

    Example:
        ```python
        # P(X = 3) when average is 5 events
        dpois(3, 5)
        ```

        ```python
        # Probabilities for 0 to 15 events
        dpois(np.arange(0, 16), 5)
        ```

    R equivalent:
        dpois(0:15, 5)
    """
    return stats.poisson.pmf(x, mu=lambda_)


def ppois(
    q: Union[int, np.ndarray, pd.Series], lambda_: float, lower_tail: bool = True
) -> Union[float, np.ndarray]:
    """Calculate Poisson distribution cumulative probability (like R's ppois()).

    Args:
        q (int | np.ndarray | pd.Series): Quantile
        lambda_ (float): Average rate of events
        lower_tail (bool, optional): If True, P(X <= q). Default: True

    Returns:
        float | np.ndarray: Cumulative probability

    Example:
        ```python
        # P(X <= 5) when average is 5
        ppois(5, 5)
        ```

        ```python
        # Cumulative probabilities for 0 to 15
        ppois(np.arange(0, 16), 5)
        ```

    R equivalent:
        ppois(0:15, 5)
    """
    if lower_tail:
        return stats.poisson.cdf(q, mu=lambda_)
    else:
        return stats.poisson.sf(q, mu=lambda_)


def qpois(
    p: Union[float, np.ndarray, pd.Series], lambda_: float, lower_tail: bool = True
) -> Union[int, np.ndarray]:
    """Calculate Poisson distribution quantiles (like R's qpois()).

    Args:
        p (float | np.ndarray | pd.Series): Probability
        lambda_ (float): Average rate of events
        lower_tail (bool, optional): If True, returns q where P(X <= q) = p. Default: True

    Returns:
        int | np.ndarray: Quantile value(s)
    """
    if lower_tail:
        return stats.poisson.ppf(p, mu=lambda_)
    else:
        return stats.poisson.isf(p, mu=lambda_)


def rpois(n: int, lambda_: float) -> np.ndarray:
    """Generate random Poisson variates (like R's rpois()).

    Args:
        n (int): Number of observations to generate
        lambda_ (float): Average rate of events

    Returns:
        np.ndarray: Array of n random values

    Example:
        ```python
        # Simulate 100 observations with mean 5
        rpois(100, 5)
        ```
    """
    return stats.poisson.rvs(mu=lambda_, size=n)


# Geometric distribution
def dgeom(
    x: Union[int, np.ndarray, pd.Series], prob: float
) -> Union[float, np.ndarray]:
    """Calculate geometric distribution probability mass function (like R's dgeom()).

    Number of failures before first success.

    Args:
        x (int | np.ndarray | pd.Series): Number of failures
        prob (float): Probability of success

    Returns:
        float | np.ndarray: Probability mass at x

    Example:
        ```python
        # P(X = 5) - probability of 5 failures before first success
        dgeom(5, 1/6)  # Rolling a die
        ```

        ```python
        # Probabilities for 0 to 20 failures
        dgeom(np.arange(0, 21), 1/6)
        ```

    R equivalent:
        dgeom(0:20, 1/6)
    """
    return stats.geom.pmf(x + 1, p=prob)  # R uses failures, scipy uses trials


def pgeom(
    q: Union[int, np.ndarray, pd.Series], prob: float, lower_tail: bool = True
) -> Union[float, np.ndarray]:
    """Calculate geometric distribution cumulative probability (like R's pgeom()).

    Args:
        q (int | np.ndarray | pd.Series): Number of failures
        prob (float): Probability of success
        lower_tail (bool, optional): If True, P(X <= q). Default: True

    Returns:
        float | np.ndarray: Cumulative probability

    Example:
        ```python
        # P(X <= 5) - probability of at most 5 failures
        pgeom(5, 1/6)
        ```

        ```python
        # Cumulative probabilities
        pgeom(np.arange(0, 21), 1/6)
        ```

    R equivalent:
        pgeom(0:20, 1/6)
    """
    if lower_tail:
        return stats.geom.cdf(q + 1, p=prob)
    else:
        return stats.geom.sf(q + 1, p=prob)


def qgeom(
    p: Union[float, np.ndarray, pd.Series], prob: float, lower_tail: bool = True
) -> Union[int, np.ndarray]:
    """Calculate geometric distribution quantiles (like R's qgeom()).

    Args:
        p (float | np.ndarray | pd.Series): Probability
        prob (float): Probability of success
        lower_tail (bool, optional): If True, returns q where P(X <= q) = p. Default: True

    Returns:
        int | np.ndarray: Quantile value(s)
    """
    if lower_tail:
        result = stats.geom.ppf(p, p=prob)
    else:
        result = stats.geom.isf(p, p=prob)
    return result - 1  # Convert from trials to failures


def rgeom(n: int, prob: float) -> np.ndarray:
    """Generate random geometric variates (like R's rgeom()).

    Args:
        n (int): Number of observations to generate
        prob (float): Probability of success

    Returns:
        np.ndarray: Array of n random values (number of failures)

    Example:
        ```python
        # Simulate 100 rolls of a die until getting a 6
        rgeom(100, 1/6)
        ```
    """
    return stats.geom.rvs(p=prob, size=n) - 1


# Hypergeometric distribution
def dhyper(
    x: Union[int, np.ndarray, pd.Series], m: int, n: int, k: int
) -> Union[float, np.ndarray]:
    """Calculate hypergeometric distribution probability mass function (like R's dhyper()).

    Sampling without replacement from finite population.

    Args:
        x (int | np.ndarray | pd.Series): Number of success draws
        m (int): Number of success states in population
        n (int): Number of failure states in population
        k (int): Number of draws (sample size)

    Returns:
        float | np.ndarray: Probability mass at x

    Example:
        ```python
        # Deck of cards: 10 hearts, 15 other red cards
        # Draw 18 cards, what's P(X hearts)?
        dhyper(np.arange(0, 12), 10, 15, 18)
        ```

    R equivalent:
        dhyper(0:11, 10, 15, 18)
    """
    return stats.hypergeom.pmf(x, M=m + n, n=m, N=k)


def phyper(
    q: Union[int, np.ndarray, pd.Series],
    m: int,
    n: int,
    k: int,
    lower_tail: bool = True,
) -> Union[float, np.ndarray]:
    """Calculate hypergeometric distribution cumulative probability (like R's phyper()).

    Args:
        q (int | np.ndarray | pd.Series): Quantile (number of successes)
        m (int): Number of success states in population
        n (int): Number of failure states in population
        k (int): Number of draws
        lower_tail (bool, optional): If True, P(X <= q). Default: True

    Returns:
        float | np.ndarray: Cumulative probability

    Example:
        ```python
        # P(X <= i) for i in 0:11
        i = np.arange(0, 12)
        phyper(i, 10, 15, 18)
        ```

    R equivalent:
        phyper(0:11, 10, 15, 18)
    """
    if lower_tail:
        return stats.hypergeom.cdf(q, M=m + n, n=m, N=k)
    else:
        return stats.hypergeom.sf(q, M=m + n, n=m, N=k)


def qhyper(
    p: Union[float, np.ndarray, pd.Series],
    m: int,
    n: int,
    k: int,
    lower_tail: bool = True,
) -> Union[int, np.ndarray]:
    """Calculate hypergeometric distribution quantiles (like R's qhyper()).

    Args:
        p (float | np.ndarray | pd.Series): Probability
        m (int): Number of success states in population
        n (int): Number of failure states in population
        k (int): Number of draws
        lower_tail (bool, optional): If True, returns q where P(X <= q) = p. Default: True

    Returns:
        int | np.ndarray: Quantile value(s)
    """
    if lower_tail:
        return stats.hypergeom.ppf(p, M=m + n, n=m, N=k)
    else:
        return stats.hypergeom.isf(p, M=m + n, n=m, N=k)


def rhyper(nn: int, m: int, n: int, k: int) -> np.ndarray:
    """Generate random hypergeometric variates (like R's rhyper()).

    Args:
        nn (int): Number of observations to generate
        m (int): Number of success states in population
        n (int): Number of failure states in population
        k (int): Number of draws

    Returns:
        np.ndarray: Array of nn random values

    Example:
        ```python
        # Simulate 100 draws
        rhyper(100, 10, 15, 18)
        ```
    """
    return stats.hypergeom.rvs(M=m + n, n=m, N=k, size=nn)


# ==================================================
# Lognormal distribution
# ==================================================


def dlnorm(
    x: Union[float, np.ndarray, pd.Series], mean: float = 0, sd: float = 1
) -> Union[float, np.ndarray]:
    """Calculate lognormal distribution density (like R's dlnorm()).

    Returns the probability density function (PDF) value at x for a lognormal distribution.

    A variable X has lognormal distribution if ln(X) ~ N(mean, sd^2).

    Args:
        x (float | np.ndarray | pd.Series): Value(s) at which to evaluate density (must be > 0)
        mean (float, optional): Mean of log(X). Default: 0
        sd (float, optional): Standard deviation of log(X). Default: 1

    Returns:
        float | np.ndarray: Density value(s) at x

    Example:
        ```python
        # Density at x = 1
        dlnorm(1, mean=0, sd=1)
        ```

    Note:
        - Mean of X: exp(mean + sd^2/2)
        - Variance of X: (exp(sd^2) - 1) * exp(2*mean + sd^2)

    R equivalent:
        dlnorm(x, mean, sd)
    """
    return stats.lognorm.pdf(x, s=sd, scale=np.exp(mean))


def plnorm(
    q: Union[float, np.ndarray, pd.Series],
    mean: float = 0,
    sd: float = 1,
    lower_tail: bool = True,
) -> Union[float, np.ndarray]:
    """Calculate lognormal distribution cumulative probability (like R's plnorm()).

    Returns P(X <= q) for a lognormal distribution.

    Args:
        q (float | np.ndarray | pd.Series): Quantile value(s)
        mean (float, optional): Mean of log(X). Default: 0
        sd (float, optional): Standard deviation of log(X). Default: 1
        lower_tail (bool, optional): If True, returns P(X <= q), else P(X > q). Default: True

    Returns:
        float | np.ndarray: Probability value(s)

    Example:
        ```python
        # P(X <= 1) for LN(0, 1)
        plnorm(1, mean=0, sd=1)  # Should be 0.5 (median)
        ```

    R equivalent:
        plnorm(q, mean, sd, lower.tail=TRUE)
    """
    result = stats.lognorm.cdf(q, s=sd, scale=np.exp(mean))
    if not lower_tail:
        result = 1 - result
    return result


def qlnorm(
    p: Union[float, np.ndarray, pd.Series],
    mean: float = 0,
    sd: float = 1,
    lower_tail: bool = True,
) -> Union[float, np.ndarray]:
    """Calculate lognormal distribution quantiles (like R's qlnorm()).

    Returns the value x such that P(X <= x) = p for a lognormal distribution.

    Args:
        p (float | np.ndarray | pd.Series): Probability value(s) between 0 and 1
        mean (float, optional): Mean of log(X). Default: 0
        sd (float, optional): Standard deviation of log(X). Default: 1
        lower_tail (bool, optional): If True, p = P(X <= x), else p = P(X > x). Default: True

    Returns:
        float | np.ndarray: Quantile value(s)

    Example:
        ```python
        # Median of LN(0, 1)
        qlnorm(0.5, mean=0, sd=1)  # Returns 1.0

        # First quartile
        qlnorm(0.25, mean=0, sd=1)
        ```

    R equivalent:
        qlnorm(p, mean, sd, lower.tail=TRUE)
    """
    if not lower_tail:
        p = 1 - np.array(p)
    return stats.lognorm.ppf(p, s=sd, scale=np.exp(mean))


# ==================================================
# Exponential distribution
# ==================================================


def dexp(
    x: Union[float, np.ndarray, pd.Series], rate: float = 1
) -> Union[float, np.ndarray]:
    """Calculate exponential distribution density (like R's dexp()).

    Returns the probability density function (PDF) value at x for an exponential distribution.

    Args:
        x (float | np.ndarray | pd.Series): Value(s) at which to evaluate density (must be >= 0)
        rate (float, optional): Rate parameter (lambda). Default: 1

    Returns:
        float | np.ndarray: Density value(s) at x

    Example:
        ```python
        # Density at x = 1 with rate = 2
        dexp(1, rate=2)
        ```

    Note:
        - Mean: 1/rate
        - Variance: 1/rate^2
        - CDF: P(X <= t) = 1 - exp(-rate * t)

    R equivalent:
        dexp(x, rate)
    """
    return stats.expon.pdf(x, scale=1 / rate)


def pexp(
    q: Union[float, np.ndarray, pd.Series], rate: float = 1, lower_tail: bool = True
) -> Union[float, np.ndarray]:
    """Calculate exponential distribution cumulative probability (like R's pexp()).

    Returns P(X <= q) for an exponential distribution.

    Args:
        q (float | np.ndarray | pd.Series): Quantile value(s)
        rate (float, optional): Rate parameter (lambda). Default: 1
        lower_tail (bool, optional): If True, returns P(X <= q), else P(X > q). Default: True

    Returns:
        float | np.ndarray: Probability value(s)

    Example:
        ```python
        # P(X <= 2) with rate = 0.5
        pexp(2, rate=0.5)

        # P(X > 2) with rate = 0.5
        pexp(2, rate=0.5, lower_tail=False)
        ```

    Note:
        Formula: P(X <= t) = 1 - exp(-rate * t)

    R equivalent:
        pexp(q, rate, lower.tail=TRUE)
    """
    result = stats.expon.cdf(q, scale=1 / rate)
    if not lower_tail:
        result = 1 - result
    return result


def qexp(
    p: Union[float, np.ndarray, pd.Series], rate: float = 1, lower_tail: bool = True
) -> Union[float, np.ndarray]:
    """Calculate exponential distribution quantiles (like R's qexp()).

    Returns the value x such that P(X <= x) = p for an exponential distribution.

    Args:
        p (float | np.ndarray | pd.Series): Probability value(s) between 0 and 1
        rate (float, optional): Rate parameter (lambda). Default: 1
        lower_tail (bool, optional): If True, p = P(X <= x), else p = P(X > x). Default: True

    Returns:
        float | np.ndarray: Quantile value(s)

    Example:
        ```python
        # Median with rate = 0.5
        qexp(0.5, rate=0.5)

        # 90th percentile
        qexp(0.9, rate=0.5)
        ```

    R equivalent:
        qexp(p, rate, lower.tail=TRUE)
    """
    if not lower_tail:
        p = 1 - np.array(p)
    return stats.expon.ppf(p, scale=1 / rate)


# ==================================================
# Logistic distribution
# ==================================================


def dlogis(
    x: Union[float, np.ndarray, pd.Series], location: float = 0, scale: float = 1
) -> Union[float, np.ndarray]:
    """Calculate logistic distribution density (like R's dlogis()).

    Returns the probability density function (PDF) value at x for a logistic distribution.

    Args:
        x (float | np.ndarray | pd.Series): Value(s) at which to evaluate density
        location (float, optional): Location parameter (mean). Default: 0
        scale (float, optional): Scale parameter. Default: 1

    Returns:
        float | np.ndarray: Density value(s) at x

    Example:
        ```python
        # Density at x = 0 for standard logistic
        dlogis(0)

        # For plotting
        x = seq(-6, 6, length_out=200)
        y = dlogis(x, location=0, scale=1)
        plot_line(ax, y, x=x)
        ```

    R equivalent:
        dlogis(x, location, scale)
    """
    return stats.logistic.pdf(x, loc=location, scale=scale)


def plogis(
    q: Union[float, np.ndarray, pd.Series],
    location: float = 0,
    scale: float = 1,
    lower_tail: bool = True,
) -> Union[float, np.ndarray]:
    """Calculate logistic distribution cumulative probability (like R's plogis()).

    Returns P(X <= q) for a logistic distribution.

    Args:
        q (float | np.ndarray | pd.Series): Quantile value(s)
        location (float, optional): Location parameter. Default: 0
        scale (float, optional): Scale parameter. Default: 1
        lower_tail (bool, optional): If True, returns P(X <= q), else P(X > q). Default: True

    Returns:
        float | np.ndarray: Probability value(s)

    Example:
        ```python
        # P(X <= 0) for standard logistic
        plogis(0)  # Returns 0.5
        ```

    R equivalent:
        plogis(q, location, scale, lower.tail=TRUE)
    """
    result = stats.logistic.cdf(q, loc=location, scale=scale)
    if not lower_tail:
        result = 1 - result
    return result


def qlogis(
    p: Union[float, np.ndarray, pd.Series],
    location: float = 0,
    scale: float = 1,
    lower_tail: bool = True,
) -> Union[float, np.ndarray]:
    """Calculate logistic distribution quantiles (like R's qlogis()).

    Returns the value x such that P(X <= x) = p for a logistic distribution.

    Args:
        p (float | np.ndarray | pd.Series): Probability value(s) between 0 and 1
        location (float, optional): Location parameter. Default: 0
        scale (float, optional): Scale parameter. Default: 1
        lower_tail (bool, optional): If True, p = P(X <= x), else p = P(X > x). Default: True

    Returns:
        float | np.ndarray: Quantile value(s)

    Example:
        ```python
        # Median of standard logistic
        qlogis(0.5)  # Returns 0.0
        ```

    R equivalent:
        qlogis(p, location, scale, lower.tail=TRUE)
    """
    if not lower_tail:
        p = 1 - np.array(p)
    return stats.logistic.ppf(p, loc=location, scale=scale)


# ==================================================
# Beta distribution
# ==================================================


def dbeta(
    x: Union[float, np.ndarray, pd.Series], shape1: float, shape2: float
) -> Union[float, np.ndarray]:
    """Calculate beta distribution density (like R's dbeta()).

    Returns the probability density function (PDF) value at x for a beta distribution.

    Args:
        x (float | np.ndarray | pd.Series): Value(s) at which to evaluate density (0 to 1)
        shape1 (float): First shape parameter (alpha, a > 0)
        shape2 (float): Second shape parameter (beta, b > 0)

    Returns:
        float | np.ndarray: Density value(s) at x

    Example:
        ```python
        # Density for Beta(2, 5)
        x = seq(0, 1, length_out=200)
        y = dbeta(x, shape1=2, shape2=5)
        plot_line(ax, y, x=x)
        ```

    Note:
        - Mean: shape1 / (shape1 + shape2)
        - Mode (if shape1, shape2 > 1): (shape1 - 1) / (shape1 + shape2 - 2)

    R equivalent:
        dbeta(x, shape1, shape2)
    """
    return stats.beta.pdf(x, a=shape1, b=shape2)


def pbeta(
    q: Union[float, np.ndarray, pd.Series],
    shape1: float,
    shape2: float,
    lower_tail: bool = True,
) -> Union[float, np.ndarray]:
    """Calculate beta distribution cumulative probability (like R's pbeta()).

    Returns P(X <= q) for a beta distribution.

    Args:
        q (float | np.ndarray | pd.Series): Quantile value(s)
        shape1 (float): First shape parameter (alpha)
        shape2 (float): Second shape parameter (beta)
        lower_tail (bool, optional): If True, returns P(X <= q), else P(X > q). Default: True

    Returns:
        float | np.ndarray: Probability value(s)

    Example:
        ```python
        # P(X <= 0.5) for Beta(2, 5)
        pbeta(0.5, shape1=2, shape2=5)
        ```

    R equivalent:
        pbeta(q, shape1, shape2, lower.tail=TRUE)
    """
    result = stats.beta.cdf(q, a=shape1, b=shape2)
    if not lower_tail:
        result = 1 - result
    return result


def qbeta(
    p: Union[float, np.ndarray, pd.Series],
    shape1: float,
    shape2: float,
    lower_tail: bool = True,
) -> Union[float, np.ndarray]:
    """Calculate beta distribution quantiles (like R's qbeta()).

    Returns the value x such that P(X <= x) = p for a beta distribution.

    Args:
        p (float | np.ndarray | pd.Series): Probability value(s) between 0 and 1
        shape1 (float): First shape parameter (alpha)
        shape2 (float): Second shape parameter (beta)
        lower_tail (bool, optional): If True, p = P(X <= x), else p = P(X > x). Default: True

    Returns:
        float | np.ndarray: Quantile value(s)

    Example:
        ```python
        # Median of Beta(2, 5)
        qbeta(0.5, shape1=2, shape2=5)
        ```

    R equivalent:
        qbeta(p, shape1, shape2, lower.tail=TRUE)
    """
    if not lower_tail:
        p = 1 - np.array(p)
    return stats.beta.ppf(p, a=shape1, b=shape2)


# ==================================================
# Gamma distribution
# ==================================================


def dgamma(
    x: Union[float, np.ndarray, pd.Series],
    shape: float,
    rate: float = None,
    scale: float = None,
) -> Union[float, np.ndarray]:
    """Calculate gamma distribution density (like R's dgamma()).

    Returns the probability density function (PDF) value at x for a gamma distribution.

    Args:
        x (float | np.ndarray | pd.Series): Value(s) at which to evaluate density (x >= 0)
        shape (float): Shape parameter (k, alpha > 0)
        rate (float, optional): Rate parameter (1/scale). Default: None
        scale (float, optional): Scale parameter (1/rate). Default: None
            Note: Specify either rate OR scale, not both. If neither specified, rate=1.

    Returns:
        float | np.ndarray: Density value(s) at x

    Example:
        ```python
        # Density for Gamma(3, rate=1.5)
        x = seq(0, 10, length_out=200)
        y = dgamma(x, shape=3, rate=1.5)
        plot_line(ax, y, x=x)

        # Equivalent using scale
        y = dgamma(x, shape=3, scale=1/1.5)
        ```

    Note:
        - Mean: shape * scale = shape / rate
        - Variance: shape * scale^2 = shape / rate^2

    R equivalent:
        dgamma(x, shape, rate) or dgamma(x, shape, scale=scale)
    """
    if rate is not None and scale is not None:
        raise ValueError("Specify either rate or scale, not both")
    if rate is not None:
        scale = 1 / rate
    elif scale is None:
        scale = 1  # Default rate=1 means scale=1
    return stats.gamma.pdf(x, a=shape, scale=scale)


def pgamma(
    q: Union[float, np.ndarray, pd.Series],
    shape: float,
    rate: float = None,
    scale: float = None,
    lower_tail: bool = True,
) -> Union[float, np.ndarray]:
    """Calculate gamma distribution cumulative probability (like R's pgamma()).

    Returns P(X <= q) for a gamma distribution.

    Args:
        q (float | np.ndarray | pd.Series): Quantile value(s)
        shape (float): Shape parameter (k, alpha)
        rate (float, optional): Rate parameter (1/scale). Default: None
        scale (float, optional): Scale parameter (1/rate). Default: None
        lower_tail (bool, optional): If True, returns P(X <= q), else P(X > q). Default: True

    Returns:
        float | np.ndarray: Probability value(s)

    Example:
        ```python
        # P(X <= 2) for Gamma(3, rate=1.5)
        pgamma(2, shape=3, rate=1.5)
        ```

    R equivalent:
        pgamma(q, shape, rate, lower.tail=TRUE)
    """
    if rate is not None and scale is not None:
        raise ValueError("Specify either rate or scale, not both")
    if rate is not None:
        scale = 1 / rate
    elif scale is None:
        scale = 1
    result = stats.gamma.cdf(q, a=shape, scale=scale)
    if not lower_tail:
        result = 1 - result
    return result


def qgamma(
    p: Union[float, np.ndarray, pd.Series],
    shape: float,
    rate: float = None,
    scale: float = None,
    lower_tail: bool = True,
) -> Union[float, np.ndarray]:
    """Calculate gamma distribution quantiles (like R's qgamma()).

    Returns the value x such that P(X <= x) = p for a gamma distribution.

    Args:
        p (float | np.ndarray | pd.Series): Probability value(s) between 0 and 1
        shape (float): Shape parameter (k, alpha)
        rate (float, optional): Rate parameter (1/scale). Default: None
        scale (float, optional): Scale parameter (1/rate). Default: None
        lower_tail (bool, optional): If True, p = P(X <= x), else p = P(X > x). Default: True

    Returns:
        float | np.ndarray: Quantile value(s)

    Example:
        ```python
        # Median of Gamma(3, rate=1.5)
        qgamma(0.5, shape=3, rate=1.5)
        ```

    R equivalent:
        qgamma(p, shape, rate, lower.tail=TRUE)
    """
    if rate is not None and scale is not None:
        raise ValueError("Specify either rate or scale, not both")
    if rate is not None:
        scale = 1 / rate
    elif scale is None:
        scale = 1
    if not lower_tail:
        p = 1 - np.array(p)
    return stats.gamma.ppf(p, a=shape, scale=scale)


def rgamma(
    n: int,
    shape: float,
    rate: float = None,
    scale: float = None,
) -> np.ndarray:
    """Generate random gamma variates (like R's rgamma()).

    Args:
        n (int): Number of observations to generate
        shape (float): Shape parameter (k, alpha)
        rate (float, optional): Rate parameter (1/scale). Default: None
        scale (float, optional): Scale parameter (1/rate). Default: None

    Returns:
        np.ndarray: Array of n random values from gamma distribution

    Example:
        ```python
        rgamma(100, shape=2, rate=0.5)
        ```

    R equivalent:
        rgamma(n, shape, rate)
    """
    if rate is not None and scale is not None:
        raise ValueError("Specify either rate or scale, not both")
    if rate is not None:
        scale = 1 / rate
    elif scale is None:
        scale = 1
    return stats.gamma.rvs(a=shape, scale=scale, size=n)


def rbeta(
    n: int,
    shape1: float,
    shape2: float,
) -> np.ndarray:
    """Generate random beta variates (like R's rbeta()).

    Args:
        n (int): Number of observations to generate
        shape1 (float): First shape parameter (alpha)
        shape2 (float): Second shape parameter (beta)

    Returns:
        np.ndarray: Array of n random values from beta distribution

    Example:
        ```python
        rbeta(100, shape1=2, shape2=5)
        ```

    R equivalent:
        rbeta(n, shape1, shape2)
    """
    return stats.beta.rvs(a=shape1, b=shape2, size=n)


def rexp(n: int, rate: float = 1) -> np.ndarray:
    """Generate random exponential variates (like R's rexp()).

    Args:
        n (int): Number of observations to generate
        rate (float, optional): Rate parameter (1/mean). Default: 1

    Returns:
        np.ndarray: Array of n random values from exponential distribution

    Example:
        ```python
        rexp(100, rate=0.5)  # mean = 2
        ```

    R equivalent:
        rexp(n, rate)
    """
    return stats.expon.rvs(scale=1 / rate, size=n)


# ==================================================
# Weibull distribution
# ==================================================


def dweibull(
    x: Union[float, np.ndarray, pd.Series], shape: float, scale: float = 1
) -> Union[float, np.ndarray]:
    """Calculate Weibull distribution density (like R's dweibull()).

    Returns the probability density function (PDF) value at x for a Weibull distribution.

    Args:
        x (float | np.ndarray | pd.Series): Value(s) at which to evaluate density (x >= 0)
        shape (float): Shape parameter (k > 0)
        scale (float, optional): Scale parameter (lambda > 0). Default: 1

    Returns:
        float | np.ndarray: Density value(s) at x

    Example:
        ```python
        # Density at x = 1
        dweibull(1, shape=2, scale=1)

        # For plotting
        x = seq(0, 5, length_out=200)
        y = dweibull(x, shape=2, scale=1)
        plot_line(ax, y, x=x)
        ```

    Note:
        - Mean: scale * Γ(1 + 1/shape)
        - When shape=1, Weibull reduces to exponential distribution
        - When shape=2, it's the Rayleigh distribution

    R equivalent:
        dweibull(x, shape, scale)
    """
    return stats.weibull_min.pdf(x, c=shape, scale=scale)


def pweibull(
    q: Union[float, np.ndarray, pd.Series],
    shape: float,
    scale: float = 1,
    lower_tail: bool = True,
) -> Union[float, np.ndarray]:
    """Calculate Weibull distribution cumulative probability (like R's pweibull()).

    Returns P(X <= q) for a Weibull distribution.

    Args:
        q (float | np.ndarray | pd.Series): Quantile value(s)
        shape (float): Shape parameter (k)
        scale (float, optional): Scale parameter (lambda). Default: 1
        lower_tail (bool, optional): If True, returns P(X <= q), else P(X > q). Default: True

    Returns:
        float | np.ndarray: Probability value(s)

    Example:
        ```python
        # P(X <= 1) for Weibull(shape=2, scale=1)
        pweibull(1, shape=2, scale=1)

        # P(X > 2)
        pweibull(2, shape=2, scale=1, lower_tail=False)
        ```

    R equivalent:
        pweibull(q, shape, scale, lower.tail=TRUE)
    """
    result = stats.weibull_min.cdf(q, c=shape, scale=scale)
    if not lower_tail:
        result = 1 - result
    return result


def qweibull(
    p: Union[float, np.ndarray, pd.Series],
    shape: float,
    scale: float = 1,
    lower_tail: bool = True,
) -> Union[float, np.ndarray]:
    """Calculate Weibull distribution quantiles (like R's qweibull()).

    Returns the value x such that P(X <= x) = p for a Weibull distribution.

    Args:
        p (float | np.ndarray | pd.Series): Probability value(s) between 0 and 1
        shape (float): Shape parameter (k)
        scale (float, optional): Scale parameter (lambda). Default: 1
        lower_tail (bool, optional): If True, p = P(X <= x), else p = P(X > x). Default: True

    Returns:
        float | np.ndarray: Quantile value(s)

    Example:
        ```python
        # Median of Weibull(shape=2, scale=1)
        qweibull(0.5, shape=2, scale=1)

        # 90th percentile
        qweibull(0.9, shape=2, scale=1)
        ```

    R equivalent:
        qweibull(p, shape, scale, lower.tail=TRUE)
    """
    if not lower_tail:
        p = 1 - np.array(p)
    return stats.weibull_min.ppf(p, c=shape, scale=scale)


def rweibull(n: int, shape: float, scale: float = 1) -> np.ndarray:
    """Generate random Weibull variates (like R's rweibull()).

    Args:
        n (int): Number of observations to generate
        shape (float): Shape parameter (k)
        scale (float, optional): Scale parameter (lambda). Default: 1

    Returns:
        np.ndarray: Array of n random values from Weibull distribution

    Example:
        ```python
        rweibull(100, shape=2, scale=1)
        ```

    R equivalent:
        rweibull(n, shape, scale)
    """
    return stats.weibull_min.rvs(c=shape, scale=scale, size=n)
