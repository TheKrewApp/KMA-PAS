# 📚 KMA-PAS Documentation

> Python statistical library for UJEP KMA PAS course - R-compatible functions

## Quick Links

- [📖 API Reference](#api-reference)

## API Reference

### 📥 [I/O Functions](kma_pas.io.md) `STABLE`

| Function                                 | Description                             |
| ---------------------------------------- | --------------------------------------- |
| [`load_rdata`](kma_pas.io.md#load_rdata) | Load RData file into dict of DataFrames |
| [`load_json`](kma_pas.io.md#load_json)   | Load JSON file into DataFrame           |
| [`load_csv`](kma_pas.io.md#load_csv)     | Load CSV file into DataFrame            |
| [`save_rdata`](kma_pas.io.md#save_rdata) | Save dict of DataFrames to RData file   |
| [`save_json`](kma_pas.io.md#save_json)   | Save data to JSON file                  |
| [`save_csv`](kma_pas.io.md#csv)          | Save DataFrame to CSV file              |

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

| Function                                      | Description                                            |
| --------------------------------------------- | ------------------------------------------------------ |
| [`hist`](kma_pas.utilities.md#hist)           | Create histogram data from a Series or list            |
| [`factor`](kma_pas.utilities.md#factor)       | Mimic R's factor() function                            |
| [`sort`](kma_pas.utilities.md#sort)           | Sort a Series                                          |
| [`poly_data`](kma_pas.utilities.md#poly_data) | Generate frequency polygon data from labels and values |
| [`density`](kma_pas.utilities.md#density)     | Estimate density using Gaussian kernel density         |
| [`nrow`](kma_pas.utilities.md#nrow)           | Get number of rows in a DataFrame                      |
| [`sample`](kma_pas.utilities.md#sample)       | Draw a random sample from a Series or DataFrame        |
| [`ifelse`](kma_pas.utilities.md#ifelse)       | Vectorized conditional selection from two Series       |
| [`seq`](kma_pas.utilities.md#seq)             | Generate a sequence of numbers                         |

### ⚙️ [Descriptive Statistics](kma_pas.descriptive.md) `STABLE`

| Function                                                    | Description                                                                          |
| ----------------------------------------------------------- | ------------------------------------------------------------------------------------ |
| [`min`](kma_pas.descriptive.md#min)                         | Get minimum value from a Series or DataFrame column                                  |
| [`max`](kma_pas.descriptive.md#max)                         | Get maximum value from a Series or DataFrame column                                  |
| [`quantile`](kma_pas.descriptive.md#quantile)               | Get quantile value from a Series or DataFrame column                                 |
| [`median`](kma_pas.descriptive.md#median)                   | Get median value from a Series or DataFrame column                                   |
| [`mean`](kma_pas.descriptive.md#mean)                       | Get mean value from a Series or DataFrame column                                     |
| [`var`](kma_pas.descriptive.md#var)                         | Get variance from a Series or DataFrame column                                       |
| [`sd`](kma_pas.descriptive.md#sd)                           | Get standard deviation from a Series or DataFrame column                             |
| [`fivenum`](kma_pas.descriptive.md#fivenum)                 | Get five-number summary (MIN, Q1, MEAN, Q3, MAX) from a Series or DataFrame column   |
| [`IQR`](kma_pas.descriptive.md#IQR)                         | Get interquartile range from a Series or DataFrame column                            |
| [`MAD`](kma_pas.descriptive.md#MAD)                         | Get median absolute deviation from a Series or DataFrame column                      |
| [`coef_var`](kma_pas.descriptive.md#coef_var)               | Get coefficient of variation from a Series or DataFrame column                       |
| [`scale`](kma_pas.descriptive.md#scale)                     | Scale values in a Series or DataFrame column to have mean 0 and standard deviation 1 |
| [`skew`](kma_pas.descriptive.md#skew)                       | Get skewness from a Series or DataFrame column                                       |
| [`kurt`](kma_pas.descriptive.md#kurt)                       | Get kurtosis from a Series or DataFrame column                                       |
| [`modus`](kma_pas.descriptive.md#modus)                     | Get modus (most frequent value) from a Series or DataFrame column                    |
| [`summary`](kma_pas.descriptive.md#summary)                 | Get summary of all descriptive methods for a Series or DataFrame column              |
| [`HuberM`](kma_pas.descriptive.md#HuberM)                   | Get Huber's M-estimator from a Series or DataFrame column                            |
| [`sum_location`](kma_pas.descriptive.md#sum_location)       | Get summary of location statistics from a Series or DataFrame column                 |
| [`sum_variability`](kma_pas.descriptive.md#sum_variability) | Get summary of variability statistics from a Series or DataFrame column              |
| [`sum_shape`](kma_pas.descriptive.md#sum_shape)             | Get summary of shape statistics from a Series or DataFrame column                    |
| [`cov`](kma_pas.descriptive.md#cov)                         | Get covariance between two Series or DataFrame columns                               |
| [`cor`](kma_pas.descriptive.md#cor)                         | Get correlation between two Series or DataFrame columns                              |
| [`trimmed_mean`](kma_pas.descriptive.md#trimmed_mean)       | Get trimmed mean from a Series or DataFrame column                                   |
| [`bowley`](kma_pas.descriptive.md#bowley)                   | Get Bowley's skewness from a Series or DataFrame column                              |

### 📋 [Table Functions](kma_pas.table.md) `STABLE`

| Function                                    | Description                                       |
| ------------------------------------------- | ------------------------------------------------- |
| [`unique`](kma_pas.table.md#unique)         | Get unique values from a list or Series           |
| [`table`](kma_pas.table.md#table)           | Create a frequency table from a list or Series    |
| [`prop_table`](kma_pas.table.md#prop_table) | Create a proportional table from a list or Series |
| [`cbind`](kma_pas.table.md#cbind)           | Column bind two or more DataFrames                |
| [`droplevels`](kma_pas.table.md#droplevels) | Drop unused levels from a categorical Series      |
| [`crosstab`](kma_pas.table.md#crosstab)     | Create a cross-tabulation table from two Series   |
| [`pivot`](kma_pas.table.md#pivot)           | Create a pivot table from a DataFrame             |
| [`tapply`](kma_pas.table.md#tapply)         | Apply a function over subsets of a DataFrame      |

### 📈 [Graphs](kma_pas.graphs.md) `STABLE`

| Function                                                   | Description                                                               |
| ---------------------------------------------------------- | ------------------------------------------------------------------------- |
| [`plot_bar`](kma_pas.graphs.md#plot_bar)                   | Create a bar plot from a Series or DataFrame                              |
| [`plot_pie`](kma_pas.graphs.md#plot_pie)                   | Create a pie chart from a Series or DataFrame                             |
| [`plot_hist`](kma_pas.graphs.md#plot_hist)                 | Create a histogram from a Series or DataFrame                             |
| [`plot_line`](kma_pas.graphs.md#plot_line)                 | Create a line plot from a Series or DataFrame                             |
| [`plot_scatter`](kma_pas.graphs.md#plot_scatter)           | Create a scatter plot from two Series or DataFrame                        |
| [`plot_box`](kma_pas.graphs.md#plot_box)                   | Create a box plot from a Series or DataFrame                              |
| [`plot_distribution`](kma_pas.graphs.md#plot_distribution) | Create a distribution plot from a Series or DataFrame !! MIGHT CHANGE !!  |
| [`plot_poly`](kma_pas.graphs.md#plot_poly)                 | Create a frequency polygon from a Series or DataFrame                     |
| [`plot_qq`](kma_pas.graphs.md#plot_qq)                     | Create a Q-Q plot from a Series or DataFrame                              |
| [`plot_pmf`](kma_pas.graphs.md#plot_pmf)                   | Create a probability mass function plot from a Series or DataFrame        |
| [`plot_cdf`](kma_pas.graphs.md#plot_cdf)                   | Create a cumulative distribution function plot from a Series or DataFrame |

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

| Function                                    | Description                                                       |
| ------------------------------------------- | ----------------------------------------------------------------- |
| [`dnorm`](kma_pas.distributions.md#dnorm)   | Calculate normal distribution density                             |
| [`pnorm`](kma_pas.distributions.md#pnorm)   | Calculate normal distribution cumulative density function         |
| [`qnorm`](kma_pas.distributions.md#qnorm)   | Calculate normal distribution quantile function                   |
| [`rnorm`](kma_pas.distributions.md#rnorm)   | Generate random samples from normal distribution                  |
| [`dunif`](kma_pas.distributions.md#dunif)   | Calculate uniform distribution density                            |
| [`punif`](kma_pas.distributions.md#punif)   | Calculate uniform distribution cumulative density function        |
| [`runif`](kma_pas.distributions.md#runif)   | Generate random samples from uniform distribution                 |
| [`dbinom`](kma_pas.distributions.md#dbinom) | Calculate binomial distribution density                           |
| [`pbinom`](kma_pas.distributions.md#pbinom) | Calculate binomial distribution cumulative density function       |
| [`qbinom`](kma_pas.distributions.md#qbinom) | Calculate binomial distribution quantile function                 |
| [`rbinom`](kma_pas.distributions.md#rbinom) | Generate random samples from binomial distribution                |
| [`dpois`](kma_pas.distributions.md#dpois)   | Calculate Poisson distribution density                            |
| [`ppois`](kma_pas.distributions.md#ppois)   | Calculate Poisson distribution cumulative density function        |
| [`qpois`](kma_pas.distributions.md#qpois)   | Calculate Poisson distribution quantile function                  |
| [`rpois`](kma_pas.distributions.md#rpois)   | Generate random samples from Poisson distribution                 |
| [`dgeom`](kma_pas.distributions.md#dgeom)   | Calculate geometric distribution density                          |
| [`pgeom`](kma_pas.distributions.md#pgeom)   | Calculate geometric distribution cumulative density function      |
| [`qgeom`](kma_pas.distributions.md#qgeom)   | Calculate geometric distribution quantile function                |
| [`rgeom`](kma_pas.distributions.md#rgeom)   | Generate random samples from geometric distribution               |
| [`dhyper`](kma_pas.distributions.md#dhyper) | Calculate hypergeometric distribution density                     |
| [`phyper`](kma_pas.distributions.md#phyper) | Calculate hypergeometric distribution cumulative density function |
| [`qhyper`](kma_pas.distributions.md#qhyper) | Calculate hypergeometric distribution quantile function           |
| [`rhyper`](kma_pas.distributions.md#rhyper) | Generate random samples from hypergeometric distribution          |

### ⁉️ [Testing](kma_pas.testing.md) `STABLE`

| Function                                            | Description                                 |
| --------------------------------------------------- | ------------------------------------------- |
| [`shapiro_test`](kma_pas.testing.md#shapiro_test)   | Perform Shapiro-Wilk normality test         |
| [`t_test`](kma_pas.testing.md#t_test)               | Perform Student's t-test                    |
| [`var_test`](kma_pas.testing.md#var_test)           | Perform F-test for equality of variances    |
| [`ks_test`](kma_pas.testing.md#ks_test)             | Perform Kolmogorov-Smirnov test             |
| [`lillie_test`](kma_pas.testing.md#lillie_test)     | Perform Lilliefors test for normality       |
| [`anderson_test`](kma_pas.testing.md#anderson_test) | Perform Anderson-Darling test for normality |

---

**Generate docs:** `poetry run python pydoc-generation.py`

**Run tests:** `poetry run pytest`
