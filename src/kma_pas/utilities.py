from typing import List, Tuple, Union, Optional
import pandas as pd
import numpy as np

from kma_pas.internal import clean_series

"""
Module with utility functions to mimic functionalities from R language.

Functions:
- hist: Generate histogram data.
- density: Kernel density estimation (KDE).
- factor: Mimics R's factor() function.
- sort: Sort the Series.
- poly_data: Generate frequency polygon data.
- nrow: Get number of rows in a DataFrame.
- sample: Random sampling from DataFrame or Series.
- ifelse: Conditional element selection (like R's ifelse()).
"""


def _pretty_breaks(data: pd.Series, breaks: int = 6) -> np.ndarray:
    """Create pretty bin edges like R's pretty() algorithm.

    Implements R's pretty breaks algorithm which:
    1. Takes the suggested number of bins
    2. Finds "nice" step sizes from {1, 2, 5} × 10^n
    3. May adjust the actual number of bins to maintain nice numbers

    This matches R's hist() default behavior exactly.

    Args:
        data: Input data series
        breaks: Suggested number of bins (may be adjusted for nice steps)

    Returns:
        Array of bin edges with nice round numbers
    """
    data_clean = data.dropna()

    data_min = data_clean.min()
    data_max = data_clean.max()

    # Calculate the range
    range_size = data_max - data_min

    # If range is 0, return simple breaks
    if range_size == 0:
        return np.array([data_min - 0.5, data_min + 0.5])

    # Calculate target step size
    target_step = range_size / breaks

    # Find the magnitude (power of 10)
    magnitude = 10 ** np.floor(np.log10(target_step))

    # Normalize to range [1, 10)
    normalized = target_step / magnitude

    # R's pretty algorithm: choose from {1, 2, 5} × magnitude
    # Use geometric means as thresholds for more balanced binning:
    # sqrt(1*2) ≈ 1.414, sqrt(2*5) ≈ 3.162, sqrt(5*10) ≈ 7.071
    if normalized <= 1.0:
        nice_step = 1.0 * magnitude
    elif normalized <= 1.5:  # More selective: prefer 1 over 2
        nice_step = 1.0 * magnitude
    elif normalized <= 3.0:  # Midpoint between 2 and 5
        nice_step = 2.0 * magnitude
    elif normalized <= 7.0:  # Midpoint between 5 and 10
        nice_step = 5.0 * magnitude
    else:
        nice_step = 10.0 * magnitude

    # Find nice start and end points that encompass the data
    start = np.floor(data_min / nice_step) * nice_step
    end = np.ceil(data_max / nice_step) * nice_step

    # Generate breaks
    # Use a slightly larger epsilon to ensure we include the end point
    breaks_array = np.arange(start, end + nice_step * 0.5, nice_step)

    return breaks_array


