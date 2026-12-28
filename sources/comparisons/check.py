"""Check this edition and compare the original examiner with the public extension."""
import csv
import hashlib
import json
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
LATE = HERE / 'late'
EXTENSION = HERE.parents[1] / 'experiments' / 'late-evidence' / 'evidence'


def inventory():
    for line in (HERE / 'SHA256SUMS').read_text(encoding='utf-8').splitlines():
        digest, name = line.split('  ', 1)
        path = (HERE / name).resolve()
        if not path.is_relative_to(HERE) or hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            raise SystemExit(f'Public file differs: {name}')


def rows(path):
    with path.open(encoding='utf-8', newline='') as source:
        return list(csv.DictReader(source))


def compare():
    deliveries = (LATE / 'deliveries.jsonl').read_bytes()
    if deliveries != (EXTENSION / 'deliveries.jsonl').read_bytes():
        raise SystemExit('The two copies of the deliveries differ.')
    earlier = rows(LATE / 'examiner' / 'possibilities.csv')
    later = rows(EXTENSION / 'readings.csv')
    labels = {'same': 'first', 'swapped': 'second', 'same/swapped': 'first/second'}
    for number, (raw, old, new) in enumerate(zip(deliveries.splitlines(), earlier, later, strict=True), 1):
        first, second = json.loads(raw)
        values = [''.join(map(str, pair)) for pair in (first[:2], first[2], second[:2], second[2])]
        columns = ['earlier_light', 'earlier_pair', 'new_light', 'late_pair']
        if (old['line'] != str(number) or new['line'] != str(number)
                or values != [new[key] for key in columns]
                or labels[old['order_from_earlier']] != new['inspector_earlier_left']
                or old['possible_lamps_after'] != new['inspector_final_possible_lamps']):
            raise SystemExit(f'Examiner and extension differ on line {number}.')
    print(f'Matched {len(earlier)} deliveries, earlier assignments and final lamp sets.')


if __name__ == '__main__':
    inventory()
    subprocess.run([sys.executable, '-ISB', LATE / 'examiner' / 'enumerate_cases.py'], check=True)
    compare()
