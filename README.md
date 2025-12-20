# University Exam preparation library for KMA/PAS (Statistics)

## Dependencies

- Python 3.13+
- Poetry
- Poetry plugins:
  - poetry-plugin-shell

## Poetry Installation

1. Linux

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

2. Windows

```powershell
(Invoke-WebRequest -Uri https://install.python-poetry.org -UseBasicParsing).Content | py -
```

```bash
poetry self add poetry-plugin-shell
```

## Installation

```bash
poetry install
```

::include{file="CONTRIBUTION.md"}
