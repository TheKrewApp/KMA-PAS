"""Offline launcher for KMA-PAS.

The binary only contains Python, the libraries and JupyterLab. JupyterLab is
started on the folder next to the binary (where lessons/ and data/ live), or
on the folder given as the first argument.
"""

import os
import sys
from pathlib import Path


def root_dir() -> Path:
    if len(sys.argv) > 1 and not sys.argv[1].startswith("-"):
        return Path(sys.argv.pop(1)).expanduser().resolve()
    # scie sets SCIE_ARGV0 to the path of the executable that was launched
    exe = os.environ.get("SCIE_ARGV0")
    return Path(exe).resolve().parent if exe else Path.cwd()


def main() -> None:
    root = root_dir()
    if not root.is_dir():
        sys.exit(f"Folder not found: {root}")
    print(f"KMA-PAS: opening {root}")

    # Point JupyterLab at its bundled frontend assets inside this environment
    lab_dir = Path(sys.prefix) / "share" / "jupyter" / "lab"
    if lab_dir.is_dir():
        os.environ.setdefault("JUPYTERLAB_DIR", str(lab_dir))

    from jupyterlab.labapp import main as lab_main

    sys.argv = [sys.argv[0], f"--ServerApp.root_dir={root}", *sys.argv[1:]]
    sys.exit(lab_main())


if __name__ == "__main__":
    main()
