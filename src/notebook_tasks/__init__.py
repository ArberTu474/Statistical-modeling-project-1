"""Project commands for code checks and formatting."""

import argparse
import subprocess
import sys


def _run(command: str, *options: str) -> int:
    return subprocess.call(
        [sys.executable, "-m", "ruff", command, *options, *(sys.argv[1:] or ["."])]
    )


def check() -> int:
    """Runs Ruff's lint checks, forwarding command-line arguments."""
    return _run("check")


def format_code() -> int:
    """Runs Ruff's formatter, forwarding command-line arguments."""
    return _run("format")


def fix() -> int:
    """Applies Ruff's available lint fixes, including import sorting."""
    return _run("check", "--fix")


def verify() -> int:
    """Checks lint and formatting without editing files; accepts target paths."""
    parser = argparse.ArgumentParser(description=verify.__doc__)
    parser.add_argument(
        "paths", nargs="*", help="Files or folders to check (default: .)"
    )
    parser.parse_args()
    lint_status = _run("check")
    format_status = _run("format", "--check")
    return lint_status or format_status