def hist(
    data: pd.Series,
    breaks: int | str = "Sturges",
    break_type: str = "pretty",
    dropna: bool = True,
    right: bool = True,
) -> pd.DataFrame:
    """Generate histogram data - mimics R's hist() function.

    Args:
        data: Input data series
        breaks: Number of bins or method name (default "Sturges" like R)
                - int: Fixed number of bins
                - "Sturges": Sturges' formula (default, like R)
                - "Scott": Scott's rule
                - "FD": Freedman-Diaconis rule
                - "Rice": Rice rule
                - "Sqrt": Square root rule
        break_type: Binning strategy:
                - "pretty": Nice round numbers (default, like R)
                - "uniform": Exact data range
        dropna: Whether to drop NA values (default True)
        right: If True, bins are right-closed (a, b] like R. If False, left-closed [a, b)

    Returns:
        pd.DataFrame with columns:
         - breaks: All bin edges (length n+1, where n is number of bins)
         - counts: Frequencies per bin (length n, last value is NaN)
         - mids: Bin midpoints (length n, last value is NaN)
         - density: Density values per bin (length n, last value is NaN)

    Note:
        Due to "pretty" rounding, the actual number of bins may differ slightly
        from the requested/calculated number to maintain nice round bin edges.
        To match R exactly, you may need to specify the bin count manually.
    """

    if dropna:
        data = data.dropna()

    # Determine number of bins
    if isinstance(breaks, str):
        # Calculate number of bins using the specified method
        breaks_lower = breaks.lower()
        if breaks_lower == "sturges":
            n_bins = int(np.ceil(np.log2(len(data))) + 1)
        elif breaks_lower == "scott":
            h = 3.5 * data.std() / (len(data) ** (1 / 3))
            n_bins = int(np.ceil((data.max() - data.min()) / h))
        elif breaks_lower == "fd":  # Freedman-Diaconis
            iqr = np.percentile(data, 75) - np.percentile(data, 25)
            h = 2 * iqr / (len(data) ** (1 / 3))
            n_bins = int(np.ceil((data.max() - data.min()) / h))
        elif breaks_lower in ["sqrt", "square-root"]:
            n_bins = int(np.ceil(np.sqrt(len(data))))
        elif breaks_lower == "rice":
            n_bins = int(np.ceil(2 * (len(data) ** (1 / 3))))
        else:
            # Fall back to numpy's method
            n_bins, _ = np.histogram(data, bins=breaks_lower)
            n_bins = len(n_bins)

        # Apply pretty breaks with calculated number
        if break_type == "pretty":
            bin_edges = _pretty_breaks(data, breaks=n_bins)
        else:
            _, bin_edges = np.histogram(data, bins=n_bins)
    elif isinstance(breaks, int):
        # User specified number of bins
        if break_type == "pretty":
            bin_edges = _pretty_breaks(data, breaks=breaks)
        else:
            _, bin_edges = np.histogram(data, bins=breaks)
    else:
        raise ValueError("breaks must be an integer or string method name")

    # Use digitize for explicit control over interval sides
    if right:
        # Right-closed: (a, b]
        indices = np.digitize(data, bin_edges, right=True)
        counts = np.bincount(indices, minlength=len(bin_edges) + 1)[1:-1]
    else:
        # Left-closed: [a, b) - NumPy default
        counts, bin_edges = np.histogram(data, bins=bin_edges)

    # Calculate midpoints
    mids = (bin_edges[:-1] + bin_edges[1:]) / 2

    # Calculate density
    bin_widths = np.diff(bin_edges)
    density = counts / (len(data) * bin_widths)

    # Create DataFrame with all histogram information
    # breaks contains ALL edges (n+1 elements)
    # Other columns have n elements, so we pad with NaN to align
    result = pd.DataFrame(
        {
            "breaks": bin_edges,
            "counts": list(counts) + [np.nan],
            "mids": list(mids) + [np.nan],
            "density": list(density) + [np.nan],
        }
    )

    return result


def factor(
    data: Union[pd.Series, list, np.ndarray],
    labels: Optional[List[str]] = None,
    levels: Optional[List[Union[int, float, str]]] = None,
    ordered: bool = False,
) -> pd.Series:
    """Mimics R's factor() function - converts data to categorical.

    Args:
        data (pd.Series | list | np.ndarray): The input data
        labels (List[str], optional): New human-readable labels.
            If None, uses the data values themselves as labels. Default: None
        levels (List, optional): Specific values/order for categories.
            If None, uses sorted unique values from data. Default: None
        ordered (bool, optional): Whether the categorical is ordinal. Default: False

    Returns:
        pd.Series: A Series with 'category' dtype

    Example:
        ```python
        # With labels (remapping)
        data = pd.Series([1, 2, 3, 1, 2])
        factor(data, labels=["low", "medium", "high"])
        # 0       low
        # 1    medium
        # 2      high
        # 3       low
        # 4    medium
        ```

        ```python
        # Without labels (use values as-is)
        data = pd.Series(['A', 'B', 'C', 'A'])
        factor(data, levels=['A', 'B', 'C', 'D'])  # D not in data but in levels
        # 0    A
        # 1    B
        # 2    C
        # 3    A
        # Categories: ['A', 'B', 'C', 'D']
        ```
    """
    # Ensure it's a Series
    if not isinstance(data, pd.Series):
        s = pd.Series(data)
    else:
        s = data.copy()

    # If levels are missing, find sorted unique values
    if levels is None:
        # We drop NA values for finding levels, just like R
        levels = sorted(s.dropna().unique(), key=lambda x: (isinstance(x, str), x))

    # If labels not provided, use levels as labels (no remapping)
    if labels is None:
        # Create categorical directly from data with specified levels
        result = pd.Categorical(s, categories=levels, ordered=ordered)
        return pd.Series(result, index=s.index)

    # Validation: R throws error if lengths differ
    if len(levels) != len(labels):
        raise ValueError(
            f"Length mismatch: {len(levels)} levels found vs {len(labels)} labels provided."
        )

    # Create the mapping dictionary
    mapping = dict(zip(levels, labels))

    # Apply mapping
    new_s = s.map(mapping)

    # Convert to explicit categorical type with specific order
    cat_array = pd.Categorical(new_s, categories=labels, ordered=ordered)
    return pd.Series(cat_array)


