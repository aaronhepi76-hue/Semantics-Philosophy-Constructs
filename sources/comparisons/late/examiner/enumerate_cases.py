"""Independent investigator analysis of the possible physical histories."""
from itertools import product
from pathlib import Path
import csv
import io
import json

HERE = Path(__file__).resolve().parent
PAIRS = list(product((0, 1), repeat=2))
ORDERS = ('same', 'swapped')


def episodes():
    for order, lamp, clear in product(ORDERS, PAIRS, PAIRS):
        seen = tuple(l * c for l, c in zip(lamp, clear))
        sockets = clear if order == 'same' else clear[::-1]
        yield order, lamp, clear, seen, sockets


WORLD = list(episodes())


def alternatives(pairs):
    return '/'.join(''.join(map(str, p)) for p in sorted(set(pairs)))


def verdict(values):
    visible = set(values)
    return {(0,): 'off', (1,): 'on', (0, 1): 'open question'}[tuple(sorted(visible))]


def row(line, record):
    early, present = record
    earlier = {o for o, _, _, d, w in WORLD
               if list(d) == early[:2] and list(w) == early[2]}
    before = [(o, l, c) for o, l, c, d, w in WORLD
              if o in earlier and list(d) == present[:2]]
    after = [(o, l, c) for o, l, c, d, w in WORLD if o in earlier
             and list(d) == present[:2] and list(w) == present[2]]
    assert after, line
    lamps = {l for _, l, _ in after}
    return (line, '/'.join(sorted(earlier)), alternatives(l for _, l, _ in before),
            '/'.join(sorted({o for o, _, _ in after})), alternatives(c for _, _, c in after),
            alternatives(lamps), verdict(p[0] for p in lamps), verdict(p[1] for p in lamps),
            'yes' if (1, 1) not in lamps else 'unsettled')


def table():
    records = [json.loads(x) for x in (HERE.parent / 'deliveries.jsonl').read_text().splitlines()]
    assert len(records) == len({json.dumps(e) for e in records}) == 26
    target = io.StringIO()
    out = csv.writer(target, lineterminator='\n')
    out.writerow(('line', 'order_from_earlier', 'possible_lamps_before_late_pair',
                  'order_after', 'possible_open_paths_after', 'possible_lamps_after',
                  'first_lamp', 'second_lamp', 'at_least_one_off_established'))
    for line, record in enumerate(records, 1):
        out.writerow(row(line, record))
    return target.getvalue()


if __name__ == '__main__':
    if table() != (HERE / 'possibilities.csv').read_text():
        raise SystemExit('The saved deductions differ from the enumerated cases.')
    print('Verified all 26 deductions. No worker was run.')
