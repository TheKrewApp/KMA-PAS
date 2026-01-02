"""Tests for distribution functions (distributions.py)."""

import pytest
import numpy as np
import pandas as pd
from scipy import stats

from kma_pas.distributions import (
    dnorm, pnorm, qnorm, rnorm,
    qt,
    dunif, punif, runif,
    dbinom, pbinom, qbinom, rbinom,
    dpois, ppois, qpois, rpois,
    dgeom, pgeom, qgeom, rgeom,
    dhyper, phyper, qhyper, rhyper,
    dlnorm, plnorm, qlnorm,
    dexp, pexp, qexp,
    dlogis, plogis, qlogis,
    dbeta, pbeta, qbeta,
    dgamma, pgamma, qgamma,
)


# ============================================================================
# Normal Distribution Tests
# ============================================================================

def test_dnorm_standard():
    """Test standard normal density at x=0."""
    result = dnorm(0, mean=0, sd=1)
    expected = stats.norm.pdf(0, 0, 1)
    assert np.isclose(result, expected, rtol=1e-10)


def test_dnorm_custom_params():
    """Test normal density with custom parameters."""
    result = dnorm(5, mean=3, sd=2)
    expected = stats.norm.pdf(5, 3, 2)
    assert np.isclose(result, expected, rtol=1e-10)


def test_dnorm_array():
    """Test normal density with array input."""
    x = np.array([0, 1, 2])
    result = dnorm(x, mean=1, sd=1)
    expected = stats.norm.pdf(x, 1, 1)
    assert np.allclose(result, expected, rtol=1e-10)


def test_pnorm_standard():
    """Test standard normal CDF at x=0."""
    result = pnorm(0, mean=0, sd=1)
    assert np.isclose(result, 0.5, rtol=1e-10)


def test_pnorm_custom_params():
    """Test normal CDF with custom parameters."""
    result = pnorm(5, mean=3, sd=2)
    expected = stats.norm.cdf(5, 3, 2)
    assert np.isclose(result, expected, rtol=1e-10)


def test_pnorm_lower_tail_false():
    """Test normal CDF with lower.tail=False."""
    result = pnorm(1.96, mean=0, sd=1, lower_tail=False)
    expected = 1 - stats.norm.cdf(1.96, 0, 1)
    assert np.isclose(result, expected, rtol=1e-10)


def test_qnorm_median():
    """Test normal quantile function at p=0.5."""
    result = qnorm(0.5, mean=10, sd=2)
    assert np.isclose(result, 10, rtol=1e-10)


def test_qnorm_quartiles():
    """Test normal quantiles at 25% and 75%."""
    q1 = qnorm(0.25, mean=0, sd=1)
    q3 = qnorm(0.75, mean=0, sd=1)
    expected_q1 = stats.norm.ppf(0.25, 0, 1)
    expected_q3 = stats.norm.ppf(0.75, 0, 1)
    assert np.isclose(q1, expected_q1, rtol=1e-10)
    assert np.isclose(q3, expected_q3, rtol=1e-10)


def test_rnorm_shape():
    """Test random normal generation returns correct shape."""
    result = rnorm(100, mean=5, sd=2)
    assert len(result) == 100
    assert isinstance(result, np.ndarray)


def test_rnorm_mean_sd():
    """Test random normal has approximately correct mean and sd."""
    np.random.seed(42)
    result = rnorm(10000, mean=10, sd=3)
    assert np.isclose(result.mean(), 10, atol=0.1)
    assert np.isclose(result.std(), 3, atol=0.1)


# ============================================================================
# T-Distribution Tests
# ============================================================================

def test_qt_median():
    """Test t-distribution quantile at p=0.5 should be 0."""
    result = qt(0.5, df=10)
    assert np.isclose(result, 0, atol=1e-10)


def test_qt_975_df10():
    """Test t-distribution 97.5% quantile with df=10."""
    result = qt(0.975, df=10)
    expected = stats.t.ppf(0.975, 10)
    assert np.isclose(result, expected, rtol=1e-10)


def test_qt_array():
    """Test t-distribution quantiles with array input."""
    p = np.array([0.025, 0.5, 0.975])
    result = qt(p, df=20)
    expected = stats.t.ppf(p, 20)
    assert np.allclose(result, expected, rtol=1e-10)


def test_qt_lower_tail_false():
    """Test t-distribution quantile with lower_tail=False."""
    result = qt(0.05, df=15, lower_tail=False)
    expected = stats.t.isf(0.05, 15)
    assert np.isclose(result, expected, rtol=1e-10)


# ============================================================================
# Uniform Distribution Tests
# ============================================================================

