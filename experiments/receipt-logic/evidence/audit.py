"""Read only the complete histories in cases.json and check later use."""
import csv
import json
import sys
from pathlib import Path

ROWS = json.loads(Path(__file__).with_name('cases.json').read_text())['histories']


def possibilities(known):
    return {(row['left_times'][1], row['lamps'][1]) for row in ROWS
            if all(row['marker'][i] == receipt for i, receipt in known.items())}


def main():
    writer = csv.writer(sys.stdout, lineterminator='\n')
    writer.writerow(['first_kind', 'first_value', 'opening_and_lamp_before',
                     'later_value', 'opening_after', 'lamp_after',
                     'off_at_least_once'])
    for first in (0, 1):
        second = 1 - first
        early = sorted({row['marker'][first] for row in ROWS})
        late = sorted({row['marker'][second] for row in ROWS})
        assert len(early) == len(late) == 2
        before = possibilities({})
        assert len(before) == 4 and all('0' in lamp for _, lamp in before)
        for y in late:
            openings = set()
            for x in early:
                assert possibilities({first: x}) == before
                after = possibilities({first: x, second: y})
                assert after < before
                (opening,) = {a for a, _ in after}
                lamps = sorted(b for _, b in after)
                assert len(lamps) == 2 and all(b[opening - 1] == '0' for b in lamps)
                openings.add(opening)
                writer.writerow([('time', 'connection')[first], x,
                                 ' '.join(f'{i}/{l}' for i, l in sorted(before)),
                                 y, opening, ' '.join(lamps), 'yes'])
            assert openings == {1, 2}


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Leave Python assertions enabled.')
    main()
