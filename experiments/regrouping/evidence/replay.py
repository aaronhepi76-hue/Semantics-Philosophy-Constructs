"""Reproduce the two records in a temporary folder and test the verifiers."""
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
JOBS = (('marks.py', 'Records.jsonl'), ('verify.py', 'Results.json'),
        ('later.py', 'Later.jsonl'), ('verify_later.py', 'Later-results.json'))


def run(base, name):
    result = subprocess.run([sys.executable, '-ISB', str(base / name)],
                            capture_output=True, cwd=base)
    return result


def corrupt_and_check(base, record, verifier, expected):
    rows = (base / record).read_bytes().splitlines(keepends=True)
    first = json.loads(rows[0])
    if record == 'Records.jsonl':
        first[1][1][-1][1] ^= 1
    else:
        first[2][1]['returns'] = [0]
    rows[0] = json.dumps(first, separators=(',', ':')).encode() + b'\n'
    (base / record).write_bytes(b''.join(rows))
    check = run(base, verifier)
    if not check.returncode or ('ValueError: '+expected).encode() not in check.stderr:
        raise RuntimeError('Expected rejection was not confirmed for '+record)
    print('Rejected altered answer in', record)


def main():
    with TemporaryDirectory(prefix='four-marks-') as folder:
        base = Path(folder)
        for program, record in JOBS:
            (base / program).write_bytes((ROOT / program).read_bytes())
            check = run(base, program)
            if check.returncode:
                raise RuntimeError(check.stderr.decode(errors='replace'))
            raw = check.stdout.replace(b'\r\n', b'\n')
            if raw != (ROOT / record).read_bytes():
                raise RuntimeError('Different result for '+record)
            (base / record).write_bytes(raw)
            print('Reproduced', record)
        corrupt_and_check(base, 'Later.jsonl', 'verify_later.py', 'late answers')
        corrupt_and_check(base, 'Records.jsonl', 'verify.py', 'two results')


if __name__ == '__main__':
    main()
