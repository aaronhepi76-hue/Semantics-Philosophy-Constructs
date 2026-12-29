"""Reproduce the deposited four-part calculation in the order of checked.txt."""
from pathlib import Path
import subprocess
import sys

if __name__ == "__main__":
    folder = Path(__file__).resolve().parent
    for program in ("first.py", "compare.py", "restricted.py", "verify.py"):
        sys.stdout.buffer.write(subprocess.check_output([sys.executable, "-ISB", program], cwd=folder))