def test_dunif_inside():
    """Test uniform density inside range."""
    result = dunif(0.5, min=0, max=1)
    assert np.isclose(result, 1.0, rtol=1e-10)


def test_dunif_outside():
    """Test uniform density outside range."""
    result = dunif(1.5, min=0, max=1)
    assert np.isclose(result, 0.0, rtol=1e-10)


def test_punif_middle():
    """Test uniform CDF at middle."""
    result = punif(0.5, min=0, max=1)
    assert np.isclose(result, 0.5, rtol=1e-10)


def test_punif_custom_range():
    """Test uniform CDF with custom range."""
    result = punif(5, min=0, max=10)
    assert np.isclose(result, 0.5, rtol=1e-10)


def test_runif_range():
    """Test random uniform values are in range."""
    np.random.seed(42)
    result = runif(100, min=5, max=10)
    assert np.all(result >= 5)
    assert np.all(result <= 10)


# ============================================================================
# Binomial Distribution Tests
# ============================================================================

def test_dbinom_basic():
    """Test binomial PMF."""
    result = dbinom(3, size=10, prob=0.5)
    expected = stats.binom.pmf(3, 10, 0.5)
    assert np.isclose(result, expected, rtol=1e-10)


def test_dbinom_array():
    """Test binomial PMF with array input."""
    x = np.array([0, 1, 2, 3])
    result = dbinom(x, size=10, prob=0.3)
    expected = stats.binom.pmf(x, 10, 0.3)
    assert np.allclose(result, expected, rtol=1e-10)


def test_pbinom_basic():
    """Test binomial CDF."""
    result = pbinom(5, size=10, prob=0.5)
    expected = stats.binom.cdf(5, 10, 0.5)
    assert np.isclose(result, expected, rtol=1e-10)


def test_qbinom_median():
    """Test binomial quantile function."""
    result = qbinom(0.5, size=10, prob=0.5)
    expected = stats.binom.ppf(0.5, 10, 0.5)
    assert result == expected


def test_rbinom_shape():
    """Test random binomial generation."""
    np.random.seed(42)
    result = rbinom(100, size=10, prob=0.5)
    assert len(result) == 100
    assert np.all(result >= 0)
    assert np.all(result <= 10)


# ============================================================================
# Poisson Distribution Tests
# ============================================================================

def test_dpois_basic():
    """Test Poisson PMF."""
    result = dpois(3, lambda_=2.5)
    expected = stats.poisson.pmf(3, 2.5)
    assert np.isclose(result, expected, rtol=1e-10)


def test_dpois_zero():
    """Test Poisson PMF at x=0."""
    result = dpois(0, lambda_=1)
    expected = np.exp(-1)
    assert np.isclose(result, expected, rtol=1e-10)


def test_ppois_basic():
    """Test Poisson CDF."""
    result = ppois(5, lambda_=3)
    expected = stats.poisson.cdf(5, 3)
    assert np.isclose(result, expected, rtol=1e-10)


def test_qpois_basic():
    """Test Poisson quantile function."""
    result = qpois(0.5, lambda_=5)
    expected = stats.poisson.ppf(0.5, 5)
    assert result == expected


def test_rpois_shape():
    """Test random Poisson generation."""
    np.random.seed(42)
    result = rpois(100, lambda_=3)
    assert len(result) == 100
    assert np.all(result >= 0)


# ============================================================================
# Geometric Distribution Tests
# ============================================================================

def test_dgeom_basic():
    """Test geometric PMF."""
    result = dgeom(3, prob=0.25)
    # R uses failures, scipy uses trials (x+1)
    expected = stats.geom.pmf(4, 0.25)  # 3 failures = 4 trials
    assert np.isclose(result, expected, rtol=1e-10)


def test_dgeom_first_success():
    """Test geometric PMF for first success."""
    result = dgeom(0, prob=0.5)
    expected = 0.5
    assert np.isclose(result, expected, rtol=1e-10)


def test_pgeom_basic():
    """Test geometric CDF."""
    result = pgeom(5, prob=0.3)
    # R uses failures, scipy uses trials (x+1)
    expected = stats.geom.cdf(6, 0.3)  # 5 failures = 6 trials
    assert np.isclose(result, expected, rtol=1e-10)


def test_qgeom_basic():
    """Test geometric quantile function."""
    result = qgeom(0.5, prob=0.5)
    # Should return number of failures
    # For p=0.5, prob=0.5, we expect median around 0-1 failures
    expected = stats.geom.ppf(0.5, 0.5) - 1  # Convert trials to failures
    assert result == expected


