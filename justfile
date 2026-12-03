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

pex_args := ". jupyterlab ipykernel -D packaging -m kma_pas_app --venv --venv-site-packages-copies --scie eager"

# Build an offline bundle for this machine: one binary (Python + libraries + JupyterLab) plus lessons/ and data/ beside it
bundle:
    rm -rf release/kma-pas
    mkdir -p release/kma-pas
    uvx pex {{pex_args}} --python "$(command -v python)" -o release/kma-pas/kma-pas
    cp -r lessons data release/kma-pas/
    find release/kma-pas -name .ipynb_checkpoints -prune -exec rm -rf {} +
    tar -czf release/kma-pas-{{os()}}-{{arch()}}.tar.gz -C release kma-pas
    @echo "Built release/kma-pas-{{os()}}-{{arch()}}.tar.gz"

# Cross-build the offline bundle for Windows x86-64 (kma-pas.exe + lessons/ + data/, zipped).
# Uses science instead of pex: pex needs symlinks on first run, which normal Windows users can't create.
bundle-windows:
    rm -rf release/kma-pas-windows release/kma-pas-windows-x86_64.zip
    mkdir -p release/kma-pas-windows/build release/kma-pas-windows/kma-pas
    uv build -q --wheel -o release/kma-pas-windows/build/wheel .
    uv pip install -q --target release/kma-pas-windows/build/site \
        --python-platform x86_64-pc-windows-msvc --python-version 3.13 --only-binary :all: \
        release/kma-pas-windows/build/wheel/*.whl jupyterlab ipykernel
    # galata is JupyterLab's UI-test helper; its paths are long enough to hit Windows' 260-char limit
    rm -rf release/kma-pas-windows/build/site/jupyterlab/galata
    cp -r packaging/kma_pas_app release/kma-pas-windows/build/site/
    tar -czf release/kma-pas-windows/build/site.tar.gz -C release/kma-pas-windows/build/site .
    uvx insta-science lift --file site.tar.gz=release/kma-pas-windows/build/site.tar.gz \
        build --dest-dir release/kma-pas-windows/build packaging/windows.toml
    mv release/kma-pas-windows/build/kma-pas-windows-x86_64.exe release/kma-pas-windows/kma-pas/kma-pas.exe
    cp -r lessons data release/kma-pas-windows/kma-pas/
    find release/kma-pas-windows/kma-pas -name .ipynb_checkpoints -prune -exec rm -rf {} +
    cd release/kma-pas-windows && python -m zipfile -c ../kma-pas-windows-x86_64.zip kma-pas
    @echo "Built release/kma-pas-windows-x86_64.zip"
