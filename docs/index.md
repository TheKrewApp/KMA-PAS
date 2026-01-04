# 📚 KMA-PAS Documentation

> Python statistical library for UJEP KMA PAS course - R-compatible functions

## Quick Links

- [📖 API Reference](#api-reference)
- [⚙️ Test interpretations](testing_docs.md)

## API Reference

### 📥 [I/O Functions](kma_pas.io.md) `STABLE`

| Function                                 | Description                             |
| ---------------------------------------- | --------------------------------------- |
| [`load_rdata`](kma_pas.io.md#load_rdata) | Load RData file into dict of DataFrames |
| [`load_json`](kma_pas.io.md#load_json)   | Load JSON file into DataFrame           |
| [`load_csv`](kma_pas.io.md#load_csv)     | Load CSV file into DataFrame            |
| [`save_rdata`](kma_pas.io.md#save_rdata) | Save dict of DataFrames to RData file   |
| [`save_json`](kma_pas.io.md#save_json)   | Save data to JSON file                  |
| [`save_csv`](kma_pas.io.md#save_csv)     | Save DataFrame to CSV file              |

### 📊 [Frequency Analysis](kma_pas.frequency.md) `STABLE`

| Function                                                      | Description                                                |
| ------------------------------------------------------------- | ---------------------------------------------------------- |
| [`freq_abs`](kma_pas.frequency.md#freq_abs)                   | Calculate absolute frequency                               |
| [`freq_rel`](kma_pas.frequency.md#freq_rel)                   | Calculate relative frequency                               |
| [`freq_cum_abs`](kma_pas.frequency.md#freq_cum_abs)           | Calculate cumulative absolute frequency                    |
| [`freq_cum_rel`](kma_pas.frequency.md#freq_cum_rel)           | Calculate cumulative relative frequency                    |
| [`freq_dist`](kma_pas.frequency.md#freq_dist)                 | Create frequency distribution table                        |
| [`freq_dist_grouped`](kma_pas.frequency.md#freq_dist_grouped) | Create frequency distribution table with interval grouping |

### 🔢 [Utilities](kma_pas.utilities.md) `STABLE`

| Function                                      | Description                                              |
| --------------------------------------------- | -------------------------------------------------------- |
| [`hist`](kma_pas.utilities.md#hist)           | Create histogram data from a Series or list              |
| [`factor`](kma_pas.utilities.md#factor)       | Mimic R's factor() function                              |
| [`sort`](kma_pas.utilities.md#sort)           | Sort a Series                                            |
| [`poly_data`](kma_pas.utilities.md#poly_data) | Generate frequency polygon data from labels and values   |
| [`density`](kma_pas.utilities.md#density)     | Estimate density using Gaussian kernel density           |
| [`nrow`](kma_pas.utilities.md#nrow)           | Get number of rows in a DataFrame                        |
| [`sample`](kma_pas.utilities.md#sample)       | Draw a random sample from a Series or DataFrame          |
| [`ifelse`](kma_pas.utilities.md#ifelse)       | Vectorized conditional selection from two Series         |
| [`seq`](kma_pas.utilities.md#seq)             | Generate a sequence of numbers                           |
| [`clt_examp`](kma_pas.utilities.md#clt_examp) | Central Limit Theorem demonstration with 4 distributions |

### ⚙️ [Descriptive Statistics](kma_pas.descriptive.md) `STABLE`

| Function                                                    | Description                                                             |
| ----------------------------------------------------------- | ----------------------------------------------------------------------- |
| [`min`](kma_pas.descriptive.md#min)                         | Get minimum value from a Series or DataFrame column                     |
| [`max`](kma_pas.descriptive.md#max)                         | Get maximum value from a Series or DataFrame column                     |
| [`quantile`](kma_pas.descriptive.md#quantile)               | Get quantile value from a Series or DataFrame column                    |
| [`median`](kma_pas.descriptive.md#median)                   | Get median value from a Series or DataFrame column                      |
| [`mean`](kma_pas.descriptive.md#mean)                       | Get mean value from a Series or DataFrame column                        |
| [`var`](kma_pas.descriptive.md#var)                         | Get variance from a Series or DataFrame column                          |
| [`sd`](kma_pas.descriptive.md#sd)                           | Get standard deviation from a Series or DataFrame column                |
| [`fivenum`](kma_pas.descriptive.md#fivenum)                 | Get five-number summary (MIN, Q1, MEDIAN, Q3, MAX)                      |
| [`IQR`](kma_pas.descriptive.md#IQR)                         | Get interquartile range from a Series or DataFrame column               |
| [`MAD`](kma_pas.descriptive.md#MAD)                         | Get median absolute deviation from a Series or DataFrame column         |
| [`coef_var`](kma_pas.descriptive.md#coef_var)               | Get coefficient of variation from a Series or DataFrame column          |
| [`scale`](kma_pas.descriptive.md#scale)                     | Scale values to have mean 0 and standard deviation 1                    |
| [`skew`](kma_pas.descriptive.md#skew)                       | Get skewness from a Series or DataFrame column                          |
| [`kurt`](kma_pas.descriptive.md#kurt)                       | Get kurtosis from a Series or DataFrame column                          |
| [`modus`](kma_pas.descriptive.md#modus)                     | Get modus (most frequent value) from a Series or DataFrame column       |
| [`summary`](kma_pas.descriptive.md#summary)                 | Get summary of all descriptive methods for a Series or DataFrame column |
| [`HuberM`](kma_pas.descriptive.md#HuberM)                   | Get Huber's M-estimator from a Series or DataFrame column               |
| [`sum_location`](kma_pas.descriptive.md#sum_location)       | Get summary of location statistics                                      |
| [`sum_variability`](kma_pas.descriptive.md#sum_variability) | Get summary of variability statistics                                   |
| [`sum_shape`](kma_pas.descriptive.md#sum_shape)             | Get summary of shape statistics                                         |
| [`cov`](kma_pas.descriptive.md#cov)                         | Get covariance between two Series                                       |
| [`cor`](kma_pas.descriptive.md#cor)                         | Get correlation between two Series                                      |
| [`trimmed_mean`](kma_pas.descriptive.md#trimmed_mean)       | Get trimmed mean from a Series                                          |
| [`bowley`](kma_pas.descriptive.md#bowley)                   | Get Bowley's skewness coefficient (quartile-based)                      |
| [`moors`](kma_pas.descriptive.md#moors)                     | Get Moors' kurtosis coefficient (octile-based)                          |
| [`outliers`](kma_pas.descriptive.md#outliers)               | Detect outliers using IQR, STD, or threshold method                     |
| [`descdist`](kma_pas.descriptive.md#descdist)               | Describe distribution characteristics                                   |
| [`fit_dist`](kma_pas.descriptive.md#fit_dist)               | Fit data to specified distribution and estimate parameters              |

### 📋 [Table Functions](kma_pas.table.md) `STABLE`

| Function                                    | Description                                       |
| ------------------------------------------- | ------------------------------------------------- |
| [`unique`](kma_pas.table.md#unique)         | Get unique values from a list or Series           |
| [`table`](kma_pas.table.md#table)           | Create a frequency table from a list or Series    |
| [`prop_table`](kma_pas.table.md#prop_table) | Create a proportional table from a list or Series |
| [`addmargins`](kma_pas.table.md#addmargins) | Add row/column margins (totals) to a table        |
| [`cbind`](kma_pas.table.md#cbind)           | Column bind two or more DataFrames                |
| [`droplevels`](kma_pas.table.md#droplevels) | Drop unused levels from a categorical Series      |
| [`crosstab`](kma_pas.table.md#crosstab)     | Create a cross-tabulation table from two Series   |
| [`pivot`](kma_pas.table.md#pivot)           | Create a pivot table from a DataFrame             |
| [`tapply`](kma_pas.table.md#tapply)         | Apply a function over subsets of a DataFrame      |

### 📈 [Graphs](kma_pas.graphs.md) `STABLE`

| Function                                                 | Description                                                |
| -------------------------------------------------------- | ---------------------------------------------------------- |
| [`setup_plots`](kma_pas.graphs.md#setup_plots)           | Setup plotting environment with subplots                   |
| [`show_plots`](kma_pas.graphs.md#show_plots)             | Display all created plots                                  |
| [`plot_bar`](kma_pas.graphs.md#plot_bar)                 | Create a bar plot from a Series or DataFrame               |
| [`plot_pie`](kma_pas.graphs.md#plot_pie)                 | Create a pie chart from a Series or DataFrame              |
| [`plot_hist`](kma_pas.graphs.md#plot_hist)               | Create a histogram from a Series or DataFrame              |
| [`plot_line`](kma_pas.graphs.md#plot_line)               | Create a line plot with optional fill                      |
| [`plot_scatter`](kma_pas.graphs.md#plot_scatter)         | Create a scatter plot from two Series                      |
| [`plot_box`](kma_pas.graphs.md#plot_box)                 | Create a box plot from a Series or DataFrame               |
| [`plot_dist`](kma_pas.graphs.md#plot_dist)               | Create a Q-Q plot for distribution comparison              |
| [`plot_poly`](kma_pas.graphs.md#plot_poly)               | Create a frequency polygon from a Series                   |
| [`plot_qq`](kma_pas.graphs.md#plot_qq)                   | Create a Q-Q plot for normality assessment                 |
| [`plot_pmf`](kma_pas.graphs.md#plot_pmf)                 | Create a probability mass function plot (discrete)         |
| [`plot_cdf`](kma_pas.graphs.md#plot_cdf)                 | Create a cumulative distribution function plot             |
| [`plot_heatmap`](kma_pas.graphs.md#plot_heatmap)         | Create a heatmap from a DataFrame                          |
| [`plot_cullen_frey`](kma_pas.graphs.md#plot_cullen_frey) | Create a Cullen-Frey graph for distribution identification |

### ➗ [Mathematical Functions](kma_pas.math.md) `STABLE`

| Function                                   | Description                                  |
| ------------------------------------------ | -------------------------------------------- |
| [`log`](kma_pas.math.md#log)               | Calculate natural logarithm of a Series      |
| [`log2`](kma_pas.math.md#log2)             | Calculate base-2 logarithm of a Series       |
| [`log10`](kma_pas.math.md#log10)           | Calculate base-10 logarithm of a Series      |
| [`sqrt`](kma_pas.math.md#sqrt)             | Calculate square root of a Series            |
| [`pow`](kma_pas.math.md#pow)               | Calculate power of a Series                  |
| [`exp`](kma_pas.math.md#exp)               | Calculate exponential of a Series            |
| [`abs`](kma_pas.math.md#abs)               | Calculate absolute values of a Series        |
| [`round`](kma_pas.math.md#round)           | Round values of a Series to specified digits |
| [`floor`](kma_pas.math.md#floor)           | Calculate floor of values in a Series        |
| [`ceil`](kma_pas.math.md#ceil)             | Calculate ceiling of values in a Series      |
| [`reciprocal`](kma_pas.math.md#reciprocal) | Calculate reciprocal of a Series             |

### 🔗 [Distributions](kma_pas.distributions.md) `STABLE`

#### Normal Distribution

| Function                                  | Description                                      |
| ----------------------------------------- | ------------------------------------------------ |
| [`dnorm`](kma_pas.distributions.md#dnorm) | Normal distribution density (PDF)                |
| [`pnorm`](kma_pas.distributions.md#pnorm) | Normal distribution CDF P(X ≤ q)                 |
| [`qnorm`](kma_pas.distributions.md#qnorm) | Normal distribution quantile function            |
| [`rnorm`](kma_pas.distributions.md#rnorm) | Generate random samples from normal distribution |

#### Uniform Distribution

| Function                                  | Description                                       |
| ----------------------------------------- | ------------------------------------------------- |
| [`dunif`](kma_pas.distributions.md#dunif) | Uniform distribution density (PDF)                |
| [`punif`](kma_pas.distributions.md#punif) | Uniform distribution CDF P(X ≤ q)                 |
| [`runif`](kma_pas.distributions.md#runif) | Generate random samples from uniform distribution |

#### Binomial Distribution

| Function                                    | Description                                        |
| ------------------------------------------- | -------------------------------------------------- |
| [`dbinom`](kma_pas.distributions.md#dbinom) | Binomial distribution PMF                          |
| [`pbinom`](kma_pas.distributions.md#pbinom) | Binomial distribution CDF P(X ≤ q)                 |
| [`qbinom`](kma_pas.distributions.md#qbinom) | Binomial distribution quantile function            |
| [`rbinom`](kma_pas.distributions.md#rbinom) | Generate random samples from binomial distribution |

#### Poisson Distribution

| Function                                  | Description                                       |
| ----------------------------------------- | ------------------------------------------------- |
| [`dpois`](kma_pas.distributions.md#dpois) | Poisson distribution PMF                          |
| [`ppois`](kma_pas.distributions.md#ppois) | Poisson distribution CDF P(X ≤ q)                 |
| [`qpois`](kma_pas.distributions.md#qpois) | Poisson distribution quantile function            |
| [`rpois`](kma_pas.distributions.md#rpois) | Generate random samples from Poisson distribution |

#### Geometric Distribution

| Function                                  | Description                                         |
| ----------------------------------------- | --------------------------------------------------- |
| [`dgeom`](kma_pas.distributions.md#dgeom) | Geometric distribution PMF                          |
| [`pgeom`](kma_pas.distributions.md#pgeom) | Geometric distribution CDF P(X ≤ q)                 |
| [`qgeom`](kma_pas.distributions.md#qgeom) | Geometric distribution quantile function            |
| [`rgeom`](kma_pas.distributions.md#rgeom) | Generate random samples from geometric distribution |

#### Hypergeometric Distribution

| Function                                    | Description                                              |
| ------------------------------------------- | -------------------------------------------------------- |
| [`dhyper`](kma_pas.distributions.md#dhyper) | Hypergeometric distribution PMF                          |
| [`phyper`](kma_pas.distributions.md#phyper) | Hypergeometric distribution CDF P(X ≤ q)                 |
| [`qhyper`](kma_pas.distributions.md#qhyper) | Hypergeometric distribution quantile function            |
| [`rhyper`](kma_pas.distributions.md#rhyper) | Generate random samples from hypergeometric distribution |

#### Lognormal Distribution

| Function                                    | Description                              |
| ------------------------------------------- | ---------------------------------------- |
| [`dlnorm`](kma_pas.distributions.md#dlnorm) | Lognormal distribution density (PDF)     |
| [`plnorm`](kma_pas.distributions.md#plnorm) | Lognormal distribution CDF P(X ≤ q)      |
| [`qlnorm`](kma_pas.distributions.md#qlnorm) | Lognormal distribution quantile function |

#### Exponential Distribution

| Function                                | Description                                           |
| --------------------------------------- | ----------------------------------------------------- |
| [`dexp`](kma_pas.distributions.md#dexp) | Exponential distribution density (PDF)                |
| [`pexp`](kma_pas.distributions.md#pexp) | Exponential distribution CDF P(X ≤ q)                 |
| [`qexp`](kma_pas.distributions.md#qexp) | Exponential distribution quantile function            |
| [`rexp`](kma_pas.distributions.md#rexp) | Generate random samples from exponential distribution |

#### Logistic Distribution

| Function                                    | Description                             |
| ------------------------------------------- | --------------------------------------- |
| [`dlogis`](kma_pas.distributions.md#dlogis) | Logistic distribution density (PDF)     |
| [`plogis`](kma_pas.distributions.md#plogis) | Logistic distribution CDF P(X ≤ q)      |
| [`qlogis`](kma_pas.distributions.md#qlogis) | Logistic distribution quantile function |

#### Beta Distribution

| Function                                  | Description                                    |
| ----------------------------------------- | ---------------------------------------------- |
| [`dbeta`](kma_pas.distributions.md#dbeta) | Beta distribution density (PDF)                |
| [`pbeta`](kma_pas.distributions.md#pbeta) | Beta distribution CDF P(X ≤ q)                 |
| [`qbeta`](kma_pas.distributions.md#qbeta) | Beta distribution quantile function            |
| [`rbeta`](kma_pas.distributions.md#rbeta) | Generate random samples from beta distribution |

#### Gamma Distribution

| Function                                    | Description                                     |
| ------------------------------------------- | ----------------------------------------------- |
| [`dgamma`](kma_pas.distributions.md#dgamma) | Gamma distribution density (PDF)                |
| [`pgamma`](kma_pas.distributions.md#pgamma) | Gamma distribution CDF P(X ≤ q)                 |
| [`qgamma`](kma_pas.distributions.md#qgamma) | Gamma distribution quantile function            |
| [`rgamma`](kma_pas.distributions.md#rgamma) | Generate random samples from gamma distribution |

#### Weibull Distribution

| Function                                        | Description                                       |
| ----------------------------------------------- | ------------------------------------------------- |
| [`dweibull`](kma_pas.distributions.md#dweibull) | Weibull distribution density (PDF)                |
| [`pweibull`](kma_pas.distributions.md#pweibull) | Weibull distribution CDF P(X ≤ q)                 |
| [`qweibull`](kma_pas.distributions.md#qweibull) | Weibull distribution quantile function            |
| [`rweibull`](kma_pas.distributions.md#rweibull) | Generate random samples from Weibull distribution |

### ⁉️ [Testing](kma_pas.testing.md) `STABLE`

| Function                                            | Description                                      |
| --------------------------------------------------- | ------------------------------------------------ |
| [`shapiro_test`](kma_pas.testing.md#shapiro_test)   | Perform Shapiro-Wilk normality test              |
| [`t_test`](kma_pas.testing.md#t_test)               | Perform Student's t-test                         |
| [`var_test`](kma_pas.testing.md#var_test)           | Perform F-test for equality of variances         |
| [`ks_test`](kma_pas.testing.md#ks_test)             | Perform Kolmogorov-Smirnov test                  |
| [`lillie_test`](kma_pas.testing.md#lillie_test)     | Perform Lilliefors test for normality            |
| [`anderson_test`](kma_pas.testing.md#anderson_test) | Perform Anderson-Darling test for normality      |
| [`chi2_test`](kma_pas.testing.md#chi2_test)         | Perform Chi-square test of independence          |
| [`cramers_v`](kma_pas.testing.md#cramers_v)         | Calculate Cramér's V for categorical association |
| [`wilcox_test`](kma_pas.testing.md#wilcox_test)     | Perform Wilcoxon rank-sum test                   |

---

**Generate docs:** `poetry run python pydoc-generation.py`

**Run tests:** `poetry run pytest`