def test_rgeom_shape():
    """Test random geometric generation."""
    np.random.seed(42)
    result = rgeom(100, prob=0.3)
    assert len(result) == 100
    assert np.all(result >= 0)


# ============================================================================
# Hypergeometric Distribution Tests
# ============================================================================

def test_dhyper_basic():
    """Test hypergeometric PMF."""
    result = dhyper(6, m=10, n=7, k=8)
    expected = stats.hypergeom.pmf(6, 17, 10, 8)
    assert np.isclose(result, expected, rtol=1e-10)


def test_dhyper_edge_case():
    """Test hypergeometric PMF edge case."""
    result = dhyper(0, m=5, n=5, k=3)
    expected = stats.hypergeom.pmf(0, 10, 5, 3)
    assert np.isclose(result, expected, rtol=1e-10)


def test_phyper_basic():
    """Test hypergeometric CDF."""
    result = phyper(4, m=10, n=7, k=8)
    expected = stats.hypergeom.cdf(4, 17, 10, 8)
    assert np.isclose(result, expected, rtol=1e-10)


def test_qhyper_basic():
    """Test hypergeometric quantile function."""
    result = qhyper(0.5, m=10, n=10, k=10)
    expected = stats.hypergeom.ppf(0.5, 20, 10, 10)
    assert result == expected


def test_rhyper_shape():
    """Test random hypergeometric generation."""
    np.random.seed(42)
    result = rhyper(100, m=50, n=50, k=20)
    assert len(result) == 100
    assert np.all(result >= 0)
    assert np.all(result <= 20)


# ============================================================================
# Lognormal Distribution Tests
# ============================================================================

def test_dlnorm_basic():
    """Test lognormal density."""
    result = dlnorm(1, meanlog=0, sdlog=1)
    expected = stats.lognorm.pdf(1, s=1, scale=np.exp(0))
    assert np.isclose(result, expected, rtol=1e-10)


def test_dlnorm_custom_params():
    """Test lognormal density with custom parameters."""
    result = dlnorm(2, meanlog=1, sdlog=0.5)
    expected = stats.lognorm.pdf(2, s=0.5, scale=np.exp(1))
    assert np.isclose(result, expected, rtol=1e-10)


def test_plnorm_basic():
    """Test lognormal CDF."""
    result = plnorm(1, meanlog=0, sdlog=1)
    expected = stats.lognorm.cdf(1, s=1, scale=np.exp(0))
    assert np.isclose(result, expected, rtol=1e-10)


def test_plnorm_median():
    """Test lognormal CDF at median."""
    # Median of lognormal is exp(meanlog)
    result = plnorm(np.exp(2), meanlog=2, sdlog=1)
    assert np.isclose(result, 0.5, rtol=1e-10)


def test_qlnorm_median():
    """Test lognormal quantile at 50%."""
    result = qlnorm(0.5, meanlog=2, sdlog=1)
    expected = np.exp(2)
    assert np.isclose(result, expected, rtol=1e-10)


def test_qlnorm_quartiles():
    """Test lognormal quartiles."""
    q1 = qlnorm(0.25, meanlog=0, sdlog=1)
    q3 = qlnorm(0.75, meanlog=0, sdlog=1)
    assert q1 < q3
    assert q1 > 0


# ============================================================================
# Exponential Distribution Tests
# ============================================================================

def test_dexp_basic():
    """Test exponential density."""
    result = dexp(1, rate=1)
    expected = stats.expon.pdf(1, scale=1/1)
    assert np.isclose(result, expected, rtol=1e-10)


def test_dexp_custom_rate():
    """Test exponential density with custom rate."""
    result = dexp(2, rate=0.5)
    expected = stats.expon.pdf(2, scale=1/0.5)
    assert np.isclose(result, expected, rtol=1e-10)


def test_dexp_zero():
    """Test exponential density at x=0."""
    result = dexp(0, rate=2)
    assert np.isclose(result, 2, rtol=1e-10)


def test_pexp_basic():
    """Test exponential CDF."""
    result = pexp(1, rate=1)
    expected = stats.expon.cdf(1, scale=1)
    assert np.isclose(result, expected, rtol=1e-10)


def test_pexp_formula():
    """Test exponential CDF formula: 1 - exp(-rate*x)."""
    x, rate = 2, 0.5
    result = pexp(x, rate=rate)
    expected = 1 - np.exp(-rate * x)
    assert np.isclose(result, expected, rtol=1e-10)


def test_qexp_median():
    """Test exponential quantile at 50%."""
    result = qexp(0.5, rate=1)
    expected = np.log(2)  # median of exp(1) is ln(2)
    assert np.isclose(result, expected, rtol=1e-10)


