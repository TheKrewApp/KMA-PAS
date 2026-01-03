# Table of Contents

* [kma\_pas.testing](#kma_pas.testing)
  * [shapiro\_test](#kma_pas.testing.shapiro_test)
  * [t\_test](#kma_pas.testing.t_test)
  * [var\_test](#kma_pas.testing.var_test)
  * [ks\_test](#kma_pas.testing.ks_test)
  * [lillie\_test](#kma_pas.testing.lillie_test)
  * [anderson\_test](#kma_pas.testing.anderson_test)
  * [chi2\_test](#kma_pas.testing.chi2_test)
  * [cramers\_v](#kma_pas.testing.cramers_v)
  * [wilcox\_test](#kma_pas.testing.wilcox_test)

<a id="kma_pas.testing"></a>

# kma_pas.testing

Statistical hypothesis testing functions (like R's test functions).

Functions for testing statistical hypotheses:
- shapiro_test: Shapiro-Wilk test for normality
- lillie_test: Lilliefors test for normality
- anderson_test: Anderson-Darling test for normality
- t_test: One-sample, two-sample, and paired t-tests
- wilcox_test: Wilcoxon rank sum test (one-sample or two-sample)
- var_test: F-test for equality of variances
- ks_test: Kolmogorov-Smirnov test
- chi2_test: Chi-square test of independence for categorical variables
- cramers_v: Cramér's V measure of association for categorical variables

<a id="kma_pas.testing.shapiro_test"></a>

#### kma_pas.testing.shapiro_test

```python
def shapiro_test(data: pd.Series) -> Tuple[float, float]
```

Perform Shapiro-Wilk test for normality (like R's shapiro.test()).

The Shapiro-Wilk test tests the null hypothesis that the data was drawn
from a normal distribution.

**Arguments**:

- `data` _pd.Series_ - Input data (sample size should be between 3 and 5000)
  

**Returns**:

  Tuple[float, float]: (statistic, p_value)
  - statistic: W statistic (closer to 1 indicates more normality)
  - p_value: p-value for the hypothesis test
  If p < 0.05, reject H0 (data not normal)
  If p >= 0.05, fail to reject (data could be normal)
  

**Example**:

    ```python
    data = pd.Series(np.random.normal(0, 1, 100))
    stat, p = shapiro_test(data)
    print(f"W = {stat:.4f}, p-value = {p:.4f}")
    if p < 0.05:
    print("Data is NOT normally distributed")
    else:
    print("Data could be normally distributed")
    ```
  

**Notes**:

  - For small samples (n < 50), test may lack power
  - For large samples (n > 5000), even small deviations may be significant
  - Most powerful test for normality
  
  R equivalent:
  shapiro.test(x)

<a id="kma_pas.testing.t_test"></a>

#### kma_pas.testing.t_test

```python
def t_test(x: pd.Series,
           y: Optional[pd.Series] = None,
           mu: float = 0,
           alternative: Literal["two.sided", "less", "greater"] = "two.sided",
           paired: bool = False,
           var_equal: bool = True,
           conf_level: float = 0.95) -> dict
```

Perform Student's t-test (like R's t.test()).

Performs one-sample, two-sample, or paired t-test depending on parameters.

**Arguments**:

- `x` _pd.Series_ - First sample (or only sample for one-sample test)
- `y` _pd.Series, optional_ - Second sample for two-sample test. Default: None
- `mu` _float, optional_ - True value of mean (one-sample) or difference (two-sample). Default: 0
- `alternative` _str, optional_ - Alternative hypothesis. Default: "two.sided"
  - "two.sided": Mean is not equal to mu
  - "less": Mean is less than mu
  - "greater": Mean is greater than mu
- `paired` _bool, optional_ - If True, perform paired t-test. Default: False
- `var_equal` _bool, optional_ - If True, assume equal variances (pooled t-test).
  If False, use Welch's t-test. Default: True
- `conf_level` _float, optional_ - Confidence level (0-1). Default: 0.95
  

**Returns**:

- `dict` - Dictionary containing:
  - 'statistic': t-statistic
  - 'p_value': p-value
  - 'conf_int': Confidence interval tuple (lower, upper)
  - 'estimate': Sample mean(s)
  - 'df': Degrees of freedom
  

**Example**:

    ```python
    # One-sample t-test: Is mean = 0?
    data = pd.Series([1.2, 2.3, 1.8, 2.1, 1.9])
    result = t_test(data, mu=0)
    print(f"t = {result['statistic']:.3f}, p = {result['p_value']:.3f}")
    ```
  
    ```python
    # Two-sample t-test: Are means equal?
    group1 = pd.Series([23, 25, 27, 29, 31])
    group2 = pd.Series([18, 20, 22, 24, 26])
    result = t_test(group1, group2)
    ```
  
    ```python
    # Paired t-test
    before = pd.Series([120, 135, 128, 142, 138])
    after = pd.Series([115, 130, 125, 138, 135])
    result = t_test(before, after, paired=True)
    ```
  
  R equivalent:
  t.test(x, y, mu=0, alternative="two.sided", paired=FALSE, var.equal=TRUE)

<a id="kma_pas.testing.var_test"></a>

#### kma_pas.testing.var_test

```python
def var_test(x: pd.Series,
             y: pd.Series,
             ratio: float = 1,
             alternative: Literal["two.sided", "less",
                                  "greater"] = "two.sided",
             conf_level: float = 0.95) -> dict
```

Perform F-test for equality of variances (like R's var.test()).

Tests the null hypothesis that the ratio of variances equals 'ratio'.

**Arguments**:

- `x` _pd.Series_ - First sample
- `y` _pd.Series_ - Second sample
- `ratio` _float, optional_ - Hypothesized ratio of variances (var(x)/var(y)). Default: 1
- `alternative` _str, optional_ - Alternative hypothesis. Default: "two.sided"
  - "two.sided": Ratio is not equal to 'ratio'
  - "less": Ratio is less than 'ratio'
  - "greater": Ratio is greater than 'ratio'
- `conf_level` _float, optional_ - Confidence level. Default: 0.95
  

**Returns**:

- `dict` - Dictionary containing:
  - 'statistic': F-statistic
  - 'p_value': p-value
  - 'conf_int': Confidence interval for variance ratio
  - 'estimate': Ratio of sample variances
  - 'df': Tuple of (df1, df2)
  

**Example**:

    ```python
    group1 = pd.Series([23, 25, 27, 29, 31, 24, 26])
    group2 = pd.Series([18, 20, 22, 24, 26, 19, 21, 23])
    result = var_test(group1, group2)
    print(f"F = {result['statistic']:.3f}, p = {result['p_value']:.3f}")
    if result['p_value'] > 0.05:
    print("Equal variances (use var.equal=TRUE)")
    ```
  
  R equivalent:
  var.test(x, y, ratio=1, alternative="two.sided")

<a id="kma_pas.testing.ks_test"></a>

#### kma_pas.testing.ks_test

```python
def ks_test(x: pd.Series,
            y: Union[pd.Series, str] = "norm") -> Tuple[float, float]
```

Perform Kolmogorov-Smirnov test (like R's ks.test()).

Tests whether a sample follows a specified distribution, or whether
two samples come from the same distribution.

**Arguments**:

- `x` _pd.Series_ - Sample data
- `y` _pd.Series | str, optional_ - Either a second sample (two-sample test)
  or distribution name (one-sample test). Default: "norm"
  Distribution names: "norm", "uniform", "expon"
  

**Returns**:

  Tuple[float, float]: (statistic, p_value)
  - statistic: D statistic (maximum distance between CDFs)
  - p_value: p-value for the test
  

**Example**:

    ```python
    # Test for normality
    data = pd.Series(np.random.normal(0, 1, 100))
    stat, p = ks_test(data, "norm")
    print(f"D = {stat:.4f}, p = {p:.4f}")
    ```
  
    ```python
    # Compare two samples
    sample1 = pd.Series(np.random.normal(0, 1, 50))
    sample2 = pd.Series(np.random.normal(0.5, 1, 50))
    stat, p = ks_test(sample1, sample2)
    ```
  
  R equivalent:
  ks.test(x, "pnorm")  # One-sample
  ks.test(x, y)        # Two-sample

<a id="kma_pas.testing.lillie_test"></a>

#### kma_pas.testing.lillie_test

```python
def lillie_test(data: pd.Series) -> Tuple[float, float]
```

Perform Lilliefors test for normality (like R's lillie.test()).

The Lilliefors test is a modified Kolmogorov-Smirnov test for normality.
Unlike the standard KS test, it estimates parameters from the data,
making it more appropriate for testing normality.

**Arguments**:

- `data` _pd.Series_ - Input data
  

**Returns**:

  Tuple[float, float]: (statistic, p_value)
  - statistic: D statistic (maximum distance from normal CDF)
  - p_value: p-value for the test
  If p < 0.05, reject H0 (data not normal)
  

**Example**:

    ```python
    data = pd.Series(np.random.normal(0, 1, 100))
    stat, p = lillie_test(data)
    print(f"Lilliefors: D = {stat:.4f}, p = {p:.4f}")
    if p > 0.05:
    print("Data is normally distributed")
    ```
  

**Notes**:

  - More powerful than KS test for normality
  - Parameters estimated from data (not pre-specified)
  - Good for sample sizes > 4
  
  R equivalent:
  library(nortest)
  lillie.test(x)

<a id="kma_pas.testing.anderson_test"></a>

#### kma_pas.testing.anderson_test

```python
def anderson_test(data: pd.Series,
                  dist: str = "pnorm",
                  mean: Optional[float] = None,
                  sd: Optional[float] = None,
                  **kwargs) -> dict
```

Perform Anderson-Darling test for distribution fit (like R's ad.test()).

The Anderson-Darling test is a modification of the Kolmogorov-Smirnov test
that gives more weight to the tails of the distribution.

**Arguments**:

- `data` _pd.Series_ - Input data
- `dist` _str, optional_ - Distribution to test against. Default: "pnorm"
- `Options` - "pnorm" (or "norm"), "pexp" (or "expon"), "logistic", "gumbel"
- `mean` _float, optional_ - Mean for normal distribution. If None, estimated from data
- `sd` _float, optional_ - Standard deviation for normal. If None, estimated from data
- `**kwargs` - Additional parameters for other distributions
  

**Returns**:

- `dict` - Dictionary containing:
  - 'statistic': A² statistic
  - 'critical_values': Array of critical values
  - 'significance_levels': Array of significance levels (%)
  - 'p_value': Approximate p-value (for normal distribution)
  

**Example**:

    ```python
    from kma_pas import anderson_test, mean, sd
    data = pd.Series(np.random.normal(5, 2, 100))
    # Test with estimated parameters (default)
    result = anderson_test(data, "pnorm")
    # Test with specified parameters (like R)
    result = anderson_test(data, "pnorm", mean=mean(data), sd=sd(data))
    print(f"A² = {result['statistic']:.4f}, p = {result['p_value']:.4f}")
    # Check at 5% significance level
    if result['statistic'] < result['critical_values'][2]:  # 5% level
    print("Data is normally distributed (at 5% level)")
    ```
  

**Notes**:

  - More powerful than KS test, especially for tail behavior
  - Critical values provided for different significance levels
  - For normal distribution, also provides approximate p-value
  - When mean/sd are specified, data is standardized before testing
  
  R equivalent:
  library(nortest)
  ad.test(x)
  # Or with parameters:
  AndersonDarlingTest(x, "pnorm", mean=mean(x), sd=sd(x))

<a id="kma_pas.testing.chi2_test"></a>

#### kma_pas.testing.chi2_test

```python
def chi2_test(table: pd.DataFrame) -> dict
```

Perform Chi-square test of independence for a contingency table.

Tests whether two categorical variables are independent.

**Arguments**:

- `table` - Contingency table (from table() function)
  

**Returns**:

  dict with:
  - statistic: Chi-square statistic
  - p_value: p-value
  - dof: degrees of freedom
  - expected: expected frequencies
  

**Example**:

    ```python
    t = table(clarity, color)
    result = chi2_test(t)
    # p < 0.05 → variables are related
    # p >= 0.05 → cannot reject independence
    ```

<a id="kma_pas.testing.cramers_v"></a>

#### kma_pas.testing.cramers_v

```python
def cramers_v(table: pd.DataFrame) -> float
```

Calculate Cramér's V - measure of association between categorical variables.

Cramér's V is based on chi-square statistic and measures the strength
of association between two categorical variables.

**Arguments**:

- `table` - Contingency table (from table() function)
  

**Returns**:

- `float` - Cramér's V coefficient (0 to 1)
  
  Interpretation:
  - < 0.1: Negligible (zanedbatelný)
  - 0.1 - 0.3: Weak (slabý)
  - 0.3 - 0.5: Moderate (střední)
  - > 0.5: Strong (silný)
  

**Example**:

    ```python
    t = table(clarity, color)
    v = cramers_v(t)
    print(f"Cramér's V = {v:.4f}")
    ```

<a id="kma_pas.testing.wilcox_test"></a>

#### kma_pas.testing.wilcox_test

```python
def wilcox_test(x: pd.Series,
                y: Optional[pd.Series] = None,
                mu: float = 0,
                alternative: Literal["two.sided", "less",
                                     "greater"] = "two.sided",
                paired: bool = False,
                conf_level: float = 0.95) -> dict
```

Perform Wilcoxon rank sum or signed rank test (like R's wilcox.test()).

Performs one-sample Wilcoxon signed rank test or two-sample Wilcoxon rank sum test
(Mann-Whitney U test) depending on parameters. Non-parametric alternative to t-test.

**Arguments**:

- `x` _pd.Series_ - First sample (or only sample for one-sample test)
- `y` _pd.Series, optional_ - Second sample for two-sample test. Default: None
- `mu` _float, optional_ - Hypothesized location shift for one-sample/paired test. Default: 0
- `alternative` _str, optional_ - Alternative hypothesis. Default: "two.sided"
  - "two.sided": Location differs from mu (or two samples differ)
  - "less": Location is less than mu (or x < y)
  - "greater": Location is greater than mu (or x > y)
- `paired` _bool, optional_ - If True, perform paired test. Default: False
- `conf_level` _float, optional_ - Confidence level (not computed). Default: 0.95
  

**Returns**:

- `dict` - Dictionary containing:
  - 'statistic': Test statistic (W for signed rank, U for rank sum)
  - 'p_value': p-value
  - 'method': Description of test performed
  

**Example**:

    ```python
    # One-sample Wilcoxon signed rank test
    data = pd.Series([12, 15, 18, 21, 24, 19, 16])
    result = wilcox_test(data, mu=20, alternative="less")
    print(f"W = {result['statistic']:.0f}, p = {result['p_value']:.4f}")
    ```
  
    ```python
    # Two-sample Wilcoxon rank sum test (Mann-Whitney U)
    group1 = pd.Series([23, 25, 27, 29, 31])
    group2 = pd.Series([18, 20, 22, 24, 26])
    result = wilcox_test(group1, group2)
    ```
  
    ```python
    # Paired Wilcoxon signed rank test
    before = pd.Series([120, 135, 128, 142, 138])
    after = pd.Series([115, 130, 125, 138, 135])
    result = wilcox_test(before, after, paired=True)
    ```
  

**Notes**:

  - Non-parametric alternative to t-test
  - Does not assume normality
  - Tests median (not mean)
  - One-sample test: Wilcoxon signed rank test
  - Two-sample test: Wilcoxon rank sum test (= Mann-Whitney U test)
  
  R equivalent:
  wilcox.test(x, y, mu=0, alternative="two.sided", paired=FALSE)

