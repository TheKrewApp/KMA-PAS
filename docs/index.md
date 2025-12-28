# 📚 KMA-PAS Documentation

> Python statistical library for UJEP KMA PAS course - R-compatible functions

## Quick Links

- [📖 API Reference](#api-reference)

## API Reference

### 📥 [I/O Functions](kma_pas.io.md) `STABLE`

| Function                                            | Description                             |
| --------------------------------------------------- | --------------------------------------- |
| [`load_rdata`](kma_pas.io.md#kma_pas.io.load_rdata) | Load RData file into dict of DataFrames |
| [`load_json`](kma_pas.io.md#kma_pas.io.load_json)   | Load JSON file into DataFrame           |
| [`load_csv`](kma_pas.io.md#kma_pas.io.load_csv)     | Load CSV file into DataFrame            |
| [`save_rdata`](kma_pas.io.md#kma_pas.io.save_rdata) | Save dict of DataFrames to RData file   |
| [`save_json`](kma_pas.io.md#kma_pas.io.save_json)   | Save data to JSON file                  |
| [`save_csv`](kma_pas.io.md#kma_pas.io.csv)          | Save DataFrame to CSV file              |

### 📊 [Frequency Analysis](kma_pas.frequency.md) `STABLE`

| Function                                                                        | Description                                                |
| ------------------------------------------------------------------------------- | ---------------------------------------------------------- |
| [`freq_abs`](kma_pas.frequency.md#kma_pas.frequency.freq_abs)                   | Calculate absolute frequency                               |
| [`freq_rel`](kma_pas.frequency.md#kma_pas.frequency.freq_rel)                   | Calculate relative frequency                               |
| [`freq_cum_abs`](kma_pas.frequency.md#kma_pas.frequency.freq_cum_abs)           | Calculate cumulative absolute frequency                    |
| [`freq_cum_rel`](kma_pas.frequency.md#kma_pas.frequency.freq_cum_rel)           | Calculate cumulative relative frequency                    |
| [`freq_dist`](kma_pas.frequency.md#kma_pas.frequency.freq_dist)                 | Create frequency distribution table                        |
| [`freq_dist_grouped`](kma_pas.frequency.md#kma_pas.frequency.freq_dist_grouped) | Create frequency distribution table with interval grouping |

### 🔢 [Utilities](kma_pas.utilities.md) `STABLE`

| Function                                                        | Description                                            |
| --------------------------------------------------------------- | ------------------------------------------------------ |
| [`hist`](kma_pas.utilities.md#kma_pas.utilities.hist)           | Create histogram data from a Series or list            |
| [`factor`](kma_pas.utilities.md#kma_pas.utilities.factor)       | Mimic R's factor() function                            |
| [`sort`](kma_pas.utilities.md#kma_pas.utilities.sort)           | Sort a Series                                          |
| [`poly_data`](kma_pas.utilities.md#kma_pas.utilities.poly_data) | Generate frequency polygon data from labels and values |
| [`density`](kma_pas.utilities.md#kma_pas.utilities.density)     | Estimate density using Gaussian kernel density         |
| [`nrow`](kma_pas.utilities.md#kma_pas.utilities.nrow)           | Get number of rows in a DataFrame                      |
| [`sample`](kma_pas.utilities.md#kma_pas.utilities.sample)       | Draw a random sample from a Series or DataFrame        |
| [`ifelse`](kma_pas.utilities.md#kma_pas.utilities.ifelse)       | Vectorized conditional selection from two Series       |
| [`seq`](kma_pas.utilities.md#kma_pas.utilities.seq)             | Generate a sequence of numbers                         |

### ⚙️ [Descriptive Statistics](kma_pas.descriptive.md) `STABLE`

| Function                                                                         | Description                                                                          |
| -------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------ |
| [`min`](kma_pas.descriptive.md#kma_pas.descriptiove.min)                         | Get minimum value from a Series or DataFrame column                                  |
| [`max`](kma_pas.descriptive.md#kma_pas.descriptiove.max)                         | Get maximum value from a Series or DataFrame column                                  |
| [`quantile`](kma_pas.descriptive.md#kma_pas.descriptiove.quantile)               | Get quantile value from a Series or DataFrame column                                 |
| [`median`](kma_pas.descriptive.md#kma_pas.descriptiove.median)                   | Get median value from a Series or DataFrame column                                   |
| [`mean`](kma_pas.descriptive.md#kma_pas.descriptiove.mean)                       | Get mean value from a Series or DataFrame column                                     |
| [`var`](kma_pas.descriptive.md#kma_pas.descriptiove.var)                         | Get variance from a Series or DataFrame column                                       |
| [`sd`](kma_pas.descriptive.md#kma_pas.descriptiove.sd)                           | Get standard deviation from a Series or DataFrame column                             |
| [`fivenum`](kma_pas.descriptive.md#kma_pas.descriptiove.fivenum)                 | Get five-number summary (MIN, Q1, MEAN, Q3, MAX) from a Series or DataFrame column   |
| [`IQR`](kma_pas.descriptive.md#kma_pas.descriptiove.IQR)                         | Get interquartile range from a Series or DataFrame column                            |
| [`MAD`](kma_pas.descriptive.md#kma_pas.descriptiove.MAD)                         | Get median absolute deviation from a Series or DataFrame column                      |
| [`coef_var`](kma_pas.descriptive.md#kma_pas.descriptiove.coef_var)               | Get coefficient of variation from a Series or DataFrame column                       |
| [`scale`](kma_pas.descriptive.md#kma_pas.descriptiove.scale)                     | Scale values in a Series or DataFrame column to have mean 0 and standard deviation 1 |
| [`skew`](kma_pas.descriptive.md#kma_pas.descriptiove.skew)                       | Get skewness from a Series or DataFrame column                                       |
| [`kurt`](kma_pas.descriptive.md#kma_pas.descriptiove.kurt)                       | Get kurtosis from a Series or DataFrame column                                       |
| [`modus`](kma_pas.descriptive.md#kma_pas.descriptiove.modus)                     | Get modus (most frequent value) from a Series or DataFrame column                    |
| [`summary`](kma_pas.descriptive.md#kma_pas.descriptiove.summary)                 | Get summary of all descriptive methods for a Series or DataFrame column              |
| [`HuberM`](kma_pas.descriptive.md#kma_pas.descriptiove.HuberM)                   | Get Huber's M-estimator from a Series or DataFrame column                            |
| [`sum_location`](kma_pas.descriptive.md#kma_pas.descriptiove.sum_location)       | Get summary of location statistics from a Series or DataFrame column                 |
| [`sum_variability`](kma_pas.descriptive.md#kma_pas.descriptiove.sum_variability) | Get summary of variability statistics from a Series or DataFrame column              |
| [`sum_shape`](kma_pas.descriptive.md#kma_pas.descriptiove.sum_shape)             | Get summary of shape statistics from a Series or DataFrame column                    |
| [`cov`](kma_pas.descriptive.md#kma_pas.descriptiove.cov)                         | Get covariance between two Series or DataFrame columns                               |
| [`cor`](kma_pas.descriptive.md#kma_pas.descriptiove.cor)                         | Get correlation between two Series or DataFrame columns                              |
| [`trimmed_mean`](kma_pas.descriptive.md#kma_pas.descriptiove.trimmed_mean)       | Get trimmed mean from a Series or DataFrame column                                   |
| [`bowley`](kma_pas.descriptive.md#kma_pas.descriptiove.bowley)                   | Get Bowley's skewness from a Series or DataFrame column                              |

### 📋 [Table Functions](kma_pas.table.md) `STABLE`

| Function                                                  | Description                                       |
| --------------------------------------------------------- | ------------------------------------------------- |
| [`unique`](kma_pas.table.md#kma_pas.table.unique)         | Get unique values from a list or Series           |
| [`table`](kma_pas.table.md#kma_pas.table.table)           | Create a frequency table from a list or Series    |
| [`prop_table`](kma_pas.table.md#kma_pas.table.prop_table) | Create a proportional table from a list or Series |
| [`cbind`](kma_pas.table.md#kma_pas.table.cbind)           | Column bind two or more DataFrames                |
| [`droplevels`](kma_pas.table.md#kma_pas.table.droplevels) | Drop unused levels from a categorical Series      |
| [`crosstab`](kma_pas.table.md#kma_pas.table.crosstab)     | Create a cross-tabulation table from two Series   |
| [`pivot`](kma_pas.table.md#kma_pas.table.pivot)           | Create a pivot table from a DataFrame             |
| [`tapply`](kma_pas.table.md#kma_pas.table.tapply)         | Apply a function over subsets of a DataFrame      |

### 📈 [Graphs](kma_pas.graphs.md) `STABLE`

| Function                                                                  | Description                                                               |
| ------------------------------------------------------------------------- | ------------------------------------------------------------------------- |
| [`plot_bar`](kma_pas.graphs.md#kma_pas.graphs.plot_bar)                   | Create a bar plot from a Series or DataFrame                              |
| [`plot_pie`](kma_pas.graphs.md#kma_pas.graphs.plot_pie)                   | Create a pie chart from a Series or DataFrame                             |
| [`plot_hist`](kma_pas.graphs.md#kma_pas.graphs.plot_hist)                 | Create a histogram from a Series or DataFrame                             |
| [`plot_line`](kma_pas.graphs.md#kma_pas.graphs.plot_line)                 | Create a line plot from a Series or DataFrame                             |
| [`plot_scatter`](kma_pas.graphs.md#kma_pas.graphs.plot_scatter)           | Create a scatter plot from two Series or DataFrame                        |
| [`plot_box`](kma_pas.graphs.md#kma_pas.graphs.plot_box)                   | Create a box plot from a Series or DataFrame                              |
| [`plot_distribution`](kma_pas.graphs.md#kma_pas.graphs.plot_distribution) | Create a distribution plot from a Series or DataFrame !! MIGHT CHANGE !!  |
| [`plot_poly`](kma_pas.graphs.md#kma_pas.graphs.plot_poly)                 | Create a frequency polygon from a Series or DataFrame                     |
| [`plot_qq`](kma_pas.graphs.md#kma_pas.graphs.plot_qq)                     | Create a Q-Q plot from a Series or DataFrame                              |
| [`plot_pmf`](kma_pas.graphs.md#kma_pas.graphs.plot_pmf)                   | Create a probability mass function plot from a Series or DataFrame        |
| [`plot_cdf`](kma_pas.graphs.md#kma_pas.graphs.plot_cdf)                   | Create a cumulative distribution function plot from a Series or DataFrame |

### ➗ [Mathematical Functions](kma_pas.math.md) `STABLE`

| Function                                                | Description                                  |
| ------------------------------------------------------- | -------------------------------------------- |
| [`log`](kma_pas.math.md#kma_pas.math.log)               | Calculate natural logarithm of a Series      |
| [`log2`](kma_pas.math.md#kma_pas.math.log2)             | Calculate base-2 logarithm of a Series       |
| [`log10`](kma_pas.math.md#kma_pas.math.log10)           | Calculate base-10 logarithm of a Series      |
| [`sqrt`](kma_pas.math.md#kma_pas.math.sqrt)             | Calculate square root of a Series            |
| [`pow`](kma_pas.math.md#kma_pas.math.pow)               | Calculate power of a Series                  |
| [`exp`](kma_pas.math.md#kma_pas.math.exp)               | Calculate exponential of a Series            |
| [`abs`](kma_pas.math.md#kma_pas.math.abs)               | Calculate absolute values of a Series        |
| [`round`](kma_pas.math.md#kma_pas.math.round)           | Round values of a Series to specified digits |
| [`floor`](kma_pas.math.md#kma_pas.math.floor)           | Calculate floor of values in a Series        |
| [`ceil`](kma_pas.math.md#kma_pas.math.ceil)             | Calculate ceiling of values in a Series      |
| [`reciprocal`](kma_pas.math.md#kma_pas.math.reciprocal) | Calculate reciprocal of a Series             |

### 🔗 [Distributions](kma_pas.distributions.md) `STABLE`

| Function                                                          | Description                                                       |
| ----------------------------------------------------------------- | ----------------------------------------------------------------- |
| [`dnorm`](kma_pas.distributions.md#kma_pas.distributions.dnorm)   | Calculate normal distribution density                             |
| [`pnorm`](kma_pas.distributions.md#kma_pas.distributions.pnorm)   | Calculate normal distribution cumulative density function         |
| [`qnorm`](kma_pas.distributions.md#kma_pas.distributions.qnorm)   | Calculate normal distribution quantile function                   |
| [`rnorm`](kma_pas.distributions.md#kma_pas.distributions.rnorm)   | Generate random samples from normal distribution                  |
| [`dunif`](kma_pas.distributions.md#kma_pas.distributions.dunif)   | Calculate uniform distribution density                            |
| [`punif`](kma_pas.distributions.md#kma_pas.distributions.punif)   | Calculate uniform distribution cumulative density function        |
| [`runif`](kma_pas.distributions.md#kma_pas.distributions.runif)   | Generate random samples from uniform distribution                 |
| [`dbinom`](kma_pas.distributions.md#kma_pas.distributions.dbinom) | Calculate binomial distribution density                           |
| [`pbinom`](kma_pas.distributions.md#kma_pas.distributions.pbinom) | Calculate binomial distribution cumulative density function       |
| [`qbinom`](kma_pas.distributions.md#kma_pas.distributions.qbinom) | Calculate binomial distribution quantile function                 |
| [`rbinom`](kma_pas.distributions.md#kma_pas.distributions.rbinom) | Generate random samples from binomial distribution                |
| [`dpois`](kma_pas.distributions.md#kma_pas.distributions.dpois)   | Calculate Poisson distribution density                            |
| [`ppois`](kma_pas.distributions.md#kma_pas.distributions.ppois)   | Calculate Poisson distribution cumulative density function        |
| [`qpois`](kma_pas.distributions.md#kma_pas.distributions.qpois)   | Calculate Poisson distribution quantile function                  |
| [`rpois`](kma_pas.distributions.md#kma_pas.distributions.rpois)   | Generate random samples from Poisson distribution                 |
| [`dgeom`](kma_pas.distributions.md#kma_pas.distributions.dgeom)   | Calculate geometric distribution density                          |
| [`pgeom`](kma_pas.distributions.md#kma_pas.distributions.pgeom)   | Calculate geometric distribution cumulative density function      |
| [`qgeom`](kma_pas.distributions.md#kma_pas.distributions.qgeom)   | Calculate geometric distribution quantile function                |
| [`rgeom`](kma_pas.distributions.md#kma_pas.distributions.rgeom)   | Generate random samples from geometric distribution               |
| [`dhyper`](kma_pas.distributions.md#kma_pas.distributions.dhyper) | Calculate hypergeometric distribution density                     |
| [`phyper`](kma_pas.distributions.md#kma_pas.distributions.phyper) | Calculate hypergeometric distribution cumulative density function |
| [`qhyper`](kma_pas.distributions.md#kma_pas.distributions.qhyper) | Calculate hypergeometric distribution quantile function           |
| [`rhyper`](kma_pas.distributions.md#kma_pas.distributions.rhyper) | Generate random samples from hypergeometric distribution          |

### ⁉️ [Testing](kma_pas.testing.md) `STABLE`

| Function                                                            | Description                                 |
| ------------------------------------------------------------------- | ------------------------------------------- |
| [`shapiro_test`](kma_pas.testing.md#kma_pas.testing.shapiro_test)   | Perform Shapiro-Wilk normality test         |
| [`t_test`](kma_pas.testing.md#kma_pas.testing.t_test)               | Perform Student's t-test                    |
| [`var_test`](kma_pas.testing.md#kma_pas.testing.var_test)           | Perform F-test for equality of variances    |
| [`ks_test`](kma_pas.testing.md#kma_pas.testing.ks_test)             | Perform Kolmogorov-Smirnov test             |
| [`lillie_test`](kma_pas.testing.md#kma_pas.testing.lillie_test)     | Perform Lilliefors test for normality       |
| [`anderson_test`](kma_pas.testing.md#kma_pas.testing.anderson_test) | Perform Anderson-Darling test for normality |

---

**Generate docs:** `poetry run python pydoc-generation.py`

**Run tests:** `poetry run pytest`
