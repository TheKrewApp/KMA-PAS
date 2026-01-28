# Distribution Files

This directory contains all distribution formats for the kma-pas library.

## Available Formats

### 1. Standalone Package (Recommended for end users)
**File:** `kma-pas-standalone.zip` (132KB)

**Contains:**
- Complete library source code with enhanced docstrings
- Full API documentation (11 markdown files) - **UPDATED**
- Requirements.txt
- Installation guide

**What's New:**
- ✨ Enhanced docstrings with complete parameter descriptions
- ✨ Practical usage examples in every function
- ✨ Updated API documentation reflecting all improvements
- ✨ Better IDE autocomplete support

**Best for:**
- Users without Poetry
- Simple pip-free installation
- Including in course materials
- Offline distribution

**Installation:**
```bash
unzip kma-pas-standalone.zip
cd kma-pas-standalone
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 2. Wheel Package (Standard Python distribution)
**File:** `kma_pas-0.2.0-py3-none-any.whl` (94KB)

**Best for:**
- Standard pip installation
- Virtual environments
- CI/CD pipelines
- PyPI distribution

**Installation:**
```bash
pip install kma_pas-0.2.0-py3-none-any.whl
```

### 3. Source Distribution (For building from source)
**File:** `kma_pas-0.2.0.tar.gz` (86KB)

**Best for:**
- Building from source
- PyPI distribution
- Package maintainers

**Installation:**
```bash
pip install kma_pas-0.2.0.tar.gz
```

## Quick Comparison

| Format | Size | Includes Docs | Requires pip | Best Use Case |
|--------|------|---------------|--------------|---------------|
| Standalone ZIP | 132KB | ✓ Yes (Updated) | Only for deps | Course distribution |
| Wheel (.whl) | 94KB | ✗ No | ✓ Yes | Standard install |
| Source (.tar.gz) | 86KB | ✗ No | ✓ Yes | Building/PyPI |

## Documentation

- **Standalone ZIP**: Includes docs in `docs/` directory
- **Wheel/Source**: Docs available separately in project repository

## Which Format to Use?

- **Teaching/Course materials**: Use `kma-pas-standalone.zip`
- **Python developers**: Use `kma_pas-0.2.0-py3-none-any.whl`
- **Package maintainers**: Use `kma_pas-0.2.0.tar.gz`
- **PyPI upload**: Use both wheel and tar.gz

## Rebuilding

To rebuild all distribution formats:

```bash
# From project root
poetry build  # Creates wheel and tar.gz

# Standalone package is built manually
# See project documentation for details
```

## Version

All files are for version **0.2.0** of kma-pas.

Requires Python 3.13 or higher.
