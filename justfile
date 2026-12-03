# List available recipes
default:
    @just --list

# Install dependencies (incl. dev tools) via Poetry
install:
    poetry install

# Start JupyterLab in the lessons folder
start: install
    poetry run jupyter lab lessons

# Start JupyterLab without reinstalling dependencies
lab:
    poetry run jupyter lab lessons

# Run the test suite
test *args:
    poetry run pytest src/kma_pas/tests {{args}}

# Lint with ruff
lint:
    poetry run ruff check src

# Format with black
fmt:
    poetry run black src examples

# Regenerate the markdown docs
docs:
    poetry run python pydoc-generation.py
