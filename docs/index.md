# 📚 KMA-PAS Documentation

> Python statistical library for UJEP KMA PAS course - R-compatible functions

## Quick Links

- [🚀 Getting Started](getting-started.md)
- [📖 API Reference](#api-reference)
- [💡 Examples](examples/basic.md)

## API Reference

### 📥 [I/O Functions](api/kma_pas.io.md)
Load and save data files (RData, CSV, JSON)

**Functions:** `load_rdata`, `load_csv`, `load_json_df`, `save_rdata`, `save_csv`, `save_json`

---

### 📊 [Frequency Analysis](api/kma_pas.frequency.md)
Calculate frequency distributions

**Functions:** `freq_abs`, `freq_rel`, `freq_cum_abs`, `freq_cum_rel`

---

### 🔢 [Utilities](api/kma_pas.utilities.md)
Statistical functions (R-compatible)

**Stats:** `mean`, `median`, `modus`, `var`, `sd`, `IQR`, `MAD`, `coef_var`

**Distribution:** `skew`, `kurt`, `quantile`, `fivenum`, `summary`

**Transform:** `scale`, `histogram`

---

### 📋 [Table Functions](api/kma_pas.table.md)
Data manipulation utilities

**Functions:** `unique`, `table`, `prop_table`, `cbind`, `droplevels`

---

### 📈 [Graphs](api/kma_pas.graphs.md)
Plotting functions with matplotlib

**Functions:** `setup_plots`, `plot_bar`, `plot_pie`, `plot_histogram`, `plot_box`, `plot_box_grouped`, `plot_scatter`, `plot_line`, `plot_distribution`, `plot_frequency_polygon`

---

## Quick Examples

### Load Data
```python
from kma_pas.io import load_rdata

data = load_rdata("data/Kojeni.RData")
df = data["Kojeni"]
```

### Statistics
```python
from kma_pas.utilities import mean, sd, skew, kurt

print(f"Mean: {mean(df['Length'])}")
print(f"SD: {sd(df['Length'])}")
print(f"Skewness: {skew(df['Length'])}")  # DescTools compatible
print(f"Kurtosis: {kurt(df['Length'])}")  # DescTools compatible
```

### Plotting
```python
from kma_pas.graphs import setup_plots, plot_histogram, plot_box_grouped

fig, axes = setup_plots(1, 2, figsize=(12, 5))

# Histogram with pretty breaks (like R)
plot_histogram(axes[0], df['Length'], bins="pretty", title="Distribution")

# Grouped boxplot (like R's boxplot(y ~ x))
plot_box_grouped(axes[1], data=df['Length'], groups=df['Origin'])
```

### Frequency Table
```python
from kma_pas.frequency import freq_abs, freq_rel

# Absolute frequency
print(freq_abs(df['Origin']))

# Relative frequency (%)
print(freq_rel(df['Origin'], percentile=True))
```

---

## R Compatibility

| R Function | Python Equivalent | Status |
|------------|------------------|---------|
| `mean()` | `mean()` | ✅ |
| `sd()` | `sd()` | ✅ |
| `IQR()` | `IQR()` | ✅ |
| `mad()` | `MAD()` | ✅ |
| `Skew()` | `skew()` | ✅ DescTools method 3 |
| `Kurt()` | `kurt()` | ✅ DescTools method 3 |
| `hist(plot=F)` | `histogram(bins="pretty")` | ✅ |
| `boxplot(y~x)` | `plot_box_grouped()` | ✅ |

---

**Generate docs:** `poetry run pydoc-markdown`

**Run tests:** `poetry run pytest`

