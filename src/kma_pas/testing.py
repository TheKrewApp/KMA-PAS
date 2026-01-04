"""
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
"""

from typing import Tuple, Literal, Union, Optional
import pandas as pd
import numpy as np
from scipy import stats

from kma_pas.internal import clean_series


def shapiro_test(data: pd.Series) -> Tuple[float, float]:
    """Perform Shapiro-Wilk test for normality (like R's shapiro.test()).

    The Shapiro-Wilk test tests the null hypothesis that the data was drawn
    from a normal distribution.

    Args:
        data (pd.Series): Input data (sample size should be between 3 and 5000)

    Returns:
        Tuple[float, float]: (statistic, p_value)
            - statistic: W statistic (closer to 1 indicates more normality)
            - p_value: p-value for the hypothesis test
                       If p < 0.05, reject H0 (data not normal)
                       If p >= 0.05, fail to reject (data could be normal)

    Example:
        ```python
        data = pd.Series(np.random.normal(0, 1, 100))
        stat, p = shapiro_test(data)
        print(f"W = {stat:.4f}, p-value = {p:.4f}")
        if p < 0.05:
        print("Data is NOT normally distributed")
        else:
        print("Data could be normally distributed")
        ```

    Note:
        - For small samples (n < 50), test may lack power
        - For large samples (n > 5000), even small deviations may be significant
        - Most powerful test for normality

    R equivalent:
        shapiro.test(x)
    """
    clean_data = clean_series(data)

    if len(clean_data) < 3:
        raise ValueError("Sample size must be at least 3")

    if len(clean_data) > 5000:
        import warnings

        warnings.warn(
            "Sample size is large (>5000). Test may be too sensitive to minor deviations.",
            UserWarning,
        )

    # Perform Shapiro-Wilk test
    statistic, p_value = stats.shapiro(clean_data)

    # Print formatted output like R
    print("\n\tShapiro-Wilk normality test\n")
    print(f"data:  {data.name if data.name else 'data'}")
    print(f"W = {statistic:.5g}, p-value = {p_value:.5g}\n")

    return float(statistic), float(p_value)


def t_test(
    x: pd.Series,
    y: Optional[pd.Series] = None,
    mu: float = 0,
    alternative: Literal["two.sided", "less", "greater"] = "two.sided",
    paired: bool = False,
    var_equal: bool = True,
    conf_level: float = 0.95,
) -> dict:
    """Perform Student's t-test (like R's t.test()).

    Performs one-sample, two-sample, or paired t-test depending on parameters.

    Args:
        x (pd.Series): First sample (or only sample for one-sample test)
        y (pd.Series, optional): Second sample for two-sample test. Default: None
        mu (float, optional): True value of mean (one-sample) or difference (two-sample). Default: 0
        alternative (str, optional): Alternative hypothesis. Default: "two.sided"
            - "two.sided": Mean is not equal to mu
            - "less": Mean is less than mu
            - "greater": Mean is greater than mu
        paired (bool, optional): If True, perform paired t-test. Default: False
        var_equal (bool, optional): If True, assume equal variances (pooled t-test).
            If False, use Welch's t-test. Default: True
        conf_level (float, optional): Confidence level (0-1). Default: 0.95

    Returns:
        dict: Dictionary containing:
            - 'statistic': t-statistic
            - 'p_value': p-value
            - 'conf_int': Confidence interval tuple (lower, upper)
            - 'estimate': Sample mean(s)
            - 'df': Degrees of freedom

    Example:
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
    """
    x_clean = clean_series(x)

    # One-sample t-test
    if y is None:
        if alternative == "two.sided":
            alt = "two-sided"
        else:
            alt = alternative

        result = stats.ttest_1samp(x_clean, mu, alternative=alt)

        # Calculate confidence interval
        n = len(x_clean)
        df = n - 1
        se = x_clean.std(ddof=1) / np.sqrt(n)
        mean_x = x_clean.mean()
        t_crit = stats.t.ppf((1 + conf_level) / 2, df)
        ci = (mean_x - t_crit * se, mean_x + t_crit * se)

        return {
            "statistic": float(result.statistic),
            "p_value": float(result.pvalue),
            "conf_int": ci,
            "estimate": float(mean_x),
            "df": df,
            "method": "One Sample t-test",
        }

    # Two-sample or paired t-test
    y_clean = clean_series(y)

    if paired:
        # Paired t-test
        if len(x_clean) != len(y_clean):
            raise ValueError("For paired test, x and y must have the same length")

        diff = x_clean - y_clean
        return t_test(diff, mu=mu, alternative=alternative, conf_level=conf_level)

    else:
        # Two-sample t-test
        if alternative == "two.sided":
            alt = "two-sided"
        else:
            alt = alternative

        result = stats.ttest_ind(x_clean, y_clean, equal_var=var_equal, alternative=alt)

        # Calculate confidence interval for difference in means
        mean_x = x_clean.mean()
        mean_y = y_clean.mean()
        diff_mean = mean_x - mean_y

        n1, n2 = len(x_clean), len(y_clean)

        if var_equal:
            # Pooled variance
            df = n1 + n2 - 2
            pooled_var = (
                (n1 - 1) * x_clean.var(ddof=1) + (n2 - 1) * y_clean.var(ddof=1)
            ) / df
            se = np.sqrt(pooled_var * (1 / n1 + 1 / n2))
        else:
            # Welch's approximation
            var1 = x_clean.var(ddof=1)
            var2 = y_clean.var(ddof=1)
            se = np.sqrt(var1 / n1 + var2 / n2)
            df = (var1 / n1 + var2 / n2) ** 2 / (
                (var1 / n1) ** 2 / (n1 - 1) + (var2 / n2) ** 2 / (n2 - 1)
            )

        t_crit = stats.t.ppf((1 + conf_level) / 2, df)
        ci = (diff_mean - t_crit * se, diff_mean + t_crit * se)

        method = "Two Sample t-test" if var_equal else "Welch Two Sample t-test"

        return {
            "statistic": float(result.statistic),
            "p_value": float(result.pvalue),
            "conf_int": ci,
            "estimate": (float(mean_x), float(mean_y)),
            "df": float(df),
            "method": method,
        }