def test_qexp_basic():
    """Test exponential quantile function."""
    result = qexp(0.9, rate=0.5)
    expected = stats.expon.ppf(0.9, scale=1/0.5)
    assert np.isclose(result, expected, rtol=1e-10)


# ============================================================================
# Logistic Distribution Tests
# ============================================================================

def test_dlogis_basic():
    """Test logistic density at x=0."""
    result = dlogis(0, location=0, scale=1)
    expected = stats.logistic.pdf(0, loc=0, scale=1)
    assert np.isclose(result, expected, rtol=1e-10)


def test_dlogis_custom_params():
    """Test logistic density with custom parameters."""
    result = dlogis(2, location=1, scale=2)
    expected = stats.logistic.pdf(2, loc=1, scale=2)
    assert np.isclose(result, expected, rtol=1e-10)


def test_dlogis_array():
    """Test logistic density with array input."""
    x = np.array([-2, 0, 2])
    result = dlogis(x, location=0, scale=1)
    expected = stats.logistic.pdf(x, loc=0, scale=1)
    assert np.allclose(result, expected, rtol=1e-10)


def test_plogis_median():
    """Test logistic CDF at median (x=location)."""
    result = plogis(0, location=0, scale=1)
    assert np.isclose(result, 0.5, rtol=1e-10)


def test_plogis_custom_params():
    """Test logistic CDF with custom parameters."""
    result = plogis(3, location=1, scale=2)
    expected = stats.logistic.cdf(3, loc=1, scale=2)
    assert np.isclose(result, expected, rtol=1e-10)


def test_plogis_lower_tail_false():
    """Test logistic CDF with lower_tail=False."""
    result = plogis(2, location=0, scale=1, lower_tail=False)
    expected = 1 - stats.logistic.cdf(2, loc=0, scale=1)
    assert np.isclose(result, expected, rtol=1e-10)


def test_qlogis_median():
    """Test logistic quantile at 50%."""
    result = qlogis(0.5, location=5, scale=2)
    assert np.isclose(result, 5, rtol=1e-10)


def test_qlogis_quartiles():
    """Test logistic quantiles at 25% and 75%."""
    q1 = qlogis(0.25, location=0, scale=1)
    q3 = qlogis(0.75, location=0, scale=1)
    expected_q1 = stats.logistic.ppf(0.25, loc=0, scale=1)
    expected_q3 = stats.logistic.ppf(0.75, loc=0, scale=1)
    assert np.isclose(q1, expected_q1, rtol=1e-10)
    assert np.isclose(q3, expected_q3, rtol=1e-10)


# ============================================================================
# Beta Distribution Tests
# ============================================================================

def test_dbeta_basic():
    """Test beta density."""
    result = dbeta(0.5, shape1=2, shape2=5)
    expected = stats.beta.pdf(0.5, a=2, b=5)
    assert np.isclose(result, expected, rtol=1e-10)


def test_dbeta_symmetric():
    """Test beta density for symmetric case."""
    result = dbeta(0.5, shape1=2, shape2=2)
    expected = stats.beta.pdf(0.5, a=2, b=2)
    assert np.isclose(result, expected, rtol=1e-10)


def test_dbeta_array():
    """Test beta density with array input."""
    x = np.array([0.2, 0.5, 0.8])
    result = dbeta(x, shape1=2, shape2=3)
    expected = stats.beta.pdf(x, a=2, b=3)
    assert np.allclose(result, expected, rtol=1e-10)


def test_dbeta_edges():
    """Test beta density at edges (0 and 1)."""
    # For shape1=2, shape2=5, density at 0 should be 0
    result = dbeta(0, shape1=2, shape2=5)
    assert np.isclose(result, 0, rtol=1e-10)


def test_pbeta_basic():
    """Test beta CDF."""
    result = pbeta(0.5, shape1=2, shape2=5)
    expected = stats.beta.cdf(0.5, a=2, b=5)
    assert np.isclose(result, expected, rtol=1e-10)


def test_pbeta_lower_tail_false():
    """Test beta CDF with lower_tail=False."""
    result = pbeta(0.3, shape1=2, shape2=3, lower_tail=False)
    expected = 1 - stats.beta.cdf(0.3, a=2, b=3)
    assert np.isclose(result, expected, rtol=1e-10)


def test_qbeta_median():
    """Test beta quantile at 50%."""
    result = qbeta(0.5, shape1=2, shape2=2)
    # For symmetric beta(2,2), median = 0.5
    assert np.isclose(result, 0.5, rtol=1e-10)


