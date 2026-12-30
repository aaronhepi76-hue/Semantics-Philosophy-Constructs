"""Optional independent checks of the size result, outside ordinary replay.

Pass the executable path of the locally built examiner and/or installed Z3.
No files are changed. The C++ program checks unmarked and marked endpoints
before accepting a positive witness. The solver sees just Boolean clauses.
"""
import argparse
from pathlib import Path
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cover_cnf import dimacs


def predicted(a, b, k):
    h, w = sorted((a, b))
    m = max(0, h-2)*max(0, w-2)
    return [None, w >= 2, h >= 2 and w >= 3, m >= 1, m >= 2,
            m >= 4, m >= 5, m >= 7, m >= 8 and (h, w) != (4, 6)][k]


def partial(exe):
    reference = Path(__file__).with_name("frontier.txt").read_text()
    actual = subprocess.check_output([exe], text=True)
    assert actual == reference
    cases = 0
    for a in range(1, 11):
        for b in range(1, 11):
            if min(a, b) > 5:
                continue
            for k in range(1, 9):
                args = [exe, str(a), str(b), str(k)]
                out = subprocess.check_output(args, text=True).splitlines()[0]
                assert out.split()[3] == ('YES' if predicted(a,b,k) else 'NO')
                cases += 1
    assert cases == 600
    return cases


def logical(exe):
    lines = Path(__file__).with_name("frontier.txt").read_text().splitlines()
    cases = 0
    for line in lines:
        if not line[:1].isdigit():
            continue
        a, b, kk, expected, *_ = line.split()
        a, b, k = int(a), int(b), int(kk[2:])
        outcomes = []
        for d in range(9):
            formula = dimacs(b, a, k, d)
            ret = subprocess.run([exe, "-dimacs", "-in"], input=formula,
                                 text=True, capture_output=True, check=True)
            status = ret.stdout.splitlines()
            assert status[0] in ("s SATISFIABLE", "s UNSATISFIABLE")
            outcomes.append(status[0] == "s SATISFIABLE")
            if outcomes[-1]:
                yes = {int(n) for s in status if s.startswith("v ")
                       for n in s.split()[1:] if int(n) > 0}
                for clause in formula.splitlines()[1:]:
                    assert any((abs(i) in yes) == (i > 0)
                               for i in map(int, clause.split()[:-1]))
        assert any(outcomes) == predicted(a,b,k) == (expected == 'YES')
        cases += 1
    assert cases == 17
    return cases


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--partial", help="compiled examiner")
    parser.add_argument("--logical", help="Z3 executable")
    args = parser.parse_args()
    if not (args.partial or args.logical):
        parser.error("name at least one executable")
    if args.partial:
        print(partial(args.partial), "oriented size checks passed.")
    if args.logical:
        print(logical(args.logical), "boundary cases checked for all nine velocities.")