def var_test(
    x: pd.Series,
    y: pd.Series,
    ratio: float = 1,
    alternative: Literal["two.sided", "less", "greater"] = "two.sided",
    conf_level: float = 0.95,
) -> dict:
    """Perform F-test for equality of variances (like R's var.test()).

    Tests the null hypothesis that the ratio of variances equals 'ratio'.

    Args:
        x (pd.Series): First sample
        y (pd.Series): Second sample
        ratio (float, optional): Hypothesized ratio of variances (var(x)/var(y)). Default: 1
        alternative (str, optional): Alternative hypothesis. Default: "two.sided"
            - "two.sided": Ratio is not equal to 'ratio'
            - "less": Ratio is less than 'ratio'
            - "greater": Ratio is greater than 'ratio'
        conf_level (float, optional): Confidence level. Default: 0.95

    Returns:
        dict: Dictionary containing:
            - 'statistic': F-statistic
            - 'p_value': p-value
            - 'conf_int': Confidence interval for variance ratio
            - 'estimate': Ratio of sample variances
            - 'df': Tuple of (df1, df2)

    Example:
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
    """
    x_clean = clean_series(x)
    y_clean = clean_series(y)

    var_x = x_clean.var(ddof=1)
    var_y = y_clean.var(ddof=1)

    # F-statistic
    f_stat = var_x / var_y

    df1 = len(x_clean) - 1
    df2 = len(y_clean) - 1

    # Calculate p-value based on alternative
    if alternative == "two.sided":
        # Two-sided test
        p_value = 2 * min(stats.f.cdf(f_stat, df1, df2), stats.f.sf(f_stat, df1, df2))
    elif alternative == "greater":
        p_value = stats.f.sf(f_stat, df1, df2)
    elif alternative == "less":
        p_value = stats.f.cdf(f_stat, df1, df2)
    else:
        raise ValueError(f"Unknown alternative: {alternative}")

    # Confidence interval for variance ratio
    alpha = 1 - conf_level
    if alternative == "two.sided":
        lower = f_stat / stats.f.ppf(1 - alpha / 2, df1, df2)
        upper = f_stat / stats.f.ppf(alpha / 2, df1, df2)
    elif alternative == "greater":
        lower = f_stat / stats.f.ppf(1 - alpha, df1, df2)
        upper = np.inf
    else:  # less
        lower = 0
        upper = f_stat / stats.f.ppf(alpha, df1, df2)

    return {
        "statistic": float(f_stat),
        "p_value": float(p_value),
        "conf_int": (float(lower), float(upper)),
        "estimate": float(f_stat),
        "df": (df1, df2),
        "method": "F test to compare two variances",
    }


