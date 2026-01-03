# 📚 KMA-PAS Documentation

> Python statistical library for UJEP KMA PAS course - R-compatible functions

## Quick Links

- [📖 API Reference](#api-reference)

## API Reference

### 📥 [I/O Functions](kma_pas.io.md) `STABLE`

| Function                                            | Description                             |
| --------------------------------------------------- | --------------------------------------- |
| [`load_rdata`](kma_pas.io.md#kma_pas_io_load_rdata) | Load RData file into dict of DataFrames |
| [`load_json`](kma_pas.io.md#kma_pas_io_load_json)   | Load JSON file into DataFrame           |
| [`load_csv`](kma_pas.io.md#kma_pas_io_load_csv)     | Load CSV file into DataFrame            |
| [`save_rdata`](kma_pas.io.md#kma_pas_io_save_rdata) | Save dict of DataFrames to RData file   |
| [`save_json`](kma_pas.io.md#kma_pas_io_save_json)   | Save data to JSON file                  |
| [`save_csv`](kma_pas.io.md#kma_pas_io_save_csv)     | Save DataFrame to CSV file              |

### 📊 [Frequency Analysis](kma_pas.frequency.md) `STABLE`

| Function                                                                        | Description                                                |
| ------------------------------------------------------------------------------- | ---------------------------------------------------------- |
| [`freq_abs`](kma_pas.frequency.md#kma_pas_frequency_freq_abs)                   | Calculate absolute frequency                               |
| [`freq_rel`](kma_pas.frequency.md#kma_pas_frequency_freq_rel)                   | Calculate relative frequency                               |
| [`freq_cum_abs`](kma_pas.frequency.md#kma_pas_frequency_freq_cum_abs)           | Calculate cumulative absolute frequency                    |
| [`freq_cum_rel`](kma_pas.frequency.md#kma_pas_frequency_freq_cum_rel)           | Calculate cumulative relative frequency                    |
| [`freq_dist`](kma_pas.frequency.md#kma_pas_frequency_freq_dist)                 | Create frequency distribution table                        |
| [`freq_dist_grouped`](kma_pas.frequency.md#kma_pas_frequency_freq_dist_grouped) | Create frequency distribution table with interval grouping |

### 🔢 [Utilities](kma_pas.utilities.md) `STABLE`

| Function                                                        | Description                                              |
| --------------------------------------------------------------- | -------------------------------------------------------- |
| [`hist`](kma_pas.utilities.md#kma_pas_utilities_hist)           | Create histogram data from a Series or list              |
| [`factor`](kma_pas.utilities.md#kma_pas_utilities_factor)       | Mimic R's factor() function                              |
| [`sort`](kma_pas.utilities.md#kma_pas_utilities_sort)           | Sort a Series                                            |
| [`poly_data`](kma_pas.utilities.md#kma_pas_utilities_poly_data) | Generate frequency polygon data from labels and values   |
| [`density`](kma_pas.utilities.md#kma_pas_utilities_density)     | Estimate density using Gaussian kernel density           |
| [`nrow`](kma_pas.utilities.md#kma_pas_utilities_nrow)           | Get number of rows in a DataFrame                        |
| [`sample`](kma_pas.utilities.md#kma_pas_utilities_sample)       | Draw a random sample from a Series or DataFrame          |
| [`ifelse`](kma_pas.utilities.md#kma_pas_utilities_ifelse)       | Vectorized conditional selection from two Series         |
| [`seq`](kma_pas.utilities.md#kma_pas_utilities_seq)             | Generate a sequence of numbers                           |
| [`clt_examp`](kma_pas.utilities.md#kma_pas_utilities_clt_examp) | Central Limit Theorem demonstration with 4 distributions |

### ⚙️ [Descriptive Statistics](kma_pas.descriptive.md) `STABLE`

| Function                                                                        | Description                                                             |
| ------------------------------------------------------------------------------- | ----------------------------------------------------------------------- |
| [`min`](kma_pas.descriptive.md#kma_pas_descriptive_min)                         | Get minimum value from a Series or DataFrame column                     |
| [`max`](kma_pas.descriptive.md#kma_pas_descriptive_max)                         | Get maximum value from a Series or DataFrame column                     |
| [`quantile`](kma_pas.descriptive.md#kma_pas_descriptive_quantile)               | Get quantile value from a Series or DataFrame column                    |
| [`median`](kma_pas.descriptive.md#kma_pas_descriptive_median)                   | Get median value from a Series or DataFrame column                      |
| [`mean`](kma_pas.descriptive.md#kma_pas_descriptive_mean)                       | Get mean value from a Series or DataFrame column                        |
| [`var`](kma_pas.descriptive.md#kma_pas_descriptive_var)                         | Get variance from a Series or DataFrame column                          |
| [`sd`](kma_pas.descriptive.md#kma_pas_descriptive_sd)                           | Get standard deviation from a Series or DataFrame column                |
| [`fivenum`](kma_pas.descriptive.md#kma_pas_descriptive_fivenum)                 | Get five-number summary (MIN, Q1, MEDIAN, Q3, MAX)                      |
| [`IQR`](kma_pas.descriptive.md#kma_pas_descriptive_IQR)                         | Get interquartile range from a Series or DataFrame column               |
| [`MAD`](kma_pas.descriptive.md#kma_pas_descriptive_MAD)                         | Get median absolute deviation from a Series or DataFrame column         |
| [`coef_var`](kma_pas.descriptive.md#kma_pas_descriptive_coef_var)               | Get coefficient of variation from a Series or DataFrame column          |
| [`scale`](kma_pas.descriptive.md#kma_pas_descriptive_scale)                     | Scale values to have mean 0 and standard deviation 1                    |
| [`skew`](kma_pas.descriptive.md#kma_pas_descriptive_skew)                       | Get skewness from a Series or DataFrame column                          |
| [`kurt`](kma_pas.descriptive.md#kma_pas_descriptive_kurt)                       | Get kurtosis from a Series or DataFrame column                          |
| [`modus`](kma_pas.descriptive.md#kma_pas_descriptive_modus)                     | Get modus (most frequent value) from a Series or DataFrame column       |
| [`summary`](kma_pas.descriptive.md#kma_pas_descriptive_summary)                 | Get summary of all descriptive methods for a Series or DataFrame column |
| [`HuberM`](kma_pas.descriptive.md#kma_pas_descriptive_HuberM)                   | Get Huber's M-estimator from a Series or DataFrame column               |
| [`sum_location`](kma_pas.descriptive.md#kma_pas_descriptive_sum_location)       | Get summary of location statistics                                      |
| [`sum_variability`](kma_pas.descriptive.md#kma_pas_descriptive_sum_variability) | Get summary of variability statistics                                   |
| [`sum_shape`](kma_pas.descriptive.md#kma_pas_descriptive_sum_shape)             | Get summary of shape statistics                                         |
| [`cov`](kma_pas.descriptive.md#kma_pas_descriptive_cov)                         | Get covariance between two Series                                       |
| [`cor`](kma_pas.descriptive.md#kma_pas_descriptive_cor)                         | Get correlation between two Series                                      |
| [`trimmed_mean`](kma_pas.descriptive.md#kma_pas_descriptive_trimmed_mean)       | Get trimmed mean from a Series                                          |
| [`bowley`](kma_pas.descriptive.md#kma_pas_descriptive_bowley)                   | Get Bowley's skewness coefficient (quartile-based)                      |
| [`moors`](kma_pas.descriptive.md#kma_pas_descriptive_moors)                     | Get Moors' kurtosis coefficient (octile-based)                          |
| [`outliers`](kma_pas.descriptive.md#kma_pas_descriptive_outliers)               | Detect outliers using IQR, STD, or threshold method                     |
| [`descdist`](kma_pas.descriptive.md#kma_pas_descriptive_descdist)               | Describe distribution characteristics                                   |

### 📋 [Table Functions](kma_pas.table.md) `STABLE`

| Function                                                  | Description                                       |
| --------------------------------------------------------- | ------------------------------------------------- |
| [`unique`](kma_pas.table.md#kma_pas_table_unique)         | Get unique values from a list or Series           |
| [`table`](kma_pas.table.md#kma_pas_table_table)           | Create a frequency table from a list or Series    |
| [`prop_table`](kma_pas.table.md#kma_pas_table_prop_table) | Create a proportional table from a list or Series |
| [`addmargins`](kma_pas.table.md#kma_pas_table_addmargins) | Add row/column margins (totals) to a table        |
| [`cbind`](kma_pas.table.md#kma_pas_table_cbind)           | Column bind two or more DataFrames                |
| [`droplevels`](kma_pas.table.md#kma_pas_table_droplevels) | Drop unused levels from a categorical Series      |
| [`crosstab`](kma_pas.table.md#kma_pas_table_crosstab)     | Create a cross-tabulation table from two Series   |
| [`pivot`](kma_pas.table.md#kma_pas_table_pivot)           | Create a pivot table from a DataFrame             |
| [`tapply`](kma_pas.table.md#kma_pas_table_tapply)         | Apply a function over subsets of a DataFrame      |

### 📈 [Graphs](kma_pas.graphs.md) `STABLE`

| Function                                                                  | Description                                                |
| ------------------------------------------------------------------------- | ---------------------------------------------------------- |
| [`setup_plots`](kma_pas.graphs.md#kma_pas_graphs_setup_plots)             | Setup plotting environment with subplots                   |
| [`show_plots`](kma_pas.graphs.md#kma_pas_graphs_show_plots)               | Display all created plots                                  |
| [`plot_bar`](kma_pas.graphs.md#kma_pas_graphs_plot_bar)                   | Create a bar plot from a Series or DataFrame               |
| [`plot_pie`](kma_pas.graphs.md#kma_pas_graphs_plot_pie)                   | Create a pie chart from a Series or DataFrame              |
| [`plot_hist`](kma_pas.graphs.md#kma_pas_graphs_plot_hist)                 | Create a histogram from a Series or DataFrame              |
| [`plot_line`](kma_pas.graphs.md#kma_pas_graphs_plot_line)                 | Create a line plot with optional fill                      |
| [`plot_scatter`](kma_pas.graphs.md#kma_pas_graphs_plot_scatter)           | Create a scatter plot from two Series                      |
| [`plot_box`](kma_pas.graphs.md#kma_pas_graphs_plot_box)                   | Create a box plot from a Series or DataFrame               |
| [`plot_distribution`](kma_pas.graphs.md#kma_pas_graphs_plot_distribution) | Create a distribution plot (density histogram)             |
| [`plot_poly`](kma_pas.graphs.md#kma_pas_graphs_plot_poly)                 | Create a frequency polygon from a Series                   |
| [`plot_qq`](kma_pas.graphs.md#kma_pas_graphs_plot_qq)                     | Create a Q-Q plot for normality assessment                 |
| [`plot_pmf`](kma_pas.graphs.md#kma_pas_graphs_plot_pmf)                   | Create a probability mass function plot (discrete)         |
| [`plot_cdf`](kma_pas.graphs.md#kma_pas_graphs_plot_cdf)                   | Create a cumulative distribution function plot             |
| [`plot_heatmap`](kma_pas.graphs.md#kma_pas_graphs_plot_heatmap)           | Create a heatmap from a DataFrame                          |
| [`plot_cullen_frey`](kma_pas.graphs.md#kma_pas_graphs_plot_cullen_frey)   | Create a Cullen-Frey graph for distribution identification |

### ➗ [Mathematical Functions](kma_pas.math.md) `STABLE`

| Function                                                | Description                                  |
| ------------------------------------------------------- | -------------------------------------------- |
| [`log`](kma_pas.math.md#kma_pas_math_log)               | Calculate natural logarithm of a Series      |
| [`log2`](kma_pas.math.md#kma_pas_math_log2)             | Calculate base-2 logarithm of a Series       |
| [`log10`](kma_pas.math.md#kma_pas_math_log10)           | Calculate base-10 logarithm of a Series      |
| [`sqrt`](kma_pas.math.md#kma_pas_math_sqrt)             | Calculate square root of a Series            |
| [`pow`](kma_pas.math.md#kma_pas_math_pow)               | Calculate power of a Series                  |
| [`exp`](kma_pas.math.md#kma_pas_math_exp)               | Calculate exponential of a Series            |
| [`abs`](kma_pas.math.md#kma_pas_math_abs)               | Calculate absolute values of a Series        |
| [`round`](kma_pas.math.md#kma_pas_math_round)           | Round values of a Series to specified digits |
| [`floor`](kma_pas.math.md#kma_pas_math_floor)           | Calculate floor of values in a Series        |
| [`ceil`](kma_pas.math.md#kma_pas_math_ceil)             | Calculate ceiling of values in a Series      |
| [`reciprocal`](kma_pas.math.md#kma_pas_math_reciprocal) | Calculate reciprocal of a Series             |

### 🔗 [Distributions](kma_pas.distributions.md) `STABLE`

#### Normal Distribution

| Function                                                        | Description                                      |
| --------------------------------------------------------------- | ------------------------------------------------ |
| [`dnorm`](kma_pas.distributions.md#kma_pas_distributions_dnorm) | Normal distribution density (PDF)                |
| [`pnorm`](kma_pas.distributions.md#kma_pas_distributions_pnorm) | Normal distribution CDF P(X ≤ q)                 |
| [`qnorm`](kma_pas.distributions.md#kma_pas_distributions_qnorm) | Normal distribution quantile function            |
| [`rnorm`](kma_pas.distributions.md#kma_pas_distributions_rnorm) | Generate random samples from normal distribution |

#### Uniform Distribution

| Function                                                        | Description                                       |
| --------------------------------------------------------------- | ------------------------------------------------- |
| [`dunif`](kma_pas.distributions.md#kma_pas_distributions_dunif) | Uniform distribution density (PDF)                |
| [`punif`](kma_pas.distributions.md#kma_pas_distributions_punif) | Uniform distribution CDF P(X ≤ q)                 |
| [`runif`](kma_pas.distributions.md#kma_pas_distributions_runif) | Generate random samples from uniform distribution |

#### Binomial Distribution

| Function                                                          | Description                                        |
| ----------------------------------------------------------------- | -------------------------------------------------- |
| [`dbinom`](kma_pas.distributions.md#kma_pas_distributions_dbinom) | Binomial distribution PMF                          |
| [`pbinom`](kma_pas.distributions.md#kma_pas_distributions_pbinom) | Binomial distribution CDF P(X ≤ q)                 |
| [`qbinom`](kma_pas.distributions.md#kma_pas_distributions_qbinom) | Binomial distribution quantile function            |
| [`rbinom`](kma_pas.distributions.md#kma_pas_distributions_rbinom) | Generate random samples from binomial distribution |

#### Poisson Distribution

| Function                                                        | Description                                       |
| --------------------------------------------------------------- | ------------------------------------------------- |
| [`dpois`](kma_pas.distributions.md#kma_pas_distributions_dpois) | Poisson distribution PMF                          |
| [`ppois`](kma_pas.distributions.md#kma_pas_distributions_ppois) | Poisson distribution CDF P(X ≤ q)                 |
| [`qpois`](kma_pas.distributions.md#kma_pas_distributions_qpois) | Poisson distribution quantile function            |
| [`rpois`](kma_pas.distributions.md#kma_pas_distributions_rpois) | Generate random samples from Poisson distribution |

#### Geometric Distribution

| Function                                                        | Description                                         |
| --------------------------------------------------------------- | --------------------------------------------------- |
| [`dgeom`](kma_pas.distributions.md#kma_pas_distributions_dgeom) | Geometric distribution PMF                          |
| [`pgeom`](kma_pas.distributions.md#kma_pas_distributions_pgeom) | Geometric distribution CDF P(X ≤ q)                 |
| [`qgeom`](kma_pas.distributions.md#kma_pas_distributions_qgeom) | Geometric distribution quantile function            |
| [`rgeom`](kma_pas.distributions.md#kma_pas_distributions_rgeom) | Generate random samples from geometric distribution |

#### Hypergeometric Distribution

| Function                                                          | Description                                              |
| ----------------------------------------------------------------- | -------------------------------------------------------- |
| [`dhyper`](kma_pas.distributions.md#kma_pas_distributions_dhyper) | Hypergeometric distribution PMF                          |
| [`phyper`](kma_pas.distributions.md#kma_pas_distributions_phyper) | Hypergeometric distribution CDF P(X ≤ q)                 |
| [`qhyper`](kma_pas.distributions.md#kma_pas_distributions_qhyper) | Hypergeometric distribution quantile function            |
| [`rhyper`](kma_pas.distributions.md#kma_pas_distributions_rhyper) | Generate random samples from hypergeometric distribution |

#### Lognormal Distribution

| Function                                                          | Description                              |
| ----------------------------------------------------------------- | ---------------------------------------- |
| [`dlnorm`](kma_pas.distributions.md#kma_pas_distributions_dlnorm) | Lognormal distribution density (PDF)     |
| [`plnorm`](kma_pas.distributions.md#kma_pas_distributions_plnorm) | Lognormal distribution CDF P(X ≤ q)      |
| [`qlnorm`](kma_pas.distributions.md#kma_pas_distributions_qlnorm) | Lognormal distribution quantile function |

#### Exponential Distribution

| Function                                                      | Description                                           |
| ------------------------------------------------------------- | ----------------------------------------------------- |
| [`dexp`](kma_pas.distributions.md#kma_pas_distributions_dexp) | Exponential distribution density (PDF)                |
| [`pexp`](kma_pas.distributions.md#kma_pas_distributions_pexp) | Exponential distribution CDF P(X ≤ q)                 |
| [`qexp`](kma_pas.distributions.md#kma_pas_distributions_qexp) | Exponential distribution quantile function            |
| [`rexp`](kma_pas.distributions.md#kma_pas_distributions_rexp) | Generate random samples from exponential distribution |

#### Logistic Distribution

| Function                                                          | Description                             |
| ----------------------------------------------------------------- | --------------------------------------- |
| [`dlogis`](kma_pas.distributions.md#kma_pas_distributions_dlogis) | Logistic distribution density (PDF)     |
| [`plogis`](kma_pas.distributions.md#kma_pas_distributions_plogis) | Logistic distribution CDF P(X ≤ q)      |
| [`qlogis`](kma_pas.distributions.md#kma_pas_distributions_qlogis) | Logistic distribution quantile function |

#### Beta Distribution

| Function                                                        | Description                                    |
| --------------------------------------------------------------- | ---------------------------------------------- |
| [`dbeta`](kma_pas.distributions.md#kma_pas_distributions_dbeta) | Beta distribution density (PDF)                |
| [`pbeta`](kma_pas.distributions.md#kma_pas_distributions_pbeta) | Beta distribution CDF P(X ≤ q)                 |
| [`qbeta`](kma_pas.distributions.md#kma_pas_distributions_qbeta) | Beta distribution quantile function            |
| [`rbeta`](kma_pas.distributions.md#kma_pas_distributions_rbeta) | Generate random samples from beta distribution |

#### Gamma Distribution

| Function                                                          | Description                                     |
| ----------------------------------------------------------------- | ----------------------------------------------- |
| [`dgamma`](kma_pas.distributions.md#kma_pas_distributions_dgamma) | Gamma distribution density (PDF)                |
| [`pgamma`](kma_pas.distributions.md#kma_pas_distributions_pgamma) | Gamma distribution CDF P(X ≤ q)                 |
| [`qgamma`](kma_pas.distributions.md#kma_pas_distributions_qgamma) | Gamma distribution quantile function            |
| [`rgamma`](kma_pas.distributions.md#kma_pas_distributions_rgamma) | Generate random samples from gamma distribution |

### ⁉️ [Testing](kma_pas.testing.md) `STABLE`

| Function                                                            | Description                                      |
| ------------------------------------------------------------------- | ------------------------------------------------ |
| [`shapiro_test`](kma_pas.testing.md#kma_pas_testing_shapiro_test)   | Perform Shapiro-Wilk normality test              |
| [`t_test`](kma_pas.testing.md#kma_pas_testing_t_test)               | Perform Student's t-test                         |
| [`var_test`](kma_pas.testing.md#kma_pas_testing_var_test)           | Perform F-test for equality of variances         |
| [`ks_test`](kma_pas.testing.md#kma_pas_testing_ks_test)             | Perform Kolmogorov-Smirnov test                  |
| [`lillie_test`](kma_pas.testing.md#kma_pas_testing_lillie_test)     | Perform Lilliefors test for normality            |
| [`anderson_test`](kma_pas.testing.md#kma_pas_testing_anderson_test) | Perform Anderson-Darling test for normality      |
| [`chi2_test`](kma_pas.testing.md#kma_pas_testing_chi2_test)         | Perform Chi-square test of independence          |
| [`cramers_v`](kma_pas.testing.md#kma_pas_testing_cramers_v)         | Calculate Cramér's V for categorical association |
| [`wilcox_test`](kma_pas.testing.md#kma_pas_testing_wilcox_test)     | Perform Wilcoxon rank-sum test                   |

---

**Generate docs:** `poetry run python pydoc-generation.py`

**Run tests:** `poetry run pytest`
