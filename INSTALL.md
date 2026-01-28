# Installation Guide for kma-pas

This guide shows you how to install the kma-pas library using Python and venv.

## Prerequisites

- Python 3.13 or higher
- pip (comes with Python)

## Installation Options

### Option 1: Install from Built Package (Recommended)

The package has been pre-built with Poetry. You can install it directly:

#### 1. Create and activate a virtual environment

```bash
python -m venv .venv
source .venv/bin/activate  # On Linux/Mac
# or
.venv\Scripts\activate     # On Windows
```

#### 2. Install the wheel package

```bash
pip install dist/kma_pas-0.2.0-py3-none-any.whl
```

#### 3. (Optional) Install Jupyter for notebook support

```bash
pip install jupyter ipykernel
```

### Option 2: Install from Source with pip

#### 1. Create and activate a virtual environment

```bash
python -m venv .venv
source .venv/bin/activate  # On Linux/Mac
# or
.venv\Scripts\activate     # On Windows
```

#### 2. Install from requirements.txt

```bash
pip install -r requirements.txt
```

#### 3. Install the package in editable mode

```bash
pip install -e .
```

#### 4. (Optional) Install dev dependencies including Jupyter

```bash
pip install -r requirements-dev.txt
```

### Option 3: Using Poetry (For Developers)

If you have Poetry installed:

```bash
# Install all dependencies including dev tools
poetry install

# Activate the Poetry virtual environment
poetry shell

# Or run commands without activating
poetry run python your_script.py
poetry run jupyter notebook
```

## Usage

After installation, you can use the library in Python:

```python
import kma_pas as kp

# Load data
data = kp.load_rdata("path/to/data.rda")

# Calculate statistics
mean_val = kp.mean(data)
median_val = kp.median(data)

# Create visualizations
kp.setup_plots()
kp.plot_hist(data)
kp.show_plots()
```

## Using with Jupyter Notebook

If you installed Jupyter:

```bash
jupyter notebook
```

Then in your notebook:

```python
import kma_pas as kp
```

## Verifying Installation

```bash
python -c "import kma_pas; print(kma_pas.__version__)"
```

## Building the Package (For Maintainers)

To rebuild the package from source:

```bash
poetry build
```

This creates both a wheel and source distribution in the `dist/` directory.

## Deactivating the Environment

When you're done working:

```bash
deactivate  # For venv
# or
exit       # For Poetry shell
```