def ks_test(x: pd.Series, y: Union[pd.Series, str] = "norm") -> Tuple[float, float]:
    """Perform Kolmogorov-Smirnov test (like R's ks.test()).

    Tests whether a sample follows a specified distribution, or whether
    two samples come from the same distribution.

    Args:
        x (pd.Series): Sample data
        y (pd.Series | str, optional): Either a second sample (two-sample test)
            or distribution name (one-sample test). Default: "norm"
            Distribution names: "norm", "uniform", "expon"

    Returns:
        Tuple[float, float]: (statistic, p_value)
            - statistic: D statistic (maximum distance between CDFs)
            - p_value: p-value for the test

    Example:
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
    """
    x_clean = clean_series(x)

    if isinstance(y, str):
        # One-sample test against theoretical distribution
        if y == "norm":
            # Standardize data
            mean = x_clean.mean()
            std = x_clean.std(ddof=1)
            x_std = (x_clean - mean) / std
            result = stats.kstest(x_std, "norm")
        elif y == "uniform":
            # Scale to [0, 1]
            x_min, x_max = x_clean.min(), x_clean.max()
            x_scaled = (x_clean - x_min) / (x_max - x_min)
            result = stats.kstest(x_scaled, "uniform")
        elif y == "expon":
            # Exponential distribution
            result = stats.kstest(x_clean, "expon")
        else:
            raise ValueError(f"Unknown distribution: {y}")

        return float(result.statistic), float(result.pvalue)

    else:
        # Two-sample test
        y_clean = clean_series(y)
        result = stats.ks_2samp(x_clean, y_clean)
        return float(result.statistic), float(result.pvalue)


def lillie_test(data: pd.Series) -> Tuple[float, float]:
    """Perform Lilliefors test for normality (like R's lillie.test()).

    The Lilliefors test is a modified Kolmogorov-Smirnov test for normality.
    Unlike the standard KS test, it estimates parameters from the data,
    making it more appropriate for testing normality.

    Args:
        data (pd.Series): Input data

    Returns:
        Tuple[float, float]: (statistic, p_value)
            - statistic: D statistic (maximum distance from normal CDF)
            - p_value: p-value for the test
                       If p < 0.05, reject H0 (data not normal)

    Example:
        ```python
        data = pd.Series(np.random.normal(0, 1, 100))
        stat, p = lillie_test(data)
        print(f"Lilliefors: D = {stat:.4f}, p = {p:.4f}")
        if p > 0.05:
        print("Data is normally distributed")
        ```

    Note:
        - More powerful than KS test for normality
        - Parameters estimated from data (not pre-specified)
        - Good for sample sizes > 4

    R equivalent:
        library(nortest)
        lillie.test(x)
    """
    try:
        from statsmodels.stats.diagnostic import lilliefors
    except ImportError:
        raise ImportError(
            "statsmodels is required for Lilliefors test. Install with: pip install statsmodels"
        )

    clean_data = clean_series(data)

    if len(clean_data) < 5:
        raise ValueError("Sample size must be at least 5")

    # Perform Lilliefors test
    statistic, p_value = lilliefors(clean_data, dist="norm")

    # Print formatted output like R
    print("\n\tLilliefors (Kolmogorov-Smirnov) normality test\n")
    print(f"data:  {data.name if data.name else 'data'}")
    print(f"D = {statistic:.6g}, p-value = {p_value:.6g}\n")

    return float(statistic), float(p_value)


