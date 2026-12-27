"""Extend the 32 original histories by changing only one lamp value.

This is an examiner-side check of the proposed problem. It models no Ada.
"""
from pathlib import Path
from itertools import product
import csv
import json
import sys


def visible(row):
    route, lamps, marker = row
    views = tuple(''.join(bit if i == opened else '0' for i, bit in enumerate(pair, 1))
                  for pair, opened in zip(lamps, route))
    assert views[0] == '10' and views[2] == '01'
    return views[1]


def alter_lamp(row):
    route, (before, middle, after), marker = row
    opened = route[1] - 1
    new = list(middle)
    assert new[opened] == '0'
    new[opened] = '1'
    return route, (before, ''.join(new), after), marker


def group(rows, view, marker):
    return {(row[0][1], row[1][1]) for row in rows
            if (marker is None or row[2] == marker)
            and all(x == '?' or x == y for x, y in zip(view, visible(row)))}


def unique(answers):
    return next(iter(answers)) if len(answers) == 1 else None


def verdict(alternatives):
    assert alternatives
    openings = {x for x, _ in alternatives}
    at_opening = {lamp[x-1] for x, lamp in alternatives}
    ever_off = {'0' in lamp for _, lamp in alternatives}
    return (unique(openings),
            {'0': 'off', '1': 'on'}.get(unique(at_opening)),
            {True: 'yes', False: 'no'}.get(unique(ever_off)))


def main():
    data = json.loads(Path(__file__).with_name('cases.json').read_text(encoding='utf8'))
    dark = {(tuple(r['left_times']), tuple(r['lamps']), tuple(r['marker']))
            for r in data['histories']}
    flash = {alter_lamp(r) for r in dark}
    all_rows = dark | flash
    assert len(dark) == len(flash) == 32 and len(all_rows) == 64
    assert all(visible(r) == '00' for r in dark)
    assert all(visible(r) == ('10' if r[0][1] == 1 else '01') for r in flash)
    # Each of these marker pairs remains paired with its originating encounter.
    markers = sorted({r[2] for r in all_rows})
    assert set(markers) == set(product(('first', 'second'), ('left', 'right')))
    writer = csv.writer(sys.stdout, lineterminator='\n')
    writer.writerow(['middle_light', 'marker_records', 'opening', 'lamp_at_opening',
                     'off_at_least_once', 'possible_opening_and_lamp'])
    for view in ('00', '10', '01', '?0', '0?'):
        for marker in [None, *markers]:
            possible = group(all_rows, view, marker)
            if not possible:
                # A flash and a contrary marker cannot have these faithful sources.
                assert marker and '1' in view
                continue
            opening, lamp, off = verdict(possible)
            if marker:
                expected = 1 if marker in (('first', 'left'), ('second', 'right')) else 2
                assert opening == expected
            if '1' in view:
                assert opening == view.index('1')+1 and lamp == 'on' and off is None
            elif view == '00':
                assert lamp == 'off' and off == 'yes'
                if not marker:
                    assert opening is None and len(possible) == 4
            elif not marker:
                assert opening is None and lamp is None and off is None
            elif view[opening-1] == '?':
                assert lamp is None and off is None
            else:
                assert lamp == 'off' and off == 'yes'
            writer.writerow([view, ' '.join(marker) if marker else 'none', opening or 'unsettled',
                             lamp or 'unsettled', off or 'unsettled',
                             ' '.join(f'{i}/{l}' for i, l in sorted(possible))])


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Leave Python assertions enabled.')
    main()