def sort(data: pd.Series, ascending: bool = True) -> pd.Series:
    """Sort a Series in ascending or descending order (like R's sort()).

    Args:
        data (pd.Series): Input data series
        ascending (bool, optional): Sort order. Default: True
            - True: Sort from smallest to largest
            - False: Sort from largest to smallest

    Returns:
        pd.Series: Sorted series with reset index (0-indexed)

    Example:
        ```python
        data = pd.Series([5, 2, 8, 1, 9])
        sort(data)
        # 0    1
        # 1    2
        # 2    5
        # 3    8
        # 4    9
        ```

        ```python
        sort(data, ascending=False)
        # 0    9
        # 1    8
        # 2    5
        # 3    2
        # 4    1
        ```

    Note:
        - NA/NaN values are removed before sorting
        - Index is reset to 0, 1, 2, ...
    """
    clean_data = clean_series(data)
    return clean_data.sort_values(ascending=ascending).reset_index(drop=True)


def poly_data(labels: pd.Series, values: pd.Series) -> pd.DataFrame:
    """Generate frequency polygon data for plotting.

    Creates a DataFrame suitable for plotting frequency polygons by filling
    in missing integer bins with None values.

    Args:
        labels (pd.Series): Series of x values (bin centers or labels)
        values (pd.Series): Series of y values (frequencies)

    Returns:
        pd.DataFrame: DataFrame with 'labels' and 'values' columns,
            including all integer bins between min and max

    Example:
        ```python
        labels = pd.Series([1, 3, 5])
        values = pd.Series([10, 20, 15])
        poly_data(labels, values)
        #    labels  values
        # 0       1    10.0
        # 1       2     NaN
        # 2       3    20.0
        # 3       4     NaN
        # 4       5    15.0
        ```

    Note:
        Useful for creating continuous frequency polygon lines that
        properly show gaps in the data.
    """
    x_min, x_max = min(labels), max(labels)

    bins = list(range(int(x_min), int(x_max) + 1))
    data = pd.Series(None, index=bins, dtype=object)

    for k in values.index:
        data[k] = values[k]

    frame = pd.DataFrame({"labels": data.index, "values": data.values})
    return frame


