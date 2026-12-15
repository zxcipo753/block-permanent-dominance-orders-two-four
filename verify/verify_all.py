#!/usr/bin/env python3
"""Run both complete certificates locally, from any working directory."""
import os
from pathlib import Path
import subprocess
import sys


def main():
    if sys.version_info < (3, 8):
        raise SystemExit("Python 3.8 or newer is required.")
    root = Path(__file__).resolve().parent
    env = dict(os.environ, PYTHON=sys.executable)
    jobs = (
        ("a4", [sys.executable, "-I", "-B", "-W", "error", "verify.py"]),
        ("a2", ["/bin/sh", "verify.sh"]),
    )
    for folder, command in jobs:
        print("Running full certificate for block order " + folder[1:], flush=True)
        subprocess.run(command, cwd=root / folder, check=True, env=env)
    print("PASS both block orders, all finite checks", flush=True)


if __name__ == "__main__":
    main()
