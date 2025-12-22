# Getting Started

## Installation

### From Source

```bash
git clone https://github.com/yourusername/KMA-PAS.git
cd KMA-PAS
poetry install
```

### Using Poetry (Recommended)

```bash
poetry add kma-pas
```

### Using pip

```bash
pip install kma-pas
```

## Quick Start

### Loading Data

```python
from kma_pas.io import load_rdata, load_csv

# Load RData file (like R)
data = load_rdata("data/Kojeni.RData")
df = data["Kojeni"]

# Or load CSV
df = load_csv("data/mydata.csv")
```

### Basic Statistics

```python
from kma_pas.utilities import mean, median, sd, var, IQR

# Calculate basic stats
print(f"Mean: {mean(df['Length'])}")
print(f"Median: {median(df['Length'])}")
print(f"SD: {sd(df['Length'])}")
print(f"Variance: {var(df['Length'])}")
print(f"IQR: {IQR(df['Length'])}")
```

### Frequency Analysis

```python
from kma_pas.frequency import freq_abs, freq_rel, freq_cum_abs

# Absolute frequency
print(freq_abs(df['Origin']))

# Relative frequency (percentages)
print(freq_rel(df['Origin'], percentile=True))

# Cumulative frequency
print(freq_cum_abs(df['Type']))
```

### Distribution Measures

```python
from kma_pas.utilities import skew, kurt, MAD

# Skewness (default: method 3, DescTools compatible)
print(f"Skewness: {skew(df['Length'])}")

# Kurtosis (default: method 3, DescTools compatible)
print(f"Kurtosis: {kurt(df['Length'])}")

# Median Absolute Deviation (R's mad() compatible)
print(f"MAD: {MAD(df['Length'])}")
```

### Creating Plots

```python
from kma_pas.graphs import (
    setup_plots, 
    plot_histogram, 
    plot_box,
    plot_box_grouped,
    show_plots
)

# Setup 2x2 grid of plots
fig, axes = setup_plots(nrows=2, ncols=2, figsize=(12, 10))

# Histogram with pretty breaks (like R)
plot_histogram(
    axes[0][0], 
    df['Length'], 
    bins="pretty",
    title="Length Distribution",
    color="lightblue"
)

# Box plot
plot_box(
    axes[0][1],
    df['Length'],
    title="Length Box Plot",
    facecolor="lightgreen"
)

# Grouped box plot (like R's boxplot(y ~ x))
plot_box_grouped(
    axes[1][0],
    data=df['Length'],
    groups=df['Origin'],
    title="Length by Origin",
    ylabel="Length (inches)",
    facecolors=["blue", "red"]
)

show_plots()
```

### Histogram Data

```python
from kma_pas.utilities import histogram

# Get histogram data with pretty breaks (like R's hist(plot=FALSE))
counts, bin_edges = histogram(df['Length'], bins="pretty")

print("Bin edges:", bin_edges)
print("Counts:", counts)

# Create interval labels
intervals = [f"({bin_edges[i]},{bin_edges[i+1]}]" 
             for i in range(len(bin_edges)-1)]
```

### Standardization

```python
from kma_pas.utilities import scale

# Z-score standardization (like R's scale())
scaled_data, center, scale_val = scale(df['Length'])

print(f"Scaled data mean: {scaled_data.mean():.10f}")  # ~0
print(f"Scaled data std: {scaled_data.std():.10f}")    # ~1
print(f"Original mean (center): {center}")
print(f"Original std (scale): {scale_val}")
```

## R Compatibility

KMA-PAS is designed to match R's statistical functions:

| R Function | KMA-PAS Function | Notes |
|------------|------------------|-------|
| `mean()` | `mean()` | ✅ Identical |
| `median()` | `median()` | ✅ Identical |
| `sd()` | `sd()` | ✅ Identical (sample SD) |
| `var()` | `var()` | ✅ Identical (sample variance) |
| `IQR()` | `IQR()` | ✅ Identical |
| `mad()` | `MAD()` | ✅ Identical (with constant=1.4826) |
| `quantile()` | `quantile()` | ✅ Identical |
| `scale()` | `scale()` | ✅ Returns (data, center, scale) |
| `Skew()` | `skew()` | ✅ DescTools method 3 (default) |
| `Kurt()` | `kurt()` | ✅ DescTools method 3 (default) |
| `hist(plot=F)` | `histogram()` | ✅ With `bins="pretty"` |
| `boxplot(y~x)` | `plot_box_grouped()` | ✅ Grouped box plots |

## Next Steps

- Explore the [API Reference](api/overview.md)
- Check out [Examples](examples/basic.md)
- Read the [Contributing Guide](CONTRIBUTING.md)