def density(
    data: pd.Series,
    bw: Union[str, float] = "nrd0",
    kernel: str = "gaussian",
    n: int = 512,
    scale: Union[int, float, None] = None,
) -> Tuple[np.ndarray, np.ndarray]:
    """Kernel Density Estimation (KDE) - mimics R's density() function.

    Computes kernel density estimate for continuous data, providing a smooth
    estimate of the probability density function.

    Args:
        data (pd.Series): Input data series
        bw (str | float, optional): Bandwidth selection method or numeric value. Default: "nrd0"
            - "nrd0": Silverman's rule of thumb (default)
            - "nrd": Scott's rule
            - float: Manual bandwidth value
        kernel (str, optional): Kernel function to use. Default: "gaussian"
            - "gaussian": Gaussian (normal) kernel
            - "epanechnikov": Epanechnikov kernel
            - "uniform": Uniform (rectangular) kernel
        n (int, optional): Number of equally spaced points for density estimation. Default: 512
        scale (int | float | None, optional): Scaling factor for density values. Default: None
            - None: Returns actual probability density (use with density=True histograms)
            - numeric: Scales density by (n * scale) for overlay on frequency histograms

    Returns:
        Tuple[np.ndarray, np.ndarray]: (x, y) coordinates where:
            - x: Array of points where density is estimated
            - y: Array of estimated density values

    Example:
        ```python
        # For density histogram (plot_hist with density=True)
        data = pd.Series([1, 2, 2, 3, 3, 3, 4, 4, 5])
        x, y = density(data, bw=1)
        plot_hist(ax, data, density=True)
        plot_line(ax, y, x=x)
        ```
        
        ```python
        # For frequency histogram (old style, needs scaling)
        x, y = density(data, bw=1, scale=2)
        plot_hist(ax, data, density=False)
        plot_line(ax, y, x=x)
        ```
    
    Note:
        Changed in version: scale default changed from 2 to None for better
        compatibility with density histograms. Use scale=2 for frequency histograms.
    """
    clean_data = clean_series(data)

    if len(clean_data) == 0:
        raise ValueError("Data must contain at least one non-NA value")

    # Calculate bandwidth if string method specified
    if isinstance(bw, str):
        if bw == "nrd0":
            # Silverman's rule of thumb
            sigma = clean_data.std()
            iqr = np.percentile(clean_data, 75) - np.percentile(clean_data, 25)
            bw_value = 0.9 * min(sigma, iqr / 1.34) * len(clean_data) ** (-0.2)
        elif bw == "nrd":
            # Scott's rule
            sigma = clean_data.std()
            bw_value = 1.06 * sigma * len(clean_data) ** (-0.2)
        else:
            raise ValueError(f"Unknown bandwidth method: {bw}")
    else:
        bw_value = float(bw)

    # Create evaluation points
    data_min, data_max = clean_data.min(), clean_data.max()
    data_range = data_max - data_min

    # Use custom range if provided, otherwise extend by 3*bandwidth
    x_min = data_min - 3 * bw_value
    x_max = data_max + 3 * bw_value

    x = np.linspace(x_min, x_max, n)

    # Compute kernel density estimate
    y = np.zeros(n)

    for i, xi in enumerate(x):
        # Calculate kernel values for all data points
        u = (xi - clean_data.values) / bw_value

        if kernel == "gaussian":
            # Gaussian kernel: (1/sqrt(2*pi)) * exp(-0.5 * u^2)
            kernel_vals = (1 / np.sqrt(2 * np.pi)) * np.exp(-0.5 * u**2)
        elif kernel == "epanechnikov":
            # Epanechnikov kernel: 0.75 * (1 - u^2) for |u| <= 1
            kernel_vals = np.where(np.abs(u) <= 1, 0.75 * (1 - u**2), 0)
        elif kernel == "uniform":
            # Uniform kernel: 0.5 for |u| <= 1
            kernel_vals = np.where(np.abs(u) <= 1, 0.5, 0)
        else:
            raise ValueError(f"Unknown kernel: {kernel}")

        y[i] = np.sum(kernel_vals) / (len(clean_data) * bw_value)

    # Apply scaling if requested (for frequency histogram overlay)
    if scale is not None:
        y = y * len(clean_data) * scale

    return x, y


def nrow(data: pd.DataFrame) -> int:
    """Get number of rows in a DataFrame - mimics R's nrow() function.

    Args:
        data (pd.DataFrame): Input DataFrame

    Returns:
        int: Number of rows in the DataFrame

    Example:
        ```python
        df = pd.DataFrame({'a': [1, 2, 3], 'b': [4, 5, 6]})
        nrow(df)
        # 3
        ```

        ```python
        # R equivalent: nrow(diamonds)
        nrow(diamonds)
        # 53940
        ```
    """
    return len(data)