def anderson_test(
    data: pd.Series,
    dist: str = "pnorm",
    mean: Optional[float] = None,
    sd: Optional[float] = None,
    **kwargs,
) -> dict:
    """Perform Anderson-Darling test for distribution fit (like R's ad.test()).

    The Anderson-Darling test is a modification of the Kolmogorov-Smirnov test
    that gives more weight to the tails of the distribution.

    Args:
        data (pd.Series): Input data
        dist (str, optional): Distribution to test against. Default: "pnorm"
            Options: "pnorm" (or "norm"), "pexp" (or "expon"), "logistic", "gumbel"
        mean (float, optional): Mean for normal distribution. If None, estimated from data
        sd (float, optional): Standard deviation for normal. If None, estimated from data
        **kwargs: Additional parameters for other distributions

    Returns:
        dict: Dictionary containing:
            - 'statistic': A² statistic
            - 'critical_values': Array of critical values
            - 'significance_levels': Array of significance levels (%)
            - 'p_value': Approximate p-value (for normal distribution)

    Example:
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

    Note:
        - More powerful than KS test, especially for tail behavior
        - Critical values provided for different significance levels
        - For normal distribution, also provides approximate p-value
        - When mean/sd are specified, data is standardized before testing

    R equivalent:
        library(nortest)
        ad.test(x)
        # Or with parameters:
        AndersonDarlingTest(x, "pnorm", mean=mean(x), sd=sd(x))
    """
    from kma_pas.descriptive import mean as calc_mean, sd as calc_sd

    clean_data = clean_series(data)

    if len(clean_data) < 8:
        raise ValueError("Sample size must be at least 8")

    # Handle R-style distribution names
    dist_map = {"pnorm": "norm", "pexp": "expon", "norm": "norm", "expon": "expon"}
    scipy_dist = dist_map.get(dist, dist)

    # Determine if parameters are specified or estimated
    params_specified = mean is not None or sd is not None

    # Standardize data if testing for normal distribution with parameters
    if scipy_dist == "norm":
        data_mean = mean if mean is not None else calc_mean(clean_data)
        data_sd = sd if sd is not None else calc_sd(clean_data)

        # Standardize data
        standardized = (clean_data - data_mean) / data_sd
        result = stats.anderson(standardized, dist=scipy_dist)
    else:
        # Use data as-is for other distributions
        data_mean = calc_mean(clean_data)
        data_sd = calc_sd(clean_data)
        result = stats.anderson(clean_data, dist=scipy_dist)

    # Calculate p-value for normal distribution
    A2 = result.statistic
    n = len(clean_data)

    if params_specified:
        # Parameters are specified: use formula for complete distribution
        # Apply small sample correction to match R more closely
        A2_corrected = A2 * (1 + 4 / n - 25 / (n**2))

        # Marsaglia & Marsaglia (2004) formula - matches R's DescTools
        if A2_corrected < 2:
            p_value = 1 - np.exp(-1.2337141 / A2_corrected) * (
                2.00012
                + (
                    0.247105
                    - (
                        0.0649821
                        - (
                            0.0347962
                            - (0.0116720 - 0.00168691 * A2_corrected) * A2_corrected
                        )
                        * A2_corrected
                    )
                    * A2_corrected
                )
                * A2_corrected
            )
        else:
            p_value = np.exp(
                -np.exp(
                    1.0776
                    - (
                        2.30695
                        - (
                            0.43424
                            - (
                                0.082433
                                - (0.008056 - 0.0003146 * A2_corrected) * A2_corrected
                            )
                            * A2_corrected
                        )
                        * A2_corrected
                    )
                    * A2_corrected
                )
            )
    else:
        # Parameters estimated from data: use Stephens (1986) formula
        A2_adj = A2 * (1.0 + 0.75 / n + 2.25 / (n * n))

        if A2_adj >= 0.6:
            p_value = np.exp(1.2937 - 5.709 * A2_adj + 0.0186 * A2_adj**2)
        elif A2_adj >= 0.34:
            p_value = np.exp(0.9177 - 4.279 * A2_adj - 1.38 * A2_adj**2)
        elif A2_adj >= 0.2:
            p_value = 1.0 - np.exp(-8.318 + 42.796 * A2_adj - 59.938 * A2_adj**2)
        else:
            p_value = 1.0 - np.exp(-13.436 + 101.14 * A2_adj - 223.73 * A2_adj**2)

    # Clip to valid range
    p_value = np.clip(p_value, 0.0, 1.0)

    # Print formatted output like R
    print("\n\tAnderson-Darling test of goodness-of-fit")
    print("\tNull hypothesis: Normal distribution")
    print(f"\twith parameters mean = {data_mean:.3g}, sd = {data_sd:.3g}\n")
    print(f"data:  {data.name if data.name else 'data'}")
    print(f"An = {result.statistic:.4g}, p-value = {p_value:.4g}\n")

    output = {
        "statistic": float(result.statistic),
        "critical_values": result.critical_values.tolist(),
        "significance_levels": result.significance_level.tolist(),
        "p_value": float(p_value),
    }

    return output


def chi2_test(table: pd.DataFrame) -> dict:
    """
    Perform Chi-square test of independence for a contingency table.

    Tests whether two categorical variables are independent.

    Args:
        table: Contingency table (from table() function)

    Returns:
        dict with:
            - statistic: Chi-square statistic
            - p_value: p-value
            - dof: degrees of freedom
            - expected: expected frequencies

    Example:
        ```python
        t = table(clarity, color)
        result = chi2_test(t)
        # p < 0.05 → variables are related
        # p >= 0.05 → cannot reject independence
        ```
    """
    chi2, p_value, dof, expected = stats.chi2_contingency(table)

    print("\n\tPearson's Chi-squared test\n")
    print(f"X-squared = {chi2:.4f}, df = {dof}, p-value = {p_value:.4g}\n")

    if p_value < 0.05:
        print("Zamítáme H0: proměnné JSOU závislé")
    else:
        print("Nezamítáme H0: proměnné jsou nezávislé")

    return {
        "statistic": float(chi2),
        "p_value": float(p_value),
        "dof": int(dof),
        "expected": pd.DataFrame(expected, index=table.index, columns=table.columns),
    }


