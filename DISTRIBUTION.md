# Distribution Guide for kma-pas

This document explains how to distribute the kma-pas library.

## Built Packages

The library has been built using Poetry and is available in the `dist/` directory:

- **Wheel**: `dist/kma_pas-0.2.0-py3-none-any.whl` (recommended for installation)
- **Source Distribution**: `dist/kma_pas-0.2.0.tar.gz` (for building from source)

## Quick Start for Users

Share these files with users:
1. `dist/kma_pas-0.2.0-py3-none-any.whl` - The built package
2. `INSTALL.md` - Installation instructions
3. `requirements.txt` - If they want to install dependencies separately

Users can install with:
```bash
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
pip install kma_pas-0.2.0-py3-none-any.whl
```

## Rebuilding the Package

When you make changes to the code:

```bash
poetry build
```

This will regenerate both the wheel and source distribution in `dist/`.

## Publishing to PyPI (Future)

When ready to publish to PyPI:

```bash
# Test on Test PyPI first
poetry publish --build --repository testpypi

# Then publish to PyPI
poetry publish --build
```

## Files for Distribution

### Minimum Distribution Package
- `dist/kma_pas-0.2.0-py3-none-any.whl`
- `INSTALL.md`
- `README.md`

### Full Source Distribution
- `src/kma_pas/` - All source code
- `requirements.txt` - Runtime dependencies
- `requirements-dev.txt` - Development dependencies
- `pyproject.toml` - Project configuration
- `setup.py` - Setuptools compatibility
- `INSTALL.md` - Installation guide
- `README.md` - Project documentation

## Version Management

Version is defined in:
- `pyproject.toml` - Line 3: `version = "0.2.0"`
- `src/kma_pas/__init__.py` - Line 1: `__version__ = "1.0.0"`

Note: These should be synchronized. Current mismatch should be resolved.

## Requirements

The library requires Python 3.13 or higher due to dependencies:
- numpy >=2.3.5,<3.0.0
- pandas >=2.3.3,<3.0.0
- scipy >=1.16.3,<2.0.0
- statsmodels >=0.14.6,<0.15.0
- rdata >=1.0.0,<2.0.0
- matplotlib >=3.10.8,<4.0.0
- pyreadr >=0.5.4,<0.6.0
