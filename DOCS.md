# KMA-PAS Package Documentation

**Version:** 0.2.0

> [!WARNING]
> This is a work-in-progress package. Features and APIs may change in future releases. Do not rely on this documentation for API correctness.

## Overview

`kma_pas` is a Python library designed for exam preparation for the UJEP KMA PAS (Statistics) course. It provides convenient utilities for statistical analysis, data visualization, and data I/O operations, with an API inspired by R programming patterns.

## Installation

The package requires Python 3.13+ and uses Poetry for dependency management.

```bash
poetry install
```

For development environment:

```bash
poetry shell
```

Testing can be run with:

```bash
poetry run pytest
```

---

## Dependencies

- **numpy** (>=2.3.5, <3.0.0)
- **pandas** (>=2.3.3, <3.0.0)
- **scipy** (>=1.16.3, <2.0.0)
- **statsmodels** (>=0.14.6, <0.15.0)
- **rdata** (>=1.0.0, <2.0.0)
- **matplotlib** (>=3.10.8, <4.0.0)
- **pyreadr** (>=0.5.4, <0.6.0)

---

## Development

### Development Dependencies

- **black** (^25.12.0) - Code formatter
- **ruff** (^0.14.10) - Linter
- **mypy** (^1.19.1) - Type checker
- **types-setuptools** (^80.9.0.20250822) - Type stubs for setuptools
- **pytest** (^9.0.2) - Testing framework
- **pydoc-markdown** (^4.8.2) - Documentation generator

### Running Tests

```bash
poetry run pytest
```

### Code Formatting

```bash
poetry run black src/
```

### Linting

```bash
poetry run ruff check src/
```

---

## Authors

- [Martin Kopecký](https://gitlab.com/kopytkg)
- [Matěj Bureš](https://github.com/BuwikSan)

## License

Project is licensed under the [GPL-3.0 License](LICENSE).

---

## Notes

- The package is specifically designed for the UJEP KMA PAS statistics course
- API design is inspired by R programming patterns to ease transition for R users
- All plotting functions automatically handle NaN values
- Character encoding defaults to UTF-8 for all I/O operations

# API Documentation

::include{file=docs/api.md}