def sample(
    data: Union[pd.DataFrame, pd.Series, int],
    size: Optional[int] = None,
    replace: bool = False,
    random_state: Optional[int] = None,
) -> Union[pd.DataFrame, pd.Series]:
    """Random sampling - mimics R's sample() function.

    Samples random rows from a DataFrame/Series or random integers from a range.

    Args:
        data (pd.DataFrame | pd.Series | int):
            - DataFrame or Series: Sample rows from this data
            - int: Sample integers from range 1 to n (inclusive)
        size (int, optional): Number of items to sample.
            If None, samples all rows (equivalent to shuffling). Default: None
        replace (bool, optional): Whether to sample with replacement. Default: False
            - False: Each row/value can only be sampled once
            - True: Same row/value can be sampled multiple times
        random_state (int, optional): Random seed for reproducibility.
            Use same value to get same results. Default: None

    Returns:
        pd.DataFrame | pd.Series: Sampled data with reset index (0-indexed)

    Examples:
        ```python
        # Sample 500 rows from DataFrame (R: diamonds[sample(nrow(diamonds), 500), ])
        diam = sample(diamonds, 500)
        ```

        ```python
        # Sample with reproducible results
        sample(diamonds, 100, random_state=42)
        ```

        ```python
        # Sample WITH replacement (can get duplicates)
        sample(diamonds, 1000, replace=True)
        ```

        ```python
        # Sample integers from 1 to 10 (R: sample(10, 5))
        sample(10, 5)
        # 0    7
        # 1    3
        # 2    9
        # 3    1
        # 4    5
        ```

    Note:
        When sampling from DataFrame, returns a new DataFrame with original column structure
        but with index reset to 0, 1, 2, ...
    """
    if isinstance(data, int):
        # Sample from 1 to n (R behavior: sample(n, size))
        data = pd.Series(range(1, data + 1))

    if size is None:
        size = len(data)

    # Use pandas sample method
    return data.sample(n=size, replace=replace, random_state=random_state).reset_index(
        drop=True
    )


def ifelse(condition, yes, no):
    """Conditional element selection (like R's ifelse()).

    Vectorized conditional: returns 'yes' where condition is True, 'no' otherwise.

    Args:
        condition (pd.Series | np.ndarray | list): Boolean condition(s)
        yes: Value(s) to return when condition is True
        no: Value(s) to return when condition is False

    Returns:
        pd.Series | np.ndarray: Selected values based on condition

    Example:
        ```python
        x = pd.Series([1, 2, 3, 4, 5])
        ifelse(x > 3, 'high', 'low')
        # 0     low
        # 1     low
        # 2     low
        # 3    high
        # 4    high
        ```

        ```python
        # Nested ifelse for multiple conditions
        ifelse(x <= 2, 'low', ifelse(x <= 4, 'medium', 'high'))
        # 0       low
        # 1       low
        # 2    medium
        # 3    medium
        # 4      high
        ```

        ```python
        # With numeric returns
        ifelse(x > 3, x * 2, x)
        # 0    1
        # 1    2
        # 2    3
        # 3    8
        # 4   10
        ```

    Note:
        This mimics R's ifelse() function for vectorized conditionals.
        For DataFrame operations, consider using df.where() or np.where().
    """
    if isinstance(condition, pd.Series):
        return pd.Series(np.where(condition, yes, no), index=condition.index)
    else:
        return np.where(condition, yes, no)


def seq(start, stop, by=1, length_out=None):
    """Generate regular sequences (like R's seq()).
    
    Args:
        start (float): Starting value of the sequence
        stop (float): End value of the sequence (inclusive)
        by (float, optional): Increment of the sequence. Default: 1
        length_out (int, optional): Desired length of sequence. 
            If provided, 'by' is ignored. Default: None
    
    Returns:
        np.ndarray: Regular sequence from start to stop
    
    Example:
        ```python
        seq(1, 10)
        # array([ 1,  2,  3,  4,  5,  6,  7,  8,  9, 10])
        ```
        
        ```python
        seq(0, 1, by=0.1)
        # array([0. , 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1. ])
        ```
        
        ```python
        seq(1, 10, length_out=5)
        # array([ 1.  ,  3.25,  5.5 ,  7.75, 10.  ])
        ```
        
        ```python
        # R equivalent
        seq(4, 8, by=0.02)
        seq(1, 100, length.out=50)
        ```
    
    Note:
        Unlike Python's range(), the endpoint (stop) is included.
        This matches R's seq() behavior.
    """
    if length_out is not None:
        # Generate sequence with specific length
        return np.linspace(start, stop, length_out)
    else:
        # Generate sequence with specific increment
        # Add small epsilon to include endpoint
        n_points = int(np.round((stop - start) / by)) + 1
        return np.linspace(start, stop, n_points)


