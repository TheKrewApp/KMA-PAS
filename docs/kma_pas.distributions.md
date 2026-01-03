# Table of Contents

* [kma\_pas.distributions](#kma_pas.distributions)
  * [DensityFunction](#kma_pas.distributions.DensityFunction)
  * [CumulativeFunction](#kma_pas.distributions.CumulativeFunction)
  * [QuantileFunction](#kma_pas.distributions.QuantileFunction)
  * [RandomFunction](#kma_pas.distributions.RandomFunction)
  * [dnorm](#kma_pas.distributions.dnorm)
  * [pnorm](#kma_pas.distributions.pnorm)
  * [qnorm](#kma_pas.distributions.qnorm)
  * [rnorm](#kma_pas.distributions.rnorm)
  * [dunif](#kma_pas.distributions.dunif)
  * [punif](#kma_pas.distributions.punif)
  * [runif](#kma_pas.distributions.runif)
  * [dbinom](#kma_pas.distributions.dbinom)
  * [pbinom](#kma_pas.distributions.pbinom)
  * [qbinom](#kma_pas.distributions.qbinom)
  * [rbinom](#kma_pas.distributions.rbinom)
  * [dpois](#kma_pas.distributions.dpois)
  * [ppois](#kma_pas.distributions.ppois)
  * [qpois](#kma_pas.distributions.qpois)
  * [rpois](#kma_pas.distributions.rpois)
  * [dgeom](#kma_pas.distributions.dgeom)
  * [pgeom](#kma_pas.distributions.pgeom)
  * [qgeom](#kma_pas.distributions.qgeom)
  * [rgeom](#kma_pas.distributions.rgeom)
  * [dhyper](#kma_pas.distributions.dhyper)
  * [phyper](#kma_pas.distributions.phyper)
  * [qhyper](#kma_pas.distributions.qhyper)
  * [rhyper](#kma_pas.distributions.rhyper)
  * [dlnorm](#kma_pas.distributions.dlnorm)
  * [plnorm](#kma_pas.distributions.plnorm)
  * [qlnorm](#kma_pas.distributions.qlnorm)
  * [dexp](#kma_pas.distributions.dexp)
  * [pexp](#kma_pas.distributions.pexp)
  * [qexp](#kma_pas.distributions.qexp)
  * [dlogis](#kma_pas.distributions.dlogis)
  * [plogis](#kma_pas.distributions.plogis)
  * [qlogis](#kma_pas.distributions.qlogis)
  * [dbeta](#kma_pas.distributions.dbeta)
  * [pbeta](#kma_pas.distributions.pbeta)
  * [qbeta](#kma_pas.distributions.qbeta)
  * [dgamma](#kma_pas.distributions.dgamma)
  * [pgamma](#kma_pas.distributions.pgamma)
  * [qgamma](#kma_pas.distributions.qgamma)
  * [rgamma](#kma_pas.distributions.rgamma)
  * [rbeta](#kma_pas.distributions.rbeta)
  * [rexp](#kma_pas.distributions.rexp)

<a id="kma_pas.distributions"></a>

# kma_pas.distributions

<a id="kma_pas.distributions.DensityFunction"></a>

## kma_pas.distributions.DensityFunction

```python
class DensityFunction(Protocol)
```

Protocol for density/mass functions (d*).

All d* functions take x value(s) and distribution-specific parameters.

<a id="kma_pas.distributions.CumulativeFunction"></a>

## kma_pas.distributions.CumulativeFunction

```python
class CumulativeFunction(Protocol)
```

Protocol for cumulative distribution functions (p*).

All p* functions take q value(s), distribution-specific parameters,
and lower_tail parameter.

<a id="kma_pas.distributions.QuantileFunction"></a>

## kma_pas.distributions.QuantileFunction

```python
class QuantileFunction(Protocol)
```

Protocol for quantile functions (q*).

All q* functions take p value(s), distribution-specific parameters,
and lower_tail parameter.

<a id="kma_pas.distributions.RandomFunction"></a>

## kma_pas.distributions.RandomFunction

```python
class RandomFunction(Protocol)
```

Protocol for random variate generators (r*).

All r* functions take n (number of samples) and distribution-specific parameters.

<a id="kma_pas.distributions.dnorm"></a>

#### kma_pas.distributions.dnorm

```python
def dnorm(x: Union[float, np.ndarray, pd.Series],
          mean: float = 0,
          sd: float = 1) -> Union[float, np.ndarray]
```

Calculate normal distribution density (like R's dnorm()).

Returns the probability density function (PDF) value at x for a normal distribution.

**Arguments**:

- `x` _float | np.ndarray | pd.Series_ - Value(s) at which to evaluate density
- `mean` _float, optional_ - Mean of the normal distribution. Default: 0
- `sd` _float, optional_ - Standard deviation. Default: 1
  

**Returns**:

  float | np.ndarray: Density value(s) at x
  

**Example**:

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
  

**Notes**:

  This is the probability density, not probability!
  For cumulative probability, use pnorm().

<a id="kma_pas.distributions.pnorm"></a>

#### kma_pas.distributions.pnorm

```python
def pnorm(q: Union[float, np.ndarray, pd.Series],
          mean: float = 0,
          sd: float = 1,
          lower_tail: bool = True) -> Union[float, np.ndarray]
```

Calculate normal distribution cumulative probability (like R's pnorm()).

Returns P(X <= q) for a normal distribution.

**Arguments**:

- `q` _float | np.ndarray | pd.Series_ - Quantile value(s)
- `mean` _float, optional_ - Mean of the normal distribution. Default: 0
- `sd` _float, optional_ - Standard deviation. Default: 1
- `lower_tail` _bool, optional_ - If True, returns P(X <= q), else P(X > q). Default: True
  

**Returns**:

  float | np.ndarray: Probability value(s)
  

**Example**:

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

<a id="kma_pas.distributions.qnorm"></a>

#### kma_pas.distributions.qnorm

```python
def qnorm(p: Union[float, np.ndarray, pd.Series],
          mean: float = 0,
          sd: float = 1,
          lower_tail: bool = True) -> Union[float, np.ndarray]
```

Calculate normal distribution quantiles (like R's qnorm()).

Returns the value x such that P(X <= x) = p for a normal distribution.

**Arguments**:

- `p` _float | np.ndarray | pd.Series_ - Probability value(s) between 0 and 1
- `mean` _float, optional_ - Mean of the normal distribution. Default: 0
- `sd` _float, optional_ - Standard deviation. Default: 1
- `lower_tail` _bool, optional_ - If True, p is P(X <= x), else P(X > x). Default: True
  

**Returns**:

  float | np.ndarray: Quantile value(s)
  

**Example**:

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

<a id="kma_pas.distributions.rnorm"></a>

#### kma_pas.distributions.rnorm

```python
def rnorm(n: int, mean: float = 0, sd: float = 1) -> np.ndarray
```

Generate random normal variates (like R's rnorm()).

**Arguments**:

- `n` _int_ - Number of observations to generate
- `mean` _float, optional_ - Mean of the normal distribution. Default: 0
- `sd` _float, optional_ - Standard deviation. Default: 1
  

**Returns**:

- `np.ndarray` - Array of n random values from normal distribution
  

**Example**:

    ```python
    # Generate 10 random values from standard normal
    rnorm(10)
    ```
  
    ```python
    # Generate 100 values from N(5, 2)
    rnorm(100, mean=5, sd=2)
    ```
  

**Notes**:

  Use np.random.seed() to set seed for reproducibility.

<a id="kma_pas.distributions.dunif"></a>

#### kma_pas.distributions.dunif

```python
def dunif(x: Union[float, np.ndarray, pd.Series],
          min: float = 0,
          max: float = 1) -> Union[float, np.ndarray]
```

Calculate uniform distribution density (like R's dunif()).

**Arguments**:

- `x` _float | np.ndarray | pd.Series_ - Value(s) at which to evaluate density
- `min` _float, optional_ - Minimum value of uniform distribution. Default: 0
- `max` _float, optional_ - Maximum value of uniform distribution. Default: 1
  

**Returns**:

  float | np.ndarray: Density value(s)

<a id="kma_pas.distributions.punif"></a>

#### kma_pas.distributions.punif

```python
def punif(q: Union[float, np.ndarray, pd.Series],
          min: float = 0,
          max: float = 1,
          lower_tail: bool = True) -> Union[float, np.ndarray]
```

Calculate uniform distribution cumulative probability (like R's punif()).

**Arguments**:

- `q` _float | np.ndarray | pd.Series_ - Quantile value(s)
- `min` _float, optional_ - Minimum value of uniform distribution. Default: 0
- `max` _float, optional_ - Maximum value of uniform distribution. Default: 1
- `lower_tail` _bool, optional_ - If True, returns P(X <= q). Default: True
  

**Returns**:

  float | np.ndarray: Probability value(s)

<a id="kma_pas.distributions.runif"></a>

#### kma_pas.distributions.runif

```python
def runif(n: int, min: float = 0, max: float = 1) -> np.ndarray
```

Generate random uniform variates (like R's runif()).

**Arguments**:

- `n` _int_ - Number of observations to generate
- `min` _float, optional_ - Minimum value. Default: 0
- `max` _float, optional_ - Maximum value. Default: 1
  

**Returns**:

- `np.ndarray` - Array of n random values from uniform distribution

<a id="kma_pas.distributions.dbinom"></a>

#### kma_pas.distributions.dbinom

```python
def dbinom(x: Union[int, np.ndarray, pd.Series], size: int,
           prob: float) -> Union[float, np.ndarray]
```

Calculate binomial distribution probability mass function (like R's dbinom()).

**Arguments**:

- `x` _int | np.ndarray | pd.Series_ - Number of successes
- `size` _int_ - Number of trials
- `prob` _float_ - Probability of success (0 to 1)
  

**Returns**:

  float | np.ndarray: Probability mass at x
  

**Example**:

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

<a id="kma_pas.distributions.pbinom"></a>

#### kma_pas.distributions.pbinom

```python
def pbinom(q: Union[int, np.ndarray, pd.Series],
           size: int,
           prob: float,
           lower_tail: bool = True) -> Union[float, np.ndarray]
```

Calculate binomial distribution cumulative probability (like R's pbinom()).

**Arguments**:

- `q` _int | np.ndarray | pd.Series_ - Quantile (number of successes)
- `size` _int_ - Number of trials
- `prob` _float_ - Probability of success
- `lower_tail` _bool, optional_ - If True, P(X <= q), else P(X > q). Default: True
  

**Returns**:

  float | np.ndarray: Cumulative probability
  

**Example**:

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

<a id="kma_pas.distributions.qbinom"></a>

#### kma_pas.distributions.qbinom

```python
def qbinom(p: Union[float, np.ndarray, pd.Series],
           size: int,
           prob: float,
           lower_tail: bool = True) -> Union[int, np.ndarray]
```

Calculate binomial distribution quantiles (like R's qbinom()).

**Arguments**:

- `p` _float | np.ndarray | pd.Series_ - Probability (0 to 1)
- `size` _int_ - Number of trials
- `prob` _float_ - Probability of success
- `lower_tail` _bool, optional_ - If True, returns q where P(X <= q) = p. Default: True
  

**Returns**:

  int | np.ndarray: Quantile value(s)
  

**Example**:

    ```python
    # How many successes for 50th percentile?
    qbinom(0.5, 10, 0.5)
    ```

<a id="kma_pas.distributions.rbinom"></a>

#### kma_pas.distributions.rbinom

```python
def rbinom(n: int, size: int, prob: float) -> np.ndarray
```

Generate random binomial variates (like R's rbinom()).

**Arguments**:

- `n` _int_ - Number of observations to generate
- `size` _int_ - Number of trials for each observation
- `prob` _float_ - Probability of success
  

**Returns**:

- `np.ndarray` - Array of n random values
  

**Example**:

    ```python
    # Simulate 100 sets of 10 coin flips
    rbinom(100, 10, 0.5)
    ```

<a id="kma_pas.distributions.dpois"></a>

#### kma_pas.distributions.dpois

```python
def dpois(x: Union[int, np.ndarray, pd.Series],
          lambda_: float) -> Union[float, np.ndarray]
```

Calculate Poisson distribution probability mass function (like R's dpois()).

**Arguments**:

- `x` _int | np.ndarray | pd.Series_ - Number of events
- `lambda_` _float_ - Average rate (mean) of events
  

**Returns**:

  float | np.ndarray: Probability mass at x
  

**Example**:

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

<a id="kma_pas.distributions.ppois"></a>

#### kma_pas.distributions.ppois

```python
def ppois(q: Union[int, np.ndarray, pd.Series],
          lambda_: float,
          lower_tail: bool = True) -> Union[float, np.ndarray]
```

Calculate Poisson distribution cumulative probability (like R's ppois()).

**Arguments**:

- `q` _int | np.ndarray | pd.Series_ - Quantile
- `lambda_` _float_ - Average rate of events
- `lower_tail` _bool, optional_ - If True, P(X <= q). Default: True
  

**Returns**:

  float | np.ndarray: Cumulative probability
  

**Example**:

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

<a id="kma_pas.distributions.qpois"></a>

#### kma_pas.distributions.qpois

```python
def qpois(p: Union[float, np.ndarray, pd.Series],
          lambda_: float,
          lower_tail: bool = True) -> Union[int, np.ndarray]
```

Calculate Poisson distribution quantiles (like R's qpois()).

**Arguments**:

- `p` _float | np.ndarray | pd.Series_ - Probability
- `lambda_` _float_ - Average rate of events
- `lower_tail` _bool, optional_ - If True, returns q where P(X <= q) = p. Default: True
  

**Returns**:

  int | np.ndarray: Quantile value(s)

<a id="kma_pas.distributions.rpois"></a>

#### kma_pas.distributions.rpois

```python
def rpois(n: int, lambda_: float) -> np.ndarray
```

Generate random Poisson variates (like R's rpois()).

**Arguments**:

- `n` _int_ - Number of observations to generate
- `lambda_` _float_ - Average rate of events
  

**Returns**:

- `np.ndarray` - Array of n random values
  

**Example**:

    ```python
    # Simulate 100 observations with mean 5
    rpois(100, 5)
    ```

<a id="kma_pas.distributions.dgeom"></a>

#### kma_pas.distributions.dgeom

```python
def dgeom(x: Union[int, np.ndarray, pd.Series],
          prob: float) -> Union[float, np.ndarray]
```

Calculate geometric distribution probability mass function (like R's dgeom()).

Number of failures before first success.

**Arguments**:

- `x` _int | np.ndarray | pd.Series_ - Number of failures
- `prob` _float_ - Probability of success
  

**Returns**:

  float | np.ndarray: Probability mass at x
  

**Example**:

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

<a id="kma_pas.distributions.pgeom"></a>

#### kma_pas.distributions.pgeom

```python
def pgeom(q: Union[int, np.ndarray, pd.Series],
          prob: float,
          lower_tail: bool = True) -> Union[float, np.ndarray]
```

Calculate geometric distribution cumulative probability (like R's pgeom()).

**Arguments**:

- `q` _int | np.ndarray | pd.Series_ - Number of failures
- `prob` _float_ - Probability of success
- `lower_tail` _bool, optional_ - If True, P(X <= q). Default: True
  

**Returns**:

  float | np.ndarray: Cumulative probability
  

**Example**:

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

<a id="kma_pas.distributions.qgeom"></a>

#### kma_pas.distributions.qgeom

```python
def qgeom(p: Union[float, np.ndarray, pd.Series],
          prob: float,
          lower_tail: bool = True) -> Union[int, np.ndarray]
```

Calculate geometric distribution quantiles (like R's qgeom()).

**Arguments**:

- `p` _float | np.ndarray | pd.Series_ - Probability
- `prob` _float_ - Probability of success
- `lower_tail` _bool, optional_ - If True, returns q where P(X <= q) = p. Default: True
  

**Returns**:

  int | np.ndarray: Quantile value(s)

<a id="kma_pas.distributions.rgeom"></a>

#### kma_pas.distributions.rgeom

```python
def rgeom(n: int, prob: float) -> np.ndarray
```

Generate random geometric variates (like R's rgeom()).

**Arguments**:

- `n` _int_ - Number of observations to generate
- `prob` _float_ - Probability of success
  

**Returns**:

- `np.ndarray` - Array of n random values (number of failures)
  

**Example**:

    ```python
    # Simulate 100 rolls of a die until getting a 6
    rgeom(100, 1/6)
    ```

<a id="kma_pas.distributions.dhyper"></a>

#### kma_pas.distributions.dhyper

```python
def dhyper(x: Union[int, np.ndarray, pd.Series], m: int, n: int,
           k: int) -> Union[float, np.ndarray]
```

Calculate hypergeometric distribution probability mass function (like R's dhyper()).

Sampling without replacement from finite population.

**Arguments**:

- `x` _int | np.ndarray | pd.Series_ - Number of success draws
- `m` _int_ - Number of success states in population
- `n` _int_ - Number of failure states in population
- `k` _int_ - Number of draws (sample size)
  

**Returns**:

  float | np.ndarray: Probability mass at x
  

**Example**:

    ```python
    # Deck of cards: 10 hearts, 15 other red cards
    # Draw 18 cards, what's P(X hearts)?
    dhyper(np.arange(0, 12), 10, 15, 18)
    ```
  
  R equivalent:
  dhyper(0:11, 10, 15, 18)

<a id="kma_pas.distributions.phyper"></a>

#### kma_pas.distributions.phyper

```python
def phyper(q: Union[int, np.ndarray, pd.Series],
           m: int,
           n: int,
           k: int,
           lower_tail: bool = True) -> Union[float, np.ndarray]
```

Calculate hypergeometric distribution cumulative probability (like R's phyper()).

**Arguments**:

- `q` _int | np.ndarray | pd.Series_ - Quantile (number of successes)
- `m` _int_ - Number of success states in population
- `n` _int_ - Number of failure states in population
- `k` _int_ - Number of draws
- `lower_tail` _bool, optional_ - If True, P(X <= q). Default: True
  

**Returns**:

  float | np.ndarray: Cumulative probability
  

**Example**:

    ```python
    # P(X <= i) for i in 0:11
    i = np.arange(0, 12)
    phyper(i, 10, 15, 18)
    ```
  
  R equivalent:
  phyper(0:11, 10, 15, 18)

<a id="kma_pas.distributions.qhyper"></a>

#### kma_pas.distributions.qhyper

```python
def qhyper(p: Union[float, np.ndarray, pd.Series],
           m: int,
           n: int,
           k: int,
           lower_tail: bool = True) -> Union[int, np.ndarray]
```

Calculate hypergeometric distribution quantiles (like R's qhyper()).

**Arguments**:

- `p` _float | np.ndarray | pd.Series_ - Probability
- `m` _int_ - Number of success states in population
- `n` _int_ - Number of failure states in population
- `k` _int_ - Number of draws
- `lower_tail` _bool, optional_ - If True, returns q where P(X <= q) = p. Default: True
  

**Returns**:

  int | np.ndarray: Quantile value(s)

<a id="kma_pas.distributions.rhyper"></a>

#### kma_pas.distributions.rhyper

```python
def rhyper(nn: int, m: int, n: int, k: int) -> np.ndarray
```

Generate random hypergeometric variates (like R's rhyper()).

**Arguments**:

- `nn` _int_ - Number of observations to generate
- `m` _int_ - Number of success states in population
- `n` _int_ - Number of failure states in population
- `k` _int_ - Number of draws
  

**Returns**:

- `np.ndarray` - Array of nn random values
  

**Example**:

    ```python
    # Simulate 100 draws
    rhyper(100, 10, 15, 18)
    ```

<a id="kma_pas.distributions.dlnorm"></a>

#### kma_pas.distributions.dlnorm

```python
def dlnorm(x: Union[float, np.ndarray, pd.Series],
           mean: float = 0,
           sd: float = 1) -> Union[float, np.ndarray]
```

Calculate lognormal distribution density (like R's dlnorm()).

Returns the probability density function (PDF) value at x for a lognormal distribution.

A variable X has lognormal distribution if ln(X) ~ N(mean, sd^2).

**Arguments**:

- `x` _float | np.ndarray | pd.Series_ - Value(s) at which to evaluate density (must be > 0)
- `mean` _float, optional_ - Mean of log(X). Default: 0
- `sd` _float, optional_ - Standard deviation of log(X). Default: 1
  

**Returns**:

  float | np.ndarray: Density value(s) at x
  

**Example**:

    ```python
    # Density at x = 1
    dlnorm(1, mean=0, sd=1)
    ```
  

**Notes**:

  - Mean of X: exp(mean + sd^2/2)
  - Variance of X: (exp(sd^2) - 1) * exp(2*mean + sd^2)
  
  R equivalent:
  dlnorm(x, mean, sd)

<a id="kma_pas.distributions.plnorm"></a>

#### kma_pas.distributions.plnorm

```python
def plnorm(q: Union[float, np.ndarray, pd.Series],
           mean: float = 0,
           sd: float = 1,
           lower_tail: bool = True) -> Union[float, np.ndarray]
```

Calculate lognormal distribution cumulative probability (like R's plnorm()).

Returns P(X <= q) for a lognormal distribution.

**Arguments**:

- `q` _float | np.ndarray | pd.Series_ - Quantile value(s)
- `mean` _float, optional_ - Mean of log(X). Default: 0
- `sd` _float, optional_ - Standard deviation of log(X). Default: 1
- `lower_tail` _bool, optional_ - If True, returns P(X <= q), else P(X > q). Default: True
  

**Returns**:

  float | np.ndarray: Probability value(s)
  

**Example**:

    ```python
    # P(X <= 1) for LN(0, 1)
    plnorm(1, mean=0, sd=1)  # Should be 0.5 (median)
    ```
  
  R equivalent:
  plnorm(q, mean, sd, lower.tail=TRUE)

<a id="kma_pas.distributions.qlnorm"></a>

#### kma_pas.distributions.qlnorm

```python
def qlnorm(p: Union[float, np.ndarray, pd.Series],
           mean: float = 0,
           sd: float = 1,
           lower_tail: bool = True) -> Union[float, np.ndarray]
```

Calculate lognormal distribution quantiles (like R's qlnorm()).

Returns the value x such that P(X <= x) = p for a lognormal distribution.

**Arguments**:

- `p` _float | np.ndarray | pd.Series_ - Probability value(s) between 0 and 1
- `mean` _float, optional_ - Mean of log(X). Default: 0
- `sd` _float, optional_ - Standard deviation of log(X). Default: 1
- `lower_tail` _bool, optional_ - If True, p = P(X <= x), else p = P(X > x). Default: True
  

**Returns**:

  float | np.ndarray: Quantile value(s)
  

**Example**:

    ```python
    # Median of LN(0, 1)
    qlnorm(0.5, mean=0, sd=1)  # Returns 1.0

    # First quartile
    qlnorm(0.25, mean=0, sd=1)
    ```
  
  R equivalent:
  qlnorm(p, mean, sd, lower.tail=TRUE)

<a id="kma_pas.distributions.dexp"></a>

#### kma_pas.distributions.dexp

```python
def dexp(x: Union[float, np.ndarray, pd.Series],
         rate: float = 1) -> Union[float, np.ndarray]
```

Calculate exponential distribution density (like R's dexp()).

Returns the probability density function (PDF) value at x for an exponential distribution.

**Arguments**:

- `x` _float | np.ndarray | pd.Series_ - Value(s) at which to evaluate density (must be >= 0)
- `rate` _float, optional_ - Rate parameter (lambda). Default: 1
  

**Returns**:

  float | np.ndarray: Density value(s) at x
  

**Example**:

    ```python
    # Density at x = 1 with rate = 2
    dexp(1, rate=2)
    ```
  

**Notes**:

  - Mean: 1/rate
  - Variance: 1/rate^2
  - CDF: P(X <= t) = 1 - exp(-rate * t)
  
  R equivalent:
  dexp(x, rate)

<a id="kma_pas.distributions.pexp"></a>

#### kma_pas.distributions.pexp

```python
def pexp(q: Union[float, np.ndarray, pd.Series],
         rate: float = 1,
         lower_tail: bool = True) -> Union[float, np.ndarray]
```

Calculate exponential distribution cumulative probability (like R's pexp()).

Returns P(X <= q) for an exponential distribution.

**Arguments**:

- `q` _float | np.ndarray | pd.Series_ - Quantile value(s)
- `rate` _float, optional_ - Rate parameter (lambda). Default: 1
- `lower_tail` _bool, optional_ - If True, returns P(X <= q), else P(X > q). Default: True
  

**Returns**:

  float | np.ndarray: Probability value(s)
  

**Example**:

    ```python
    # P(X <= 2) with rate = 0.5
    pexp(2, rate=0.5)

    # P(X > 2) with rate = 0.5
    pexp(2, rate=0.5, lower_tail=False)
    ```
  

**Notes**:

- `Formula` - P(X <= t) = 1 - exp(-rate * t)
  
  R equivalent:
  pexp(q, rate, lower.tail=TRUE)

<a id="kma_pas.distributions.qexp"></a>

#### kma_pas.distributions.qexp

```python
def qexp(p: Union[float, np.ndarray, pd.Series],
         rate: float = 1,
         lower_tail: bool = True) -> Union[float, np.ndarray]
```

Calculate exponential distribution quantiles (like R's qexp()).

Returns the value x such that P(X <= x) = p for an exponential distribution.

**Arguments**:

- `p` _float | np.ndarray | pd.Series_ - Probability value(s) between 0 and 1
- `rate` _float, optional_ - Rate parameter (lambda). Default: 1
- `lower_tail` _bool, optional_ - If True, p = P(X <= x), else p = P(X > x). Default: True
  

**Returns**:

  float | np.ndarray: Quantile value(s)
  

**Example**:

    ```python
    # Median with rate = 0.5
    qexp(0.5, rate=0.5)

    # 90th percentile
    qexp(0.9, rate=0.5)
    ```
  
  R equivalent:
  qexp(p, rate, lower.tail=TRUE)

<a id="kma_pas.distributions.dlogis"></a>

#### kma_pas.distributions.dlogis

```python
def dlogis(x: Union[float, np.ndarray, pd.Series],
           location: float = 0,
           scale: float = 1) -> Union[float, np.ndarray]
```

Calculate logistic distribution density (like R's dlogis()).

Returns the probability density function (PDF) value at x for a logistic distribution.

**Arguments**:

- `x` _float | np.ndarray | pd.Series_ - Value(s) at which to evaluate density
- `location` _float, optional_ - Location parameter (mean). Default: 0
- `scale` _float, optional_ - Scale parameter. Default: 1
  

**Returns**:

  float | np.ndarray: Density value(s) at x
  

**Example**:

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

<a id="kma_pas.distributions.plogis"></a>

#### kma_pas.distributions.plogis

```python
def plogis(q: Union[float, np.ndarray, pd.Series],
           location: float = 0,
           scale: float = 1,
           lower_tail: bool = True) -> Union[float, np.ndarray]
```

Calculate logistic distribution cumulative probability (like R's plogis()).

Returns P(X <= q) for a logistic distribution.

**Arguments**:

- `q` _float | np.ndarray | pd.Series_ - Quantile value(s)
- `location` _float, optional_ - Location parameter. Default: 0
- `scale` _float, optional_ - Scale parameter. Default: 1
- `lower_tail` _bool, optional_ - If True, returns P(X <= q), else P(X > q). Default: True
  

**Returns**:

  float | np.ndarray: Probability value(s)
  

**Example**:

    ```python
    # P(X <= 0) for standard logistic
    plogis(0)  # Returns 0.5
    ```
  
  R equivalent:
  plogis(q, location, scale, lower.tail=TRUE)

<a id="kma_pas.distributions.qlogis"></a>

#### kma_pas.distributions.qlogis

```python
def qlogis(p: Union[float, np.ndarray, pd.Series],
           location: float = 0,
           scale: float = 1,
           lower_tail: bool = True) -> Union[float, np.ndarray]
```

Calculate logistic distribution quantiles (like R's qlogis()).

Returns the value x such that P(X <= x) = p for a logistic distribution.

**Arguments**:

- `p` _float | np.ndarray | pd.Series_ - Probability value(s) between 0 and 1
- `location` _float, optional_ - Location parameter. Default: 0
- `scale` _float, optional_ - Scale parameter. Default: 1
- `lower_tail` _bool, optional_ - If True, p = P(X <= x), else p = P(X > x). Default: True
  

**Returns**:

  float | np.ndarray: Quantile value(s)
  

**Example**:

    ```python
    # Median of standard logistic
    qlogis(0.5)  # Returns 0.0
    ```
  
  R equivalent:
  qlogis(p, location, scale, lower.tail=TRUE)

<a id="kma_pas.distributions.dbeta"></a>

#### kma_pas.distributions.dbeta

```python
def dbeta(x: Union[float, np.ndarray, pd.Series], shape1: float,
          shape2: float) -> Union[float, np.ndarray]
```

Calculate beta distribution density (like R's dbeta()).

Returns the probability density function (PDF) value at x for a beta distribution.

**Arguments**:

- `x` _float | np.ndarray | pd.Series_ - Value(s) at which to evaluate density (0 to 1)
- `shape1` _float_ - First shape parameter (alpha, a > 0)
- `shape2` _float_ - Second shape parameter (beta, b > 0)
  

**Returns**:

  float | np.ndarray: Density value(s) at x
  

**Example**:

    ```python
    # Density for Beta(2, 5)
    x = seq(0, 1, length_out=200)
    y = dbeta(x, shape1=2, shape2=5)
    plot_line(ax, y, x=x)
    ```
  

**Notes**:

  - Mean: shape1 / (shape1 + shape2)
  - Mode (if shape1, shape2 > 1): (shape1 - 1) / (shape1 + shape2 - 2)
  
  R equivalent:
  dbeta(x, shape1, shape2)

<a id="kma_pas.distributions.pbeta"></a>

#### kma_pas.distributions.pbeta

```python
def pbeta(q: Union[float, np.ndarray, pd.Series],
          shape1: float,
          shape2: float,
          lower_tail: bool = True) -> Union[float, np.ndarray]
```

Calculate beta distribution cumulative probability (like R's pbeta()).

Returns P(X <= q) for a beta distribution.

**Arguments**:

- `q` _float | np.ndarray | pd.Series_ - Quantile value(s)
- `shape1` _float_ - First shape parameter (alpha)
- `shape2` _float_ - Second shape parameter (beta)
- `lower_tail` _bool, optional_ - If True, returns P(X <= q), else P(X > q). Default: True
  

**Returns**:

  float | np.ndarray: Probability value(s)
  

**Example**:

    ```python
    # P(X <= 0.5) for Beta(2, 5)
    pbeta(0.5, shape1=2, shape2=5)
    ```
  
  R equivalent:
  pbeta(q, shape1, shape2, lower.tail=TRUE)

<a id="kma_pas.distributions.qbeta"></a>

#### kma_pas.distributions.qbeta

```python
def qbeta(p: Union[float, np.ndarray, pd.Series],
          shape1: float,
          shape2: float,
          lower_tail: bool = True) -> Union[float, np.ndarray]
```

Calculate beta distribution quantiles (like R's qbeta()).

Returns the value x such that P(X <= x) = p for a beta distribution.

**Arguments**:

- `p` _float | np.ndarray | pd.Series_ - Probability value(s) between 0 and 1
- `shape1` _float_ - First shape parameter (alpha)
- `shape2` _float_ - Second shape parameter (beta)
- `lower_tail` _bool, optional_ - If True, p = P(X <= x), else p = P(X > x). Default: True
  

**Returns**:

  float | np.ndarray: Quantile value(s)
  

**Example**:

    ```python
    # Median of Beta(2, 5)
    qbeta(0.5, shape1=2, shape2=5)
    ```
  
  R equivalent:
  qbeta(p, shape1, shape2, lower.tail=TRUE)

<a id="kma_pas.distributions.dgamma"></a>

#### kma_pas.distributions.dgamma

```python
def dgamma(x: Union[float, np.ndarray, pd.Series],
           shape: float,
           rate: float = None,
           scale: float = None) -> Union[float, np.ndarray]
```

Calculate gamma distribution density (like R's dgamma()).

Returns the probability density function (PDF) value at x for a gamma distribution.

**Arguments**:

- `x` _float | np.ndarray | pd.Series_ - Value(s) at which to evaluate density (x >= 0)
- `shape` _float_ - Shape parameter (k, alpha > 0)
- `rate` _float, optional_ - Rate parameter (1/scale). Default: None
- `scale` _float, optional_ - Scale parameter (1/rate). Default: None
- `Note` - Specify either rate OR scale, not both. If neither specified, rate=1.
  

**Returns**:

  float | np.ndarray: Density value(s) at x
  

**Example**:

    ```python
    # Density for Gamma(3, rate=1.5)
    x = seq(0, 10, length_out=200)
    y = dgamma(x, shape=3, rate=1.5)
    plot_line(ax, y, x=x)

    # Equivalent using scale
    y = dgamma(x, shape=3, scale=1/1.5)
    ```
  

**Notes**:

  - Mean: shape * scale = shape / rate
  - Variance: shape * scale^2 = shape / rate^2
  
  R equivalent:
  dgamma(x, shape, rate) or dgamma(x, shape, scale=scale)

<a id="kma_pas.distributions.pgamma"></a>

#### kma_pas.distributions.pgamma

```python
def pgamma(q: Union[float, np.ndarray, pd.Series],
           shape: float,
           rate: float = None,
           scale: float = None,
           lower_tail: bool = True) -> Union[float, np.ndarray]
```

Calculate gamma distribution cumulative probability (like R's pgamma()).

Returns P(X <= q) for a gamma distribution.

**Arguments**:

- `q` _float | np.ndarray | pd.Series_ - Quantile value(s)
- `shape` _float_ - Shape parameter (k, alpha)
- `rate` _float, optional_ - Rate parameter (1/scale). Default: None
- `scale` _float, optional_ - Scale parameter (1/rate). Default: None
- `lower_tail` _bool, optional_ - If True, returns P(X <= q), else P(X > q). Default: True
  

**Returns**:

  float | np.ndarray: Probability value(s)
  

**Example**:

    ```python
    # P(X <= 2) for Gamma(3, rate=1.5)
    pgamma(2, shape=3, rate=1.5)
    ```
  
  R equivalent:
  pgamma(q, shape, rate, lower.tail=TRUE)

<a id="kma_pas.distributions.qgamma"></a>

#### kma_pas.distributions.qgamma

```python
def qgamma(p: Union[float, np.ndarray, pd.Series],
           shape: float,
           rate: float = None,
           scale: float = None,
           lower_tail: bool = True) -> Union[float, np.ndarray]
```

Calculate gamma distribution quantiles (like R's qgamma()).

Returns the value x such that P(X <= x) = p for a gamma distribution.

**Arguments**:

- `p` _float | np.ndarray | pd.Series_ - Probability value(s) between 0 and 1
- `shape` _float_ - Shape parameter (k, alpha)
- `rate` _float, optional_ - Rate parameter (1/scale). Default: None
- `scale` _float, optional_ - Scale parameter (1/rate). Default: None
- `lower_tail` _bool, optional_ - If True, p = P(X <= x), else p = P(X > x). Default: True
  

**Returns**:

  float | np.ndarray: Quantile value(s)
  

**Example**:

    ```python
    # Median of Gamma(3, rate=1.5)
    qgamma(0.5, shape=3, rate=1.5)
    ```
  
  R equivalent:
  qgamma(p, shape, rate, lower.tail=TRUE)

<a id="kma_pas.distributions.rgamma"></a>

#### kma_pas.distributions.rgamma

```python
def rgamma(n: int,
           shape: float,
           rate: float = None,
           scale: float = None) -> np.ndarray
```

Generate random gamma variates (like R's rgamma()).

**Arguments**:

- `n` _int_ - Number of observations to generate
- `shape` _float_ - Shape parameter (k, alpha)
- `rate` _float, optional_ - Rate parameter (1/scale). Default: None
- `scale` _float, optional_ - Scale parameter (1/rate). Default: None
  

**Returns**:

- `np.ndarray` - Array of n random values from gamma distribution
  

**Example**:

    ```python
    rgamma(100, shape=2, rate=0.5)
    ```
  
  R equivalent:
  rgamma(n, shape, rate)

<a id="kma_pas.distributions.rbeta"></a>

#### kma_pas.distributions.rbeta

```python
def rbeta(n: int, shape1: float, shape2: float) -> np.ndarray
```

Generate random beta variates (like R's rbeta()).

**Arguments**:

- `n` _int_ - Number of observations to generate
- `shape1` _float_ - First shape parameter (alpha)
- `shape2` _float_ - Second shape parameter (beta)
  

**Returns**:

- `np.ndarray` - Array of n random values from beta distribution
  

**Example**:

    ```python
    rbeta(100, shape1=2, shape2=5)
    ```
  
  R equivalent:
  rbeta(n, shape1, shape2)

<a id="kma_pas.distributions.rexp"></a>

#### kma_pas.distributions.rexp

```python
def rexp(n: int, rate: float = 1) -> np.ndarray
```

Generate random exponential variates (like R's rexp()).

**Arguments**:

- `n` _int_ - Number of observations to generate
- `rate` _float, optional_ - Rate parameter (1/mean). Default: 1
  

**Returns**:

- `np.ndarray` - Array of n random values from exponential distribution
  

**Example**:

    ```python
    rexp(100, rate=0.5)  # mean = 2
    ```
  
  R equivalent:
  rexp(n, rate)

