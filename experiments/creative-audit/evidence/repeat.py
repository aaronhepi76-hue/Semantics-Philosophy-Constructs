"""Repeat seven calculations on published measurements and tables."""
from hashlib import sha256
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent


def run(base):
    refs = (HERE / "inputs.sha256").read_text(encoding="utf8").splitlines()
    for line in refs:
        expected, name = line.split("  ", 1)
        path = (base / name).resolve()
        if not path.is_relative_to(base) or sha256(path.read_bytes()).hexdigest() != expected:
            raise ValueError("Input differs: " + name)
    print(f"Verified {len(refs)} earlier input files.")
    pairs = base / "experiments/late-reading/evidence/pairs"
    jobs = [(name + ".py", name + ".txt", [base])
            for name in ("reception", "timing", "relations")]
    jobs.extend([("reconsider.py", "k1.txt", [pairs]), ("exclusions.py", "k2.txt", [pairs]),
                 ("limits.py", "limits.txt", [pairs]), ("continuation.py", "continuation.txt", [])])
    for script, record, args in jobs:
        invocation = [sys.executable, "-ISB", str(HERE / script), *map(str, args)]
        out = subprocess.run(invocation, stdout=subprocess.PIPE, check=True,
                             cwd=HERE, text=True, encoding="utf8")
        if out.stdout != (HERE / record).read_text(encoding="utf8"):
            raise ValueError(f"Output differs for {script}. Inspect {record} and the command.")
        print("Matched", record)


if __name__ == "__main__":
    if not __debug__ or len(sys.argv) > 2 or sys.version_info < (3, 11):
        raise SystemExit("Use Python 3.11 or later, assertions on, with an optional input root.")
    run(Path(sys.argv[1]).resolve() if len(sys.argv) == 2 else HERE.parents[2])