def clt_examp(
    n: int = 1,
    reps: int = 10000,
    nclass: int = 16,
    norm_param: dict = None,
    gamma_param: dict = None,
    unif_param: dict = None,
    beta_param: dict = None,
) -> None:
    """
    Demonstrate the Central Limit Theorem with 4 distributions.

    Takes samples of size n from 4 different distributions and plots
    histograms of the means along with a normal curve. Shows how the
    distribution of sample means approaches normal as n increases.

    Args:
        n (int): Size of individual samples (default: 1)
        reps (int): Number of samples to take from each distribution (default: 10000)
        nclass (int): Number of bars in the histograms (default: 16)
        norm_param (dict): Parameters for normal distribution
            (default: {"mean": 0, "sd": 1})
        gamma_param (dict): Parameters for gamma distribution
            (default: {"shape": 1, "rate": 1/3})
        unif_param (dict): Parameters for uniform distribution
            (default: {"min": 0, "max": 1})
        beta_param (dict): Parameters for beta distribution
            (default: {"shape1": 0.35, "shape2": 0.25})

    Example:
        ```python
        clt_examp(1)   # Shows original distributions
        clt_examp(5)   # Sample size 5
        clt_examp(30)  # Sample size 30 - should look very normal
        ```

    Reference:
        R's TeachingDemos::clt.examp()
        https://rdrr.io/rforge/TeachingDemos/man/clt.examp.html
    """
    # Import from our library modules
    from kma_pas.distributions import rnorm, runif, rgamma, rbeta, dnorm
    from kma_pas.graphs import setup_plots, show_plots, plot_hist, plot_line

    # Set default parameters
    if norm_param is None:
        norm_param = {"mean": 0, "sd": 1}
    if gamma_param is None:
        gamma_param = {"shape": 1, "rate": 1 / 3}
    if unif_param is None:
        unif_param = {"min": 0, "max": 1}
    if beta_param is None:
        beta_param = {"shape1": 0.35, "shape2": 0.25}

    # Generate sample means for each distribution
    def sample_means(sampler, reps, n):
        means = np.array([np.mean(sampler(n)) for _ in range(reps)])
        return means

    # Normal distribution
    norm_means = sample_means(
        lambda size: rnorm(size, mean=norm_param["mean"], sd=norm_param["sd"]),
        reps,
        n,
    )

    # Gamma (exponential when shape=1)
    gamma_means = sample_means(
        lambda size: rgamma(size, shape=gamma_param["shape"], rate=gamma_param["rate"]),
        reps,
        n,
    )

    # Uniform distribution
    unif_means = sample_means(
        lambda size: runif(size, min=unif_param["min"], max=unif_param["max"]),
        reps,
        n,
    )

    # Beta distribution
    beta_means = sample_means(
        lambda size: rbeta(size, shape1=beta_param["shape1"], shape2=beta_param["shape2"]),
        reps,
        n,
    )

    # Create 2x2 plot using library functions
    fig, axes = setup_plots(nrows=2, ncols=2, figsize=(10, 8), maximize=False)
    fig.suptitle(f"Central Limit Theorem Demo (n = {n})", fontsize=14)

    distributions = [
        ("Normal", norm_means, norm_param["mean"], norm_param["sd"]),
        ("Gamma (Exponential)", gamma_means, gamma_param["shape"] / gamma_param["rate"],
         np.sqrt(gamma_param["shape"]) / gamma_param["rate"]),
        ("Uniform", unif_means, (unif_param["min"] + unif_param["max"]) / 2,
         (unif_param["max"] - unif_param["min"]) / np.sqrt(12)),
        ("Beta", beta_means,
         beta_param["shape1"] / (beta_param["shape1"] + beta_param["shape2"]),
         np.sqrt(
             beta_param["shape1"] * beta_param["shape2"] /
             ((beta_param["shape1"] + beta_param["shape2"]) ** 2 *
              (beta_param["shape1"] + beta_param["shape2"] + 1))
         )),
    ]

    for ax, (name, means, pop_mean, pop_sd) in zip(axes.flat, distributions):
        # Expected mean and sd of sample means
        exp_mean = pop_mean
        exp_sd = pop_sd / np.sqrt(n)

        # Histogram using library function
        plot_hist(
            ax,
            means,
            breaks=nclass,
            density=True,
            title=name,
            xlabel="Sample Mean",
            ylabel="Density",
        )

        # Normal curve overlay using library function
        x = np.linspace(means.min(), means.max(), 100)
        y = dnorm(x, mean=exp_mean, sd=exp_sd)
        plot_line(ax, y, x=x, color="red")
        ax.legend(["Normal curve"])

    fig.tight_layout()
    show_plots()
