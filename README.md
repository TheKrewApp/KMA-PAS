# University Exam preparation library for KMA/PAS (Statistics)

## Dependencies

- Python 3.13+
- [Poetry](https://python-poetry.org/docs/#installing-with-pipx)
- Poetry plugins:
  - poetry-plugin-shell

## Poetry Installation

### Linux

> [!NOTE]
> I recommend installing PyENV first to not cause breaking changes to your system Python installation.
> See: [PyENV](https://github.com/pyenv/pyenv)

install pipx if you don't have it yet:

```bash
yay -S pipx
```

then install poetry via pipx:

```bash
pipx install poetry
```

then add the shell plugin:

```bash
poetry self add poetry-plugin-shell
```

### Windows

**Install Poetry**

```powershell
(Invoke-WebRequest -Uri https://install.python-poetry.org -UseBasicParsing).Content | py -
```

**Add Poetry to PATH**

```powershell
$env:Path += ";$env:USERPROFILE\.poetry\bin"
```

**Restart your terminal to apply changes.**

**Install shell plugin**

```bash
poetry self add poetry-plugin-shell
```

## Installation

Clone the repository and install dependencies:

**Clone repository** (using SSH)

```bash
git clone git@gitlab.com:The-Krew/ujep/KMA-PAS.git
```

**Clone repository** (using HTTPS)

```bash
git clone https://gitlab.com/The-Krew/ujep/KMA-PAS.git
```

**Change directory**

```bash
cd KMA-PAS
```

**Install dependencies**

```bash
poetry install
```

## Development Environment

### Non Jupyter notebook

#### Windows

> [!NOTE]
> It is recommended that you use git bash.

**Activate shell**

```bash
poetry shell
```

**Run VS Code**

```bash
code .
```

#### Linux

**Activate shell**

```bash
poetry shell
```

**Run VS Code**

```bash
code .
```

### Jupyter Notebook

**Activate shell and run Jupyter Lab**

```bash
poetry shell
```

**Run Jupyter Notebook**

```bash
poetry run jupyter notebook
```

## Running

### App

```bash
poetry run python lessons/lessonX.py # replace X with lesson number
# or
poetry run python main.py # if main.py is configured to run a specific lesson or is the exam file
```

### Testing

```bash
poetry run pytest
```

### Docs generation

```bash
poetry run pydoc-markdown
```

## Documentation

Documentation can be found in [docs](docs/index.md) document.

::include{file=CONTRIBUTING.md}
