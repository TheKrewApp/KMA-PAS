# Table of Contents

* [kma\_pas.distributions](#kma_pas_distributions)
  * [DensityFunction](#kma_pas_distributions_DensityFunction)
  * [CumulativeFunction](#kma_pas_distributions_CumulativeFunction)
  * [QuantileFunction](#kma_pas_distributions_QuantileFunction)
  * [RandomFunction](#kma_pas_distributions_RandomFunction)
  * [dnorm](#kma_pas_distributions_dnorm)
  * [pnorm](#kma_pas_distributions_pnorm)
  * [qnorm](#kma_pas_distributions_qnorm)
  * [rnorm](#kma_pas_distributions_rnorm)
  * [dunif](#kma_pas_distributions_dunif)
  * [punif](#kma_pas_distributions_punif)
  * [runif](#kma_pas_distributions_runif)
  * [dbinom](#kma_pas_distributions_dbinom)
  * [pbinom](#kma_pas_distributions_pbinom)
  * [qbinom](#kma_pas_distributions_qbinom)
  * [rbinom](#kma_pas_distributions_rbinom)
  * [dpois](#kma_pas_distributions_dpois)
  * [ppois](#kma_pas_distributions_ppois)
  * [qpois](#kma_pas_distributions_qpois)
  * [rpois](#kma_pas_distributions_rpois)
  * [dgeom](#kma_pas_distributions_dgeom)
  * [pgeom](#kma_pas_distributions_pgeom)
  * [qgeom](#kma_pas_distributions_qgeom)
  * [rgeom](#kma_pas_distributions_rgeom)
  * [dhyper](#kma_pas_distributions_dhyper)
  * [phyper](#kma_pas_distributions_phyper)
  * [qhyper](#kma_pas_distributions_qhyper)
  * [rhyper](#kma_pas_distributions_rhyper)
  * [dlnorm](#kma_pas_distributions_dlnorm)
  * [plnorm](#kma_pas_distributions_plnorm)
  * [qlnorm](#kma_pas_distributions_qlnorm)
  * [dexp](#kma_pas_distributions_dexp)
  * [pexp](#kma_pas_distributions_pexp)
  * [qexp](#kma_pas_distributions_qexp)
  * [dlogis](#kma_pas_distributions_dlogis)
  * [plogis](#kma_pas_distributions_plogis)
  * [qlogis](#kma_pas_distributions_qlogis)
  * [dbeta](#kma_pas_distributions_dbeta)
  * [pbeta](#kma_pas_distributions_pbeta)
  * [qbeta](#kma_pas_distributions_qbeta)
  * [dgamma](#kma_pas_distributions_dgamma)
  * [pgamma](#kma_pas_distributions_pgamma)
  * [qgamma](#kma_pas_distributions_qgamma)
  * [rgamma](#kma_pas_distributions_rgamma)
  * [rbeta](#kma_pas_distributions_rbeta)
  * [rexp](#kma_pas_distributions_rexp)


---
<h3 id="kma_pas_distributions">kma\_pas.distributions</h3>


---
<h3 id="kma_pas_distributions_DensityFunction">DensityFunction</h3>

```python
class DensityFunction(Protocol)
```

Protocol for density/mass functions (d*).

All d* functions take x value(s) and distribution-specific parameters.


---
<h3 id="kma_pas_distributions_CumulativeFunction">CumulativeFunction</h3>

```python
class CumulativeFunction(Protocol)
```

Protocol for cumulative distribution functions (p*).

All p* functions take q value(s), distribution-specific parameters,
and lower_tail parameter.


---
<h3 id="kma_pas_distributions_QuantileFunction">QuantileFunction</h3>

```python
class QuantileFunction(Protocol)
```

Protocol for quantile functions (q*).

All q* functions take p value(s), distribution-specific parameters,
and lower_tail parameter.


---
<h3 id="kma_pas_distributions_RandomFunction">RandomFunction</h3>

```python
class RandomFunction(Protocol)
```

Protocol for random variate generators (r*).

All r* functions take n (number of samples) and distribution-specific parameters.


---
<h3 id="kma_pas_distributions_dnorm">dnorm</h3>

```python
def dnorm(x: Union[float, np.ndarray, pd.Series],
          mean: float = 0,
          sd: float = 1) -> Union[float, np.ndarray]
```

Calculate normal distribution density (like R's dnorm()).

Returns the probability density function (PDF) value at x for a normal distribution.

<h4>Arguments:</h4>

- `x` _float | np.ndarray | pd.Series_ - Value(s) at which to evaluate density
- `mean` _float, optional_ - Mean of the normal distribution. Default: 0
- `sd` _float, optional_ - Standard deviation. Default: 1
  

<h4>Returns:</h4>

  float | np.ndarray: Density value(s) at x
  

<h4>Example:</h4>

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
  

<h4>Notes:</h4>

  This is the probability density, not probability!
  For cumulative probability, use pnorm().


---
<h3 id="kma_pas_distributions_pnorm">pnorm</h3>

```python
def pnorm(q: Union[float, np.ndarray, pd.Series],
          mean: float = 0,
          sd: float = 1,
          lower_tail: bool = True) -> Union[float, np.ndarray]
```

Calculate normal distribution cumulative probability (like R's pnorm()).

Returns P(X <= q) for a normal distribution.

<h4>Arguments:</h4>

- `q` _float | np.ndarray | pd.Series_ - Quantile value(s)
- `mean` _float, optional_ - Mean of the normal distribution. Default: 0
- `sd` _float, optional_ - Standard deviation. Default: 1
- `lower_tail` _bool, optional_ - If True, returns P(X <= q), else P(X > q). Default: True
  

<h4>Returns:</h4>

  float | np.ndarray: Probability value(s)
  

<h4>Example:</h4>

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


---
<h3 id="kma_pas_distributions_qnorm">qnorm</h3>

```python
def qnorm(p: Union[float, np.ndarray, pd.Series],
          mean: float = 0,
          sd: float = 1,
          lower_tail: bool = True) -> Union[float, np.ndarray]
```

Calculate normal distribution quantiles (like R's qnorm()).

Returns the value x such that P(X <= x) = p for a normal distribution.

<h4>Arguments:</h4>

- `p` _float | np.ndarray | pd.Series_ - Probability value(s) between 0 and 1
- `mean` _float, optional_ - Mean of the normal distribution. Default: 0
- `sd` _float, optional_ - Standard deviation. Default: 1
- `lower_tail` _bool, optional_ - If True, p is P(X <= x), else P(X > x). Default: True
  

<h4>Returns:</h4>

  float | np.ndarray: Quantile value(s)
  

<h4>Example:</h4>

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


---
<h3 id="kma_pas_distributions_rnorm">rnorm</h3>

```python
def rnorm(n: int, mean: float = 0, sd: float = 1) -> np.ndarray
```

Generate random normal variates (like R's rnorm()).

<h4>Arguments:</h4>

- `n` _int_ - Number of observations to generate
- `mean` _float, optional_ - Mean of the normal distribution. Default: 0
- `sd` _float, optional_ - Standard deviation. Default: 1
  

<h4>Returns:</h4>

- `np.ndarray` - Array of n random values from normal distribution
  

<h4>Example:</h4>

```python
# Generate 10 random values from standard normal
rnorm(10)
```
  
```python
# Generate 100 values from N(5, 2)
rnorm(100, mean=5, sd=2)
```
  

<h4>Notes:</h4>

  Use np.random.seed() to set seed for reproducibility.


---
<h3 id="kma_pas_distributions_dunif">dunif</h3>

```python
def dunif(x: Union[float, np.ndarray, pd.Series],
          min: float = 0,
          max: float = 1) -> Union[float, np.ndarray]
```

Calculate uniform distribution density (like R's dunif()).

<h4>Arguments:</h4>

- `x` _float | np.ndarray | pd.Series_ - Value(s) at which to evaluate density
- `min` _float, optional_ - Minimum value of uniform distribution. Default: 0
- `max` _float, optional_ - Maximum value of uniform distribution. Default: 1
  

<h4>Returns:</h4>

  float | np.ndarray: Density value(s)


---
<h3 id="kma_pas_distributions_punif">punif</h3>

```python
def punif(q: Union[float, np.ndarray, pd.Series],
          min: float = 0,
          max: float = 1,
          lower_tail: bool = True) -> Union[float, np.ndarray]
```

Calculate uniform distribution cumulative probability (like R's punif()).

<h4>Arguments:</h4>

- `q` _float | np.ndarray | pd.Series_ - Quantile value(s)
- `min` _float, optional_ - Minimum value of uniform distribution. Default: 0
- `max` _float, optional_ - Maximum value of uniform distribution. Default: 1
- `lower_tail` _bool, optional_ - If True, returns P(X <= q). Default: True
  

<h4>Returns:</h4>

  float | np.ndarray: Probability value(s)


---
<h3 id="kma_pas_distributions_runif">runif</h3>

```python
def runif(n: int, min: float = 0, max: float = 1) -> np.ndarray
```

Generate random uniform variates (like R's runif()).

<h4>Arguments:</h4>

- `n` _int_ - Number of observations to generate
- `min` _float, optional_ - Minimum value. Default: 0
- `max` _float, optional_ - Maximum value. Default: 1
  

<h4>Returns:</h4>

- `np.ndarray` - Array of n random values from uniform distribution


---
<h3 id="kma_pas_distributions_dbinom">dbinom</h3>

```python
def dbinom(x: Union[int, np.ndarray, pd.Series], size: int,
           prob: float) -> Union[float, np.ndarray]
```

Calculate binomial distribution probability mass function (like R's dbinom()).

<h4>Arguments:</h4>

- `x` _int | np.ndarray | pd.Series_ - Number of successes
- `size` _int_ - Number of trials
- `prob` _float_ - Probability of success (0 to 1)
  

<h4>Returns:</h4>

  float | np.ndarray: Probability mass at x
  

<h4>Example:</h4>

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


---
<h3 id="kma_pas_distributions_pbinom">pbinom</h3>

```python
def pbinom(q: Union[int, np.ndarray, pd.Series],
           size: int,
           prob: float,
           lower_tail: bool = True) -> Union[float, np.ndarray]
```

Calculate binomial distribution cumulative probability (like R's pbinom()).

<h4>Arguments:</h4>

- `q` _int | np.ndarray | pd.Series_ - Quantile (number of successes)
- `size` _int_ - Number of trials
- `prob` _float_ - Probability of success
- `lower_tail` _bool, optional_ - If True, P(X <= q), else P(X > q). Default: True
  

<h4>Returns:</h4>

  float | np.ndarray: Cumulative probability
  

<h4>Example:</h4>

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


---
<h3 id="kma_pas_distributions_qbinom">qbinom</h3>

```python
def qbinom(p: Union[float, np.ndarray, pd.Series],
           size: int,
           prob: float,
           lower_tail: bool = True) -> Union[int, np.ndarray]
```

Calculate binomial distribution quantiles (like R's qbinom()).

<h4>Arguments:</h4>

- `p` _float | np.ndarray | pd.Series_ - Probability (0 to 1)
- `size` _int_ - Number of trials
- `prob` _float_ - Probability of success
- `lower_tail` _bool, optional_ - If True, returns q where P(X <= q) = p. Default: True
  

<h4>Returns:</h4>

  int | np.ndarray: Quantile value(s)
  

<h4>Example:</h4>

```python
# How many successes for 50th percentile?
qbinom(0.5, 10, 0.5)
```


---
<h3 id="kma_pas_distributions_rbinom">rbinom</h3>

```python
def rbinom(n: int, size: int, prob: float) -> np.ndarray
```

Generate random binomial variates (like R's rbinom()).

<h4>Arguments:</h4>

- `n` _int_ - Number of observations to generate
- `size` _int_ - Number of trials for each observation
- `prob` _float_ - Probability of success
  

<h4>Returns:</h4>

- `np.ndarray` - Array of n random values
  

<h4>Example:</h4>

```python
# Simulate 100 sets of 10 coin flips
rbinom(100, 10, 0.5)
```


---
<h3 id="kma_pas_distributions_dpois">dpois</h3>

```python
def dpois(x: Union[int, np.ndarray, pd.Series],
          lambda_: float) -> Union[float, np.ndarray]
```

Calculate Poisson distribution probability mass function (like R's dpois()).

<h4>Arguments:</h4>

- `x` _int | np.ndarray | pd.Series_ - Number of events
- `lambda_` _float_ - Average rate (mean) of events
  

<h4>Returns:</h4>

  float | np.ndarray: Probability mass at x
  

<h4>Example:</h4>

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


---
<h3 id="kma_pas_distributions_ppois">ppois</h3>

```python
def ppois(q: Union[int, np.ndarray, pd.Series],
          lambda_: float,
          lower_tail: bool = True) -> Union[float, np.ndarray]
```

Calculate Poisson distribution cumulative probability (like R's ppois()).

<h4>Arguments:</h4>

- `q` _int | np.ndarray | pd.Series_ - Quantile
- `lambda_` _float_ - Average rate of events
- `lower_tail` _bool, optional_ - If True, P(X <= q). Default: True
  

<h4>Returns:</h4>

  float | np.ndarray: Cumulative probability
  

<h4>Example:</h4>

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


---
<h3 id="kma_pas_distributions_qpois">qpois</h3>

```python
def qpois(p: Union[float, np.ndarray, pd.Series],
          lambda_: float,
          lower_tail: bool = True) -> Union[int, np.ndarray]
```

Calculate Poisson distribution quantiles (like R's qpois()).

<h4>Arguments:</h4>

- `p` _float | np.ndarray | pd.Series_ - Probability
- `lambda_` _float_ - Average rate of events
- `lower_tail` _bool, optional_ - If True, returns q where P(X <= q) = p. Default: True
  

<h4>Returns:</h4>

  int | np.ndarray: Quantile value(s)


---
<h3 id="kma_pas_distributions_rpois">rpois</h3>

```python
def rpois(n: int, lambda_: float) -> np.ndarray
```

Generate random Poisson variates (like R's rpois()).

<h4>Arguments:</h4>

- `n` _int_ - Number of observations to generate
- `lambda_` _float_ - Average rate of events
  

<h4>Returns:</h4>

- `np.ndarray` - Array of n random values
  

<h4>Example:</h4>

```python
# Simulate 100 observations with mean 5
rpois(100, 5)
```


---
<h3 id="kma_pas_distributions_dgeom">dgeom</h3>

```python
def dgeom(x: Union[int, np.ndarray, pd.Series],
          prob: float) -> Union[float, np.ndarray]
```

Calculate geometric distribution probability mass function (like R's dgeom()).

Number of failures before first success.

<h4>Arguments:</h4>

- `x` _int | np.ndarray | pd.Series_ - Number of failures
- `prob` _float_ - Probability of success
  

<h4>Returns:</h4>

  float | np.ndarray: Probability mass at x
  

<h4>Example:</h4>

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


---
<h3 id="kma_pas_distributions_pgeom">pgeom</h3>

```python
def pgeom(q: Union[int, np.ndarray, pd.Series],
          prob: float,
          lower_tail: bool = True) -> Union[float, np.ndarray]
```

Calculate geometric distribution cumulative probability (like R's pgeom()).

<h4>Arguments:</h4>

- `q` _int | np.ndarray | pd.Series_ - Number of failures
- `prob` _float_ - Probability of success
- `lower_tail` _bool, optional_ - If True, P(X <= q). Default: True
  

<h4>Returns:</h4>

  float | np.ndarray: Cumulative probability
  

<h4>Example:</h4>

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


---
<h3 id="kma_pas_distributions_qgeom">qgeom</h3>

```python
def qgeom(p: Union[float, np.ndarray, pd.Series],
          prob: float,
          lower_tail: bool = True) -> Union[int, np.ndarray]
```

Calculate geometric distribution quantiles (like R's qgeom()).

<h4>Arguments:</h4>

- `p` _float | np.ndarray | pd.Series_ - Probability
- `prob` _float_ - Probability of success
- `lower_tail` _bool, optional_ - If True, returns q where P(X <= q) = p. Default: True
  

<h4>Returns:</h4>

  int | np.ndarray: Quantile value(s)


---
<h3 id="kma_pas_distributions_rgeom">rgeom</h3>

```python
def rgeom(n: int, prob: float) -> np.ndarray
```

Generate random geometric variates (like R's rgeom()).

<h4>Arguments:</h4>

- `n` _int_ - Number of observations to generate
- `prob` _float_ - Probability of success
  

<h4>Returns:</h4>

- `np.ndarray` - Array of n random values (number of failures)
  

<h4>Example:</h4>

```python
# Simulate 100 rolls of a die until getting a 6
rgeom(100, 1/6)
```


---
<h3 id="kma_pas_distributions_dhyper">dhyper</h3>

```python
def dhyper(x: Union[int, np.ndarray, pd.Series], m: int, n: int,
           k: int) -> Union[float, np.ndarray]
```

Calculate hypergeometric distribution probability mass function (like R's dhyper()).

Sampling without replacement from finite population.

<h4>Arguments:</h4>

- `x` _int | np.ndarray | pd.Series_ - Number of success draws
- `m` _int_ - Number of success states in population
- `n` _int_ - Number of failure states in population
- `k` _int_ - Number of draws (sample size)
  

<h4>Returns:</h4>

  float | np.ndarray: Probability mass at x
  

<h4>Example:</h4>

```python
# Deck of cards: 10 hearts, 15 other red cards
# Draw 18 cards, what's P(X hearts)?
dhyper(np.arange(0, 12), 10, 15, 18)
```
  
  R equivalent:
  dhyper(0:11, 10, 15, 18)


---
<h3 id="kma_pas_distributions_phyper">phyper</h3>

```python
def phyper(q: Union[int, np.ndarray, pd.Series],
           m: int,
           n: int,
           k: int,
           lower_tail: bool = True) -> Union[float, np.ndarray]
```

Calculate hypergeometric distribution cumulative probability (like R's phyper()).

<h4>Arguments:</h4>

- `q` _int | np.ndarray | pd.Series_ - Quantile (number of successes)
- `m` _int_ - Number of success states in population
- `n` _int_ - Number of failure states in population
- `k` _int_ - Number of draws
- `lower_tail` _bool, optional_ - If True, P(X <= q). Default: True
  

<h4>Returns:</h4>

  float | np.ndarray: Cumulative probability
  

<h4>Example:</h4>

```python
# P(X <= i) for i in 0:11
i = np.arange(0, 12)
phyper(i, 10, 15, 18)
```
  
  R equivalent:
  phyper(0:11, 10, 15, 18)


---
<h3 id="kma_pas_distributions_qhyper">qhyper</h3>

```python
def qhyper(p: Union[float, np.ndarray, pd.Series],
           m: int,
           n: int,
           k: int,
           lower_tail: bool = True) -> Union[int, np.ndarray]
```

Calculate hypergeometric distribution quantiles (like R's qhyper()).

<h4>Arguments:</h4>

- `p` _float | np.ndarray | pd.Series_ - Probability
- `m` _int_ - Number of success states in population
- `n` _int_ - Number of failure states in population
- `k` _int_ - Number of draws
- `lower_tail` _bool, optional_ - If True, returns q where P(X <= q) = p. Default: True
  

<h4>Returns:</h4>

  int | np.ndarray: Quantile value(s)


---
<h3 id="kma_pas_distributions_rhyper">rhyper</h3>

```python
def rhyper(nn: int, m: int, n: int, k: int) -> np.ndarray
```

Generate random hypergeometric variates (like R's rhyper()).

<h4>Arguments:</h4>

- `nn` _int_ - Number of observations to generate
- `m` _int_ - Number of success states in population
- `n` _int_ - Number of failure states in population
- `k` _int_ - Number of draws
  

<h4>Returns:</h4>

- `np.ndarray` - Array of nn random values
  

<h4>Example:</h4>

```python
# Simulate 100 draws
rhyper(100, 10, 15, 18)
```


---
<h3 id="kma_pas_distributions_dlnorm">dlnorm</h3>

```python
def dlnorm(x: Union[float, np.ndarray, pd.Series],
           mean: float = 0,
           sd: float = 1) -> Union[float, np.ndarray]
```

Calculate lognormal distribution density (like R's dlnorm()).

Returns the probability density function (PDF) value at x for a lognormal distribution.

A variable X has lognormal distribution if ln(X) ~ N(mean, sd^2).

<h4>Arguments:</h4>

- `x` _float | np.ndarray | pd.Series_ - Value(s) at which to evaluate density (must be > 0)
- `mean` _float, optional_ - Mean of log(X). Default: 0
- `sd` _float, optional_ - Standard deviation of log(X). Default: 1
  

<h4>Returns:</h4>

  float | np.ndarray: Density value(s) at x
  

<h4>Example:</h4>

```python
# Density at x = 1
dlnorm(1, mean=0, sd=1)
```
  

<h4>Notes:</h4>

  - Mean of X: exp(mean + sd^2/2)
  - Variance of X: (exp(sd^2) - 1) * exp(2*mean + sd^2)
  
  R equivalent:
  dlnorm(x, mean, sd)


---
<h3 id="kma_pas_distributions_plnorm">plnorm</h3>

```python
def plnorm(q: Union[float, np.ndarray, pd.Series],
           mean: float = 0,
           sd: float = 1,
           lower_tail: bool = True) -> Union[float, np.ndarray]
```

Calculate lognormal distribution cumulative probability (like R's plnorm()).

Returns P(X <= q) for a lognormal distribution.

<h4>Arguments:</h4>

- `q` _float | np.ndarray | pd.Series_ - Quantile value(s)
- `mean` _float, optional_ - Mean of log(X). Default: 0
- `sd` _float, optional_ - Standard deviation of log(X). Default: 1
- `lower_tail` _bool, optional_ - If True, returns P(X <= q), else P(X > q). Default: True
  

<h4>Returns:</h4>

  float | np.ndarray: Probability value(s)
  

<h4>Example:</h4>

```python
# P(X <= 1) for LN(0, 1)
plnorm(1, mean=0, sd=1)  # Should be 0.5 (median)
```
  
  R equivalent:
  plnorm(q, mean, sd, lower.tail=TRUE)


---
<h3 id="kma_pas_distributions_qlnorm">qlnorm</h3>

```python
def qlnorm(p: Union[float, np.ndarray, pd.Series],
           mean: float = 0,
           sd: float = 1,
           lower_tail: bool = True) -> Union[float, np.ndarray]
```

Calculate lognormal distribution quantiles (like R's qlnorm()).

Returns the value x such that P(X <= x) = p for a lognormal distribution.

<h4>Arguments:</h4>

- `p` _float | np.ndarray | pd.Series_ - Probability value(s) between 0 and 1
- `mean` _float, optional_ - Mean of log(X). Default: 0
- `sd` _float, optional_ - Standard deviation of log(X). Default: 1
- `lower_tail` _bool, optional_ - If True, p = P(X <= x), else p = P(X > x). Default: True
  

<h4>Returns:</h4>

  float | np.ndarray: Quantile value(s)
  

<h4>Example:</h4>

```python
# Median of LN(0, 1)
qlnorm(0.5, mean=0, sd=1)  # Returns 1.0

# First quartile
qlnorm(0.25, mean=0, sd=1)
```
  
  R equivalent:
  qlnorm(p, mean, sd, lower.tail=TRUE)


---
<h3 id="kma_pas_distributions_dexp">dexp</h3>

```python
def dexp(x: Union[float, np.ndarray, pd.Series],
         rate: float = 1) -> Union[float, np.ndarray]
```

Calculate exponential distribution density (like R's dexp()).

Returns the probability density function (PDF) value at x for an exponential distribution.

<h4>Arguments:</h4>

- `x` _float | np.ndarray | pd.Series_ - Value(s) at which to evaluate density (must be >= 0)
- `rate` _float, optional_ - Rate parameter (lambda). Default: 1
  

<h4>Returns:</h4>

  float | np.ndarray: Density value(s) at x
  

<h4>Example:</h4>

```python
# Density at x = 1 with rate = 2
dexp(1, rate=2)
```
  

<h4>Notes:</h4>

  - Mean: 1/rate
  - Variance: 1/rate^2
  - CDF: P(X <= t) = 1 - exp(-rate * t)
  
  R equivalent:
  dexp(x, rate)


---
<h3 id="kma_pas_distributions_pexp">pexp</h3>

```python
def pexp(q: Union[float, np.ndarray, pd.Series],
         rate: float = 1,
         lower_tail: bool = True) -> Union[float, np.ndarray]
```

Calculate exponential distribution cumulative probability (like R's pexp()).

Returns P(X <= q) for an exponential distribution.

<h4>Arguments:</h4>

- `q` _float | np.ndarray | pd.Series_ - Quantile value(s)
- `rate` _float, optional_ - Rate parameter (lambda). Default: 1
- `lower_tail` _bool, optional_ - If True, returns P(X <= q), else P(X > q). Default: True
  

<h4>Returns:</h4>

  float | np.ndarray: Probability value(s)
  

<h4>Example:</h4>

```python
# P(X <= 2) with rate = 0.5
pexp(2, rate=0.5)

# P(X > 2) with rate = 0.5
pexp(2, rate=0.5, lower_tail=False)
```
  

<h4>Notes:</h4>

- `Formula` - P(X <= t) = 1 - exp(-rate * t)
  
  R equivalent:
  pexp(q, rate, lower.tail=TRUE)


---
<h3 id="kma_pas_distributions_qexp">qexp</h3>

```python
def qexp(p: Union[float, np.ndarray, pd.Series],
         rate: float = 1,
         lower_tail: bool = True) -> Union[float, np.ndarray]
```

Calculate exponential distribution quantiles (like R's qexp()).

Returns the value x such that P(X <= x) = p for an exponential distribution.

<h4>Arguments:</h4>

- `p` _float | np.ndarray | pd.Series_ - Probability value(s) between 0 and 1
- `rate` _float, optional_ - Rate parameter (lambda). Default: 1
- `lower_tail` _bool, optional_ - If True, p = P(X <= x), else p = P(X > x). Default: True
  

<h4>Returns:</h4>

  float | np.ndarray: Quantile value(s)
  

<h4>Example:</h4>

```python
# Median with rate = 0.5
qexp(0.5, rate=0.5)

# 90th percentile
qexp(0.9, rate=0.5)
```
  
  R equivalent:
  qexp(p, rate, lower.tail=TRUE)


---
<h3 id="kma_pas_distributions_dlogis">dlogis</h3>

```python
def dlogis(x: Union[float, np.ndarray, pd.Series],
           location: float = 0,
           scale: float = 1) -> Union[float, np.ndarray]
```

Calculate logistic distribution density (like R's dlogis()).

Returns the probability density function (PDF) value at x for a logistic distribution.

<h4>Arguments:</h4>

- `x` _float | np.ndarray | pd.Series_ - Value(s) at which to evaluate density
- `location` _float, optional_ - Location parameter (mean). Default: 0
- `scale` _float, optional_ - Scale parameter. Default: 1
  

<h4>Returns:</h4>

  float | np.ndarray: Density value(s) at x
  

<h4>Example:</h4>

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


---
<h3 id="kma_pas_distributions_plogis">plogis</h3>

```python
def plogis(q: Union[float, np.ndarray, pd.Series],
           location: float = 0,
           scale: float = 1,
           lower_tail: bool = True) -> Union[float, np.ndarray]
```

Calculate logistic distribution cumulative probability (like R's plogis()).

Returns P(X <= q) for a logistic distribution.

<h4>Arguments:</h4>

- `q` _float | np.ndarray | pd.Series_ - Quantile value(s)
- `location` _float, optional_ - Location parameter. Default: 0
- `scale` _float, optional_ - Scale parameter. Default: 1
- `lower_tail` _bool, optional_ - If True, returns P(X <= q), else P(X > q). Default: True
  

<h4>Returns:</h4>

  float | np.ndarray: Probability value(s)
  

<h4>Example:</h4>

```python
# P(X <= 0) for standard logistic
plogis(0)  # Returns 0.5
```
  
  R equivalent:
  plogis(q, location, scale, lower.tail=TRUE)


---
<h3 id="kma_pas_distributions_qlogis">qlogis</h3>

```python
def qlogis(p: Union[float, np.ndarray, pd.Series],
           location: float = 0,
           scale: float = 1,
           lower_tail: bool = True) -> Union[float, np.ndarray]
```

Calculate logistic distribution quantiles (like R's qlogis()).

Returns the value x such that P(X <= x) = p for a logistic distribution.

<h4>Arguments:</h4>

- `p` _float | np.ndarray | pd.Series_ - Probability value(s) between 0 and 1
- `location` _float, optional_ - Location parameter. Default: 0
- `scale` _float, optional_ - Scale parameter. Default: 1
- `lower_tail` _bool, optional_ - If True, p = P(X <= x), else p = P(X > x). Default: True
  

<h4>Returns:</h4>

  float | np.ndarray: Quantile value(s)
  

<h4>Example:</h4>

```python
# Median of standard logistic
qlogis(0.5)  # Returns 0.0
```
  
  R equivalent:
  qlogis(p, location, scale, lower.tail=TRUE)


---
<h3 id="kma_pas_distributions_dbeta">dbeta</h3>

```python
def dbeta(x: Union[float, np.ndarray, pd.Series], shape1: float,
          shape2: float) -> Union[float, np.ndarray]
```

Calculate beta distribution density (like R's dbeta()).

Returns the probability density function (PDF) value at x for a beta distribution.

<h4>Arguments:</h4>

- `x` _float | np.ndarray | pd.Series_ - Value(s) at which to evaluate density (0 to 1)
- `shape1` _float_ - First shape parameter (alpha, a > 0)
- `shape2` _float_ - Second shape parameter (beta, b > 0)
  

<h4>Returns:</h4>

  float | np.ndarray: Density value(s) at x
  

<h4>Example:</h4>

```python
# Density for Beta(2, 5)
x = seq(0, 1, length_out=200)
y = dbeta(x, shape1=2, shape2=5)
plot_line(ax, y, x=x)
```
  

<h4>Notes:</h4>

  - Mean: shape1 / (shape1 + shape2)
  - Mode (if shape1, shape2 > 1): (shape1 - 1) / (shape1 + shape2 - 2)
  
  R equivalent:
  dbeta(x, shape1, shape2)


---
<h3 id="kma_pas_distributions_pbeta">pbeta</h3>

```python
def pbeta(q: Union[float, np.ndarray, pd.Series],
          shape1: float,
          shape2: float,
          lower_tail: bool = True) -> Union[float, np.ndarray]
```

Calculate beta distribution cumulative probability (like R's pbeta()).

Returns P(X <= q) for a beta distribution.

<h4>Arguments:</h4>

- `q` _float | np.ndarray | pd.Series_ - Quantile value(s)
- `shape1` _float_ - First shape parameter (alpha)
- `shape2` _float_ - Second shape parameter (beta)
- `lower_tail` _bool, optional_ - If True, returns P(X <= q), else P(X > q). Default: True
  

<h4>Returns:</h4>

  float | np.ndarray: Probability value(s)
  

<h4>Example:</h4>

```python
# P(X <= 0.5) for Beta(2, 5)
pbeta(0.5, shape1=2, shape2=5)
```
  
  R equivalent:
  pbeta(q, shape1, shape2, lower.tail=TRUE)


---
<h3 id="kma_pas_distributions_qbeta">qbeta</h3>

```python
def qbeta(p: Union[float, np.ndarray, pd.Series],
          shape1: float,
          shape2: float,
          lower_tail: bool = True) -> Union[float, np.ndarray]
```

Calculate beta distribution quantiles (like R's qbeta()).

Returns the value x such that P(X <= x) = p for a beta distribution.

<h4>Arguments:</h4>

- `p` _float | np.ndarray | pd.Series_ - Probability value(s) between 0 and 1
- `shape1` _float_ - First shape parameter (alpha)
- `shape2` _float_ - Second shape parameter (beta)
- `lower_tail` _bool, optional_ - If True, p = P(X <= x), else p = P(X > x). Default: True
  

<h4>Returns:</h4>

  float | np.ndarray: Quantile value(s)
  

<h4>Example:</h4>

```python
# Median of Beta(2, 5)
qbeta(0.5, shape1=2, shape2=5)
```
  
  R equivalent:
  qbeta(p, shape1, shape2, lower.tail=TRUE)


---
<h3 id="kma_pas_distributions_dgamma">dgamma</h3>

```python
def dgamma(x: Union[float, np.ndarray, pd.Series],
           shape: float,
           rate: float = None,
           scale: float = None) -> Union[float, np.ndarray]
```

Calculate gamma distribution density (like R's dgamma()).

Returns the probability density function (PDF) value at x for a gamma distribution.

<h4>Arguments:</h4>

- `x` _float | np.ndarray | pd.Series_ - Value(s) at which to evaluate density (x >= 0)
- `shape` _float_ - Shape parameter (k, alpha > 0)
- `rate` _float, optional_ - Rate parameter (1/scale). Default: None
- `scale` _float, optional_ - Scale parameter (1/rate). Default: None
- `Note` - Specify either rate OR scale, not both. If neither specified, rate=1.
  

<h4>Returns:</h4>

  float | np.ndarray: Density value(s) at x
  

<h4>Example:</h4>

```python
# Density for Gamma(3, rate=1.5)
x = seq(0, 10, length_out=200)
y = dgamma(x, shape=3, rate=1.5)
plot_line(ax, y, x=x)

# Equivalent using scale
y = dgamma(x, shape=3, scale=1/1.5)
```
  

<h4>Notes:</h4>

  - Mean: shape * scale = shape / rate
  - Variance: shape * scale^2 = shape / rate^2
  
  R equivalent:
  dgamma(x, shape, rate) or dgamma(x, shape, scale=scale)


---
<h3 id="kma_pas_distributions_pgamma">pgamma</h3>

```python
def pgamma(q: Union[float, np.ndarray, pd.Series],
           shape: float,
           rate: float = None,
           scale: float = None,
           lower_tail: bool = True) -> Union[float, np.ndarray]
```

Calculate gamma distribution cumulative probability (like R's pgamma()).

Returns P(X <= q) for a gamma distribution.

<h4>Arguments:</h4>

- `q` _float | np.ndarray | pd.Series_ - Quantile value(s)
- `shape` _float_ - Shape parameter (k, alpha)
- `rate` _float, optional_ - Rate parameter (1/scale). Default: None
- `scale` _float, optional_ - Scale parameter (1/rate). Default: None
- `lower_tail` _bool, optional_ - If True, returns P(X <= q), else P(X > q). Default: True
  

<h4>Returns:</h4>

  float | np.ndarray: Probability value(s)
  

<h4>Example:</h4>

```python
# P(X <= 2) for Gamma(3, rate=1.5)
pgamma(2, shape=3, rate=1.5)
```
  
  R equivalent:
  pgamma(q, shape, rate, lower.tail=TRUE)


---
<h3 id="kma_pas_distributions_qgamma">qgamma</h3>

```python
def qgamma(p: Union[float, np.ndarray, pd.Series],
           shape: float,
           rate: float = None,
           scale: float = None,
           lower_tail: bool = True) -> Union[float, np.ndarray]
```

Calculate gamma distribution quantiles (like R's qgamma()).

Returns the value x such that P(X <= x) = p for a gamma distribution.

<h4>Arguments:</h4>

- `p` _float | np.ndarray | pd.Series_ - Probability value(s) between 0 and 1
- `shape` _float_ - Shape parameter (k, alpha)
- `rate` _float, optional_ - Rate parameter (1/scale). Default: None
- `scale` _float, optional_ - Scale parameter (1/rate). Default: None
- `lower_tail` _bool, optional_ - If True, p = P(X <= x), else p = P(X > x). Default: True
  

<h4>Returns:</h4>

  float | np.ndarray: Quantile value(s)
  

<h4>Example:</h4>

```python
# Median of Gamma(3, rate=1.5)
qgamma(0.5, shape=3, rate=1.5)
```
  
  R equivalent:
  qgamma(p, shape, rate, lower.tail=TRUE)


---
<h3 id="kma_pas_distributions_rgamma">rgamma</h3>

```python
def rgamma(n: int,
           shape: float,
           rate: float = None,
           scale: float = None) -> np.ndarray
```

Generate random gamma variates (like R's rgamma()).

<h4>Arguments:</h4>

- `n` _int_ - Number of observations to generate
- `shape` _float_ - Shape parameter (k, alpha)
- `rate` _float, optional_ - Rate parameter (1/scale). Default: None
- `scale` _float, optional_ - Scale parameter (1/rate). Default: None
  

<h4>Returns:</h4>

- `np.ndarray` - Array of n random values from gamma distribution
  

<h4>Example:</h4>

```python
rgamma(100, shape=2, rate=0.5)
```
  
  R equivalent:
  rgamma(n, shape, rate)


---
<h3 id="kma_pas_distributions_rbeta">rbeta</h3>

```python
def rbeta(n: int, shape1: float, shape2: float) -> np.ndarray
```

Generate random beta variates (like R's rbeta()).

<h4>Arguments:</h4>

- `n` _int_ - Number of observations to generate
- `shape1` _float_ - First shape parameter (alpha)
- `shape2` _float_ - Second shape parameter (beta)
  

<h4>Returns:</h4>

- `np.ndarray` - Array of n random values from beta distribution
  

<h4>Example:</h4>

```python
rbeta(100, shape1=2, shape2=5)
```
  
  R equivalent:
  rbeta(n, shape1, shape2)


---
<h3 id="kma_pas_distributions_rexp">rexp</h3>

```python
def rexp(n: int, rate: float = 1) -> np.ndarray
```

Generate random exponential variates (like R's rexp()).

<h4>Arguments:</h4>

- `n` _int_ - Number of observations to generate
- `rate` _float, optional_ - Rate parameter (1/mean). Default: 1
  

<h4>Returns:</h4>

- `np.ndarray` - Array of n random values from exponential distribution
  

<h4>Example:</h4>

```python
rexp(100, rate=0.5)  # mean = 2
```
  
  R equivalent:
  rexp(n, rate)