def cramers_v(table: pd.DataFrame) -> float:
    """
    Calculate Cramér's V - measure of association between categorical variables.

    Cramér's V is based on chi-square statistic and measures the strength
    of association between two categorical variables.

    Args:
        table: Contingency table (from table() function)

    Returns:
        float: Cramér's V coefficient (0 to 1)

    Interpretation:
        - < 0.1: Negligible (zanedbatelný)
        - 0.1 - 0.3: Weak (slabý)
        - 0.3 - 0.5: Moderate (střední)
        - > 0.5: Strong (silný)

    Example:
        ```python
        t = table(clarity, color)
        v = cramers_v(t)
        print(f"Cramér's V = {v:.4f}")
        ```
    """
    chi2, _, _, _ = stats.chi2_contingency(table)
    n = table.values.sum()
    min_dim = min(table.shape[0] - 1, table.shape[1] - 1)

    if min_dim == 0:
        return 0.0

    v = np.sqrt(chi2 / (n * min_dim))

    print(f"\nCramér's V = {v:.4f}")
    if v < 0.1:
        print("Interpretace: Zanedbatelný vztah")
    elif v < 0.3:
        print("Interpretace: Slabý vztah")
    elif v < 0.5:
        print("Interpretace: Střední vztah")
    else:
        print("Interpretace: Silný vztah")

    return float(v)


def wilcox_test(
    x: pd.Series,
    y: Optional[pd.Series] = None,
    mu: float = 0,
    alternative: Literal["two.sided", "less", "greater"] = "two.sided",
    paired: bool = False,
    conf_level: float = 0.95,
) -> dict:
    """Perform Wilcoxon rank sum or signed rank test (like R's wilcox.test()).

    Performs one-sample Wilcoxon signed rank test or two-sample Wilcoxon rank sum test
    (Mann-Whitney U test) depending on parameters. Non-parametric alternative to t-test.

    Args:
        x (pd.Series): First sample (or only sample for one-sample test)
        y (pd.Series, optional): Second sample for two-sample test. Default: None
        mu (float, optional): Hypothesized location shift for one-sample/paired test. Default: 0
        alternative (str, optional): Alternative hypothesis. Default: "two.sided"
            - "two.sided": Location differs from mu (or two samples differ)
            - "less": Location is less than mu (or x < y)
            - "greater": Location is greater than mu (or x > y)
        paired (bool, optional): If True, perform paired test. Default: False
        conf_level (float, optional): Confidence level (not computed). Default: 0.95

    Returns:
        dict: Dictionary containing:
            - 'statistic': Test statistic (W for signed rank, U for rank sum)
            - 'p_value': p-value
            - 'method': Description of test performed

    Example:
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

    Note:
        - Non-parametric alternative to t-test
        - Does not assume normality
        - Tests median (not mean)
        - One-sample test: Wilcoxon signed rank test
        - Two-sample test: Wilcoxon rank sum test (= Mann-Whitney U test)

    R equivalent:
        wilcox.test(x, y, mu=0, alternative="two.sided", paired=FALSE)
    """
    x_clean = clean_series(x)

    # Convert alternative to scipy format
    if alternative == "two.sided":
        alt = "two-sided"
    else:
        alt = alternative

    # One-sample test
    if y is None:
        # Wilcoxon signed rank test
        # Subtract mu to test against that value
        x_shifted = x_clean - mu
        
        result = stats.wilcoxon(x_shifted, alternative=alt)

        return {
            "statistic": float(result.statistic),
            "p_value": float(result.pvalue),
            "method": "Wilcoxon signed rank test",
        }

    # Two-sample or paired test
    y_clean = clean_series(y)

    if paired:
        # Paired Wilcoxon signed rank test
        if len(x_clean) != len(y_clean):
            raise ValueError("For paired test, x and y must have the same length")

        diff = x_clean - y_clean - mu
        result = stats.wilcoxon(diff, alternative=alt)

        return {
            "statistic": float(result.statistic),
            "p_value": float(result.pvalue),
            "method": "Wilcoxon signed rank test with continuity correction",
        }

    else:
        # Two-sample Wilcoxon rank sum test (Mann-Whitney U)
        result = stats.mannwhitneyu(x_clean, y_clean, alternative=alt)

        return {
            "statistic": float(result.statistic),
            "p_value": float(result.pvalue),
            "method": "Wilcoxon rank sum test with continuity correction",
        }

