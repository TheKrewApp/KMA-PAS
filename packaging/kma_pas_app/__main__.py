"""Offline launcher for KMA-PAS.

The binary only contains Python, the libraries and JupyterLab. JupyterLab is
started on the folder next to the binary (where lessons/ and data/ live), or
on the folder given as the first argument.
"""

import os
import sys
import traceback
from pathlib import Path


def root_dir() -> Path:
    if len(sys.argv) > 1 and not sys.argv[1].startswith("-"):
        return Path(sys.argv.pop(1)).expanduser().resolve()
    # scie sets SCIE_ARGV0 to the path of the executable that was launched
    exe = os.environ.get("SCIE_ARGV0")
    return Path(exe).resolve().parent if exe else Path.cwd()


def jupyter_share_dir() -> Path | None:
    """Find the bundled share/jupyter folder (frontend assets, kernelspecs, templates)."""
    candidates = [
        # Windows build: libraries installed with --target, data files beside them
        Path(__file__).resolve().parent.parent / "share" / "jupyter",
        # Linux build: regular (pex) virtual environment
        Path(sys.prefix) / "share" / "jupyter",
    ]
    return next((c for c in candidates if (c / "lab").is_dir()), None)


def main() -> None:
    root = root_dir()
    if not root.is_dir():
        sys.exit(f"Folder not found: {root}")
    print(f"KMA-PAS: opening {root}")

    share = jupyter_share_dir()
    if share is not None:
        os.environ.setdefault("JUPYTERLAB_DIR", str(share / "lab"))
        paths = [str(share), *filter(None, os.environ.get("JUPYTER_PATH", "").split(os.pathsep))]
        os.environ["JUPYTER_PATH"] = os.pathsep.join(paths)

    from jupyterlab.labapp import main as lab_main

    sys.argv = [sys.argv[0], f"--ServerApp.root_dir={root}", *sys.argv[1:]]
    sys.exit(lab_main())


if __name__ == "__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        # Keep the console window open when started by double-click on Windows
        if os.name == "nt":
            input("\nKMA-PAS crashed. Press Enter to close this window...")
        sys.exit(1)