def test_qbeta_quartiles():
    """Test beta quantiles."""
    q1 = qbeta(0.25, shape1=2, shape2=5)
    q3 = qbeta(0.75, shape1=2, shape2=5)
    expected_q1 = stats.beta.ppf(0.25, a=2, b=5)
    expected_q3 = stats.beta.ppf(0.75, a=2, b=5)
    assert np.isclose(q1, expected_q1, rtol=1e-10)
    assert np.isclose(q3, expected_q3, rtol=1e-10)


# ============================================================================
# Gamma Distribution Tests
# ============================================================================

def test_dgamma_basic():
    """Test gamma density with rate parameter."""
    result = dgamma(2, shape=3, rate=1.5)
    expected = stats.gamma.pdf(2, a=3, scale=1/1.5)
    assert np.isclose(result, expected, rtol=1e-10)


def test_dgamma_with_scale():
    """Test gamma density with scale parameter."""
    result = dgamma(2, shape=3, scale=2)
    expected = stats.gamma.pdf(2, a=3, scale=2)
    assert np.isclose(result, expected, rtol=1e-10)


def test_dgamma_array():
    """Test gamma density with array input."""
    x = np.array([1, 2, 3])
    result = dgamma(x, shape=2, rate=1)
    expected = stats.gamma.pdf(x, a=2, scale=1)
    assert np.allclose(result, expected, rtol=1e-10)


def test_dgamma_zero():
    """Test gamma density at x=0."""
    # For shape > 1, density at 0 is 0
    result = dgamma(0, shape=2, rate=1)
    assert np.isclose(result, 0, rtol=1e-10)


def test_pgamma_basic():
    """Test gamma CDF."""
    result = pgamma(2, shape=3, rate=1.5)
    expected = stats.gamma.cdf(2, a=3, scale=1/1.5)
    assert np.isclose(result, expected, rtol=1e-10)


def test_pgamma_lower_tail_false():
    """Test gamma CDF with lower_tail=False."""
    result = pgamma(2, shape=3, rate=1, lower_tail=False)
    expected = 1 - stats.gamma.cdf(2, a=3, scale=1)
    assert np.isclose(result, expected, rtol=1e-10)


def test_qgamma_median():
    """Test gamma quantile at 50%."""
    result = qgamma(0.5, shape=3, rate=1)
    expected = stats.gamma.ppf(0.5, a=3, scale=1)
    assert np.isclose(result, expected, rtol=1e-10)


def test_qgamma_with_scale():
    """Test gamma quantile with scale parameter."""
    result = qgamma(0.9, shape=2, scale=0.5)
    expected = stats.gamma.ppf(0.9, a=2, scale=0.5)
    assert np.isclose(result, expected, rtol=1e-10)


def test_dgamma_rate_scale_error():
    """Test that specifying both rate and scale raises error."""
    with pytest.raises(ValueError):
        dgamma(1, shape=2, rate=1, scale=1)


def test_pgamma_rate_scale_error():
    """Test that specifying both rate and scale raises error."""
    with pytest.raises(ValueError):
        pgamma(1, shape=2, rate=1, scale=1)


def test_qgamma_rate_scale_error():
    """Test that specifying both rate and scale raises error."""
    with pytest.raises(ValueError):
        qgamma(0.5, shape=2, rate=1, scale=1)


# ============================================================================
# Edge Cases and Error Handling
# ============================================================================

def test_pnorm_series_input():
    """Test that Series input works."""
    x = pd.Series([0, 1, 2])
    result = pnorm(x, mean=1, sd=1)
    assert isinstance(result, (np.ndarray, pd.Series))
    assert len(result) == 3


def test_dbinom_zero_prob():
    """Test binomial with prob=0."""
    result = dbinom(0, size=10, prob=0)
    assert np.isclose(result, 1.0, rtol=1e-10)


def test_dbinom_one_prob():
    """Test binomial with prob=1."""
    result = dbinom(10, size=10, prob=1)
    assert np.isclose(result, 1.0, rtol=1e-10)


def test_dpois_large_lambda():
    """Test Poisson with large lambda."""
    result = dpois(100, lambda_=100)
    expected = stats.poisson.pmf(100, 100)
    assert np.isclose(result, expected, rtol=1e-5)


def test_distribution_negative_values():
    """Test that density functions handle negative x values."""
    # Normal allows negative x
    assert dnorm(-1, mean=0, sd=1) > 0
    
    # Lognormal returns 0 for negative x
    assert dlnorm(-1, meanlog=0, sdlog=1) == 0
    
    # Exponential returns 0 for negative x
    assert dexp(-1, rate=1) == 0
