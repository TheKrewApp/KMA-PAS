# Standalone Package Usage Guide

## What's in the Zipball

The `kma-pas-standalone.zip` file contains:

```
kma-pas-standalone/
├── kma_pas/              # The library source code
│   ├── __init__.py
│   ├── descriptive.py
│   ├── distributions.py
│   ├── frequency.py
│   ├── graphs.py
│   ├── internal.py
│   ├── io.py
│   ├── math.py
│   ├── table.py
│   ├── testing.py
│   └── utilities.py
├── docs/                 # Complete API documentation
│   ├── index.md
│   ├── kma_pas.descriptive.md
│   ├── kma_pas.distributions.md
│   ├── kma_pas.frequency.md
│   ├── kma_pas.graphs.md
│   ├── kma_pas.io.md
│   ├── kma_pas.math.md
│   ├── kma_pas.table.md
│   ├── kma_pas.testing.md
│   └── kma_pas.utilities.md
├── requirements.txt       # Dependencies list
├── setup.py              # Optional: for pip install
├── INSTALL_STANDALONE.md # Detailed installation instructions
└── README.md             # Library documentation
```

## Quick Start (No pip install method)

### 1. Extract and setup

```bash
unzip kma-pas-standalone.zip
cd kma-pas-standalone

python -m venv .venv
source .venv/bin/activate  # Linux/Mac
# or .venv\Scripts\activate on Windows

pip install -r requirements.txt
```

### 2. Use directly in scripts

Place your Python scripts in the `kma-pas-standalone` directory:

```python
# my_script.py (in kma-pas-standalone directory)
import kma_pas as kp

data = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(f"Mean: {kp.mean(data)}")
print(f"Median: {kp.median(data)}")
print(f"Std Dev: {kp.sd(data)}")
```

Run it:
```bash
python my_script.py
```

### 3. Use from anywhere

Add to your Python path in each script:

```python
import sys
sys.path.insert(0, '/path/to/kma-pas-standalone')
import kma_pas as kp

# Now use normally
data = kp.rnorm(100)
kp.setup_plots()
kp.plot_hist(data)
kp.show_plots()
```

## Alternative: Install with pip

If you want to install it properly:

```bash
cd kma-pas-standalone
pip install -e .
```

Then use from anywhere:

```python
import kma_pas as kp
```

## Jupyter Notebook Usage

### Install Jupyter

```bash
pip install jupyter ipykernel
```

### Start notebook

```bash
jupyter notebook
```

### In your notebook

```python
# Add to path (if not installed with pip)
import sys
sys.path.insert(0, '/path/to/kma-pas-standalone')

# Import library
import kma_pas as kp

# Use it
data = kp.rnorm(100)
print(f"Mean: {kp.mean(data):.2f}")
print(f"SD: {kp.sd(data):.2f}")

# Plot
kp.setup_plots()
kp.plot_hist(data, bins=20)
kp.show_plots()
```

## Example: Complete Workflow

```python
import sys
sys.path.insert(0, '/home/user/kma-pas-standalone')
import kma_pas as kp

# Generate random data
data = kp.rnorm(1000, mean=100, sd=15)

# Descriptive statistics
print("Descriptive Statistics:")
print(f"Mean: {kp.mean(data):.2f}")
print(f"Median: {kp.median(data):.2f}")
print(f"SD: {kp.sd(data):.2f}")
print(f"IQR: {kp.IQR(data):.2f}")

# Five number summary
print(f"\nFive number summary: {kp.fivenum(data)}")

# Test normality
result = kp.shapiro_test(data)
print(f"\nShapiro-Wilk test: p-value = {result['p_value']:.4f}")

# Visualizations
kp.setup_plots()
kp.plot_hist(data, title="Histogram of Data")
kp.plot_box(data, title="Boxplot of Data")
kp.plot_qq(data, title="Q-Q Plot")
kp.show_plots()
```

## Documentation

The package includes complete API documentation in the `docs/` directory. Open any `.md` file to learn about specific functions:

- Start with `docs/index.md` for an overview
- Check `docs/kma_pas.descriptive.md` for statistics functions
- See `docs/kma_pas.graphs.md` for plotting examples
- Browse other files for specific modules

## Distribution

To share this library with others:

1. Give them the `kma-pas-standalone.zip` file
2. They extract it
3. They follow the Quick Start above

No Poetry, no complex build tools needed!

## Comparison with Other Methods

| Method | Size | Requires Poetry | Requires Build Tools |
|--------|------|----------------|---------------------|
| Standalone Zip | 59KB | No | No |
| Wheel (.whl) | 94KB | No | Yes (pip) |
| Full Source | ~2MB | Optional | Optional |

The standalone zip is the simplest for end users who just want to use the library.
