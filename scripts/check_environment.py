"""Verify Milestone 01 without installing packages or using data or network access.

Run with the project's .venv Python interpreter from any working directory.
"""

import importlib
from pathlib import Path
import sys


PROJECT_ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    """Print setup checks and return a nonzero exit code if a check fails."""
    checks: list[tuple[str, bool]] = []
    print(f"Python: {sys.version.split()[0]}")
    print(f"Interpreter: {sys.executable}")
    print(f"Project: {PROJECT_ROOT}")

    checks.append(("Using project Python 3.11", sys.version_info[:2] == (3, 11)))
    checks.append(("Virtual environment is active", sys.prefix != sys.base_prefix))
    checks.append(
        ("Using this project's .venv", Path(sys.prefix).resolve() == PROJECT_ROOT / ".venv")
    )

    for module in ("json", "csv", "sqlite3", "ssl", "venv", "pip"):
        try:
            importlib.import_module(module)
        except ImportError:
            checks.append((f"Can import {module}", False))
        else:
            checks.append((f"Can import {module}", True))

    directories = (
        "data/raw", "data/external", "data/interim", "data/processed",
        "docs", "models", "notebooks", "reports/figures", "scripts",
        "src/fishradar_lk",
    )
    for directory in directories:
        checks.append((f"Folder exists: {directory}", (PROJECT_ROOT / directory).is_dir()))

    for filename in ("README.md", "requirements.txt", ".gitignore", ".gitattributes"):
        checks.append((f"File exists: {filename}", (PROJECT_ROOT / filename).is_file()))

    for label, passed in checks:
        print(f"{'PASS' if passed else 'FAIL'}: {label}")

    success = all(passed for _, passed in checks)
    print("Environment ready for Milestone 01." if success else "Fix failed checks before continuing.")
    return 0 if success else 1


if __name__ == "__main__":
    raise SystemExit(main())
