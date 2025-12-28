# Table of Contents

* [kma\_pas.distributions](#kma_pas.distributions)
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

<a id="kma_pas.distributions"></a>

# kma\_pas.distributions

<a id="kma_pas.distributions.dnorm"></a>

#### dnorm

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

    ```py
    # Single value
    dnorm(0)  # Density at mean
    # 0.3989422804014327
    ```
  
    ```py
    # Array of values
    x = np.array([0, 1, 2])
    dnorm(x, mean=0, sd=1)
    ```
  
    ```py
    # For plotting
    x = seq(-3, 3, by=0.1)
    y = dnorm(x, mean=0, sd=1)
    plot_line(ax, y, x=x)
    ```
  

**Notes**:

  This is the probability density, not probability!
  For cumulative probability, use pnorm().

<a id="kma_pas.distributions.pnorm"></a>

#### pnorm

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

    ```py
    # Probability of value <= 0 in standard normal
    pnorm(0)
    # 0.5
    ```
  
    ```py
    # Probability of value <= 1.96 in standard normal
    pnorm(1.96)  # ~0.975 (95% confidence)
    ```
  
    ```py
    # Upper tail probability
    pnorm(1.96, lower_tail=False)  # P(X > 1.96) = 0.025
    ```

<a id="kma_pas.distributions.qnorm"></a>

#### qnorm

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

    ```py
    # 50th percentile (median) of standard normal
    qnorm(0.5)
    # 0.0
    ```
  
    ```py
    # 97.5th percentile (for 95% confidence interval)
    qnorm(0.975)
    # 1.959963984540054
    ```
  
    ```py
    # Multiple quantiles
    qnorm([0.025, 0.5, 0.975])
    # array([-1.96,  0.  ,  1.96])
    ```

<a id="kma_pas.distributions.rnorm"></a>

#### rnorm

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

    ```py
    # Generate 10 random values from standard normal
    rnorm(10)
    ```
  
    ```py
    # Generate 100 values from N(5, 2)
    rnorm(100, mean=5, sd=2)
    ```
  

**Notes**:

  Use np.random.seed() to set seed for reproducibility.

<a id="kma_pas.distributions.dunif"></a>

#### dunif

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

#### punif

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

#### runif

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

#### dbinom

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

    ```py
    # P(X = 3) for 10 coin flips
    dbinom(3, 10, 0.5)
    ```
  
    ```py
    # Probabilities for 0 to 5 successes
    dbinom(np.arange(0, 6), 10, 0.5)
    ```
  
  R equivalent:
  dbinom(0:5, 10, 0.5)

<a id="kma_pas.distributions.pbinom"></a>

#### pbinom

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

    ```py
    # P(X <= 3) for 10 coin flips
    pbinom(3, 10, 0.5)
    ```
  
    ```py
    # P(X > 3)
    pbinom(3, 10, 0.5, lower_tail=False)
    ```
  
  R equivalent:
  pbinom(3, 10, 0.5)

<a id="kma_pas.distributions.qbinom"></a>

#### qbinom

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

    ```py
    # How many successes for 50th percentile?
    qbinom(0.5, 10, 0.5)
    ```

<a id="kma_pas.distributions.rbinom"></a>

#### rbinom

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

    ```py
    # Simulate 100 sets of 10 coin flips
    rbinom(100, 10, 0.5)
    ```

<a id="kma_pas.distributions.dpois"></a>

#### dpois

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

    ```py
    # P(X = 3) when average is 5 events
    dpois(3, 5)
    ```
  
    ```py
    # Probabilities for 0 to 15 events
    dpois(np.arange(0, 16), 5)
    ```
  
  R equivalent:
  dpois(0:15, 5)

<a id="kma_pas.distributions.ppois"></a>

#### ppois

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

    ```py
    # P(X <= 5) when average is 5
    ppois(5, 5)
    ```
  
    ```py
    # Cumulative probabilities for 0 to 15
    ppois(np.arange(0, 16), 5)
    ```
  
  R equivalent:
  ppois(0:15, 5)

<a id="kma_pas.distributions.qpois"></a>

#### qpois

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

#### rpois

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

    ```py
    # Simulate 100 observations with mean 5
    rpois(100, 5)
    ```

<a id="kma_pas.distributions.dgeom"></a>

#### dgeom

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

    ```py
    # P(X = 5) - probability of 5 failures before first success
    dgeom(5, 1/6)  # Rolling a die
    ```
  
    ```py
    # Probabilities for 0 to 20 failures
    dgeom(np.arange(0, 21), 1/6)
    ```
  
  R equivalent:
  dgeom(0:20, 1/6)

<a id="kma_pas.distributions.pgeom"></a>

#### pgeom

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

    ```py
    # P(X <= 5) - probability of at most 5 failures
    pgeom(5, 1/6)
    ```
  
    ```py
    # Cumulative probabilities
    pgeom(np.arange(0, 21), 1/6)
    ```
  
  R equivalent:
  pgeom(0:20, 1/6)

<a id="kma_pas.distributions.qgeom"></a>

#### qgeom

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

#### rgeom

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

    ```py
    # Simulate 100 rolls of a die until getting a 6
    rgeom(100, 1/6)
    ```

<a id="kma_pas.distributions.dhyper"></a>

#### dhyper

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

    ```py
    # Deck of cards: 10 hearts, 15 other red cards
    # Draw 18 cards, what's P(X hearts)?
    dhyper(np.arange(0, 12), 10, 15, 18)
    ```
  
  R equivalent:
  dhyper(0:11, 10, 15, 18)

<a id="kma_pas.distributions.phyper"></a>

#### phyper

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

    ```py
    # P(X <= i) for i in 0:11
    i = np.arange(0, 12)
    phyper(i, 10, 15, 18)
    ```
  
  R equivalent:
  phyper(0:11, 10, 15, 18)

<a id="kma_pas.distributions.qhyper"></a>

#### qhyper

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

#### rhyper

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

    ```py
    # Simulate 100 draws
    rhyper(100, 10, 15, 18)
    ```

