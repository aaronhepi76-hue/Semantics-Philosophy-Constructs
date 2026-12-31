"""Compare saved row counts with the 66-column study, using only Python.

Run python3 -B paired_rows.py [old-evidence-directory] beside the new JSON.
These checks concern row counts. They cannot establish which bit differed at
which tick, or reconstruct intersections from unrestricted counts.
"""
import base64
import hashlib
import json
import sys
import zlib
from array import array
from pathlib import Path


HERE = Path(__file__).resolve().parent
OLD = HERE / '../../ada-detail/evidence'
CONTROLLED = ('far_strip', 'own_strip', 'both_from_equal', 'both_from_opposite',
              'far_from_minus', 'own_from_minus')
CAMERA = ('reverse', 'reorder', 'still', 'reverse_vs_reorder',
          'still_vs_reorder', 'still_vs_reverse')
START = (0, 7, 14, 21, 46, 53)
FIELDS = ('delivery', 'exposed', 'firing', 'last', 'strength', 'usable',
          'next', 'S_then_N', 'same_last_changed')


def unpack(record, groups, columns, h, w):
    n = groups * columns * h
    piece = record.get('result', record)
    decoder = zlib.decompressobj()
    packed = base64.b64decode(piece['rows_by_y'], validate=True)
    planes = decoder.decompress(packed, 4*n + 1)
    if len(planes) != 4*n or not decoder.eof or decoder.unused_data:
        raise ValueError(f'Expected exactly {groups} x {columns} x {h} words')
    raw = bytearray(4*n)
    for k in range(4):
        raw[k::4] = planes[k*n:(k+1)*n]
    if hashlib.sha256(raw).hexdigest() != record['rows_sha256']:
        raise ValueError('Wrong row digest')
    a = array('I')
    a.frombytes(raw)
    if sys.byteorder == 'big':
        a.byteswap()
    if len(a) != n or max(a) > w:
        raise ValueError('Invalid row count or word size')
    return [[a[i*h:(i+1)*h] for i in range(g*columns, (g+1)*columns)]
            for g in range(groups)]


def compare(old, new, wires):
    for wire, before, after in zip(wires, old, new):
        for k in range(66):
            if before[k] != after[k]:
                y = next(i for i, (a, b) in enumerate(zip(before[k], after[k])) if a != b)
                raise ValueError(f'{wire} y={y} column {k}, old {before[k][y]}, new {after[k][y]}')


def valid(v, population):
    delivered, exposed, fired, last, strength, usable, probe, named, same = v
    return (0 <= exposed <= delivered <= population and
            0 <= last <= fired <= population and
            0 <= named <= probe <= usable <= strength <= fired and
            max(0, named-last) <= same <= min(named, fired-last))


def senders(rows, wire, clip, j, y, h, s):
    """Upper bound only. A sender counted here may send too late or elsewhere."""
    if wire == 'isolated':
        return 0
    # Each centre with a firing difference can affect up to two horizontal
    # neighbours in this row, plus one in each adjacent row.
    bound = 2 * rows[START[j]+1][y]
    for other in (y-1, y+1):
        edge = max(y, other)
        if not 0 <= other < h or (wire == 'separated' and edge in (h//2-s, h//2+s)):
            continue
        # Across the join, far and near swap for the same two films.
        k = (1, 0, 2, 3, 5, 4)[j] if not clip and edge == h//2 else j
        bound += rows[START[k]+1][other]
    return bound


def restricted(eligible, counts):
    d, e, f = counts[:3]
    return dict(eligible=eligible, counts=counts, partition=[d-e, e-f, f])


def summarize(rows, wire, clip, j, h, w, spec):
    s = spec['s']
    k = START[j]
    light = rows[k]
    all_cols = [rows[66+j], rows[72+j], *rows[k+1:k+7], rows[60+j]]
    fixed_cols = rows[78+9*j:87+9*j]
    far = not clip and j in (0, 4)
    outside = []
    for y, (whole, fixed) in enumerate(zip(zip(*all_cols), zip(*fixed_cols))):
        changed = tuple(a-b for a, b in zip(whole, fixed))
        # Only the equal-category subset requires exposed >= firing. Checking
        # the complement too guards against impossible intersections.
        problem = None
        if not valid(fixed, w-light[y]) or not valid(changed, light[y]):
            problem = 'inconsistent counts by optical history'
        elif fixed[2] > fixed[1]:
            problem = 'firing without common intermediate exposure on equal histories'
        elif not spec['half'] and whole[1]:
            problem = 'intermediate exposure with no intermediate category'
        elif whole[0] > senders(rows, wire, clip, j, y, h, s):
            problem = 'more deliveries than possible recipients of changed firings'
        elif far and not (h//2-s <= y < h//2+s):
            if light[y] or (wire != 'connected' and any(whole)):
                problem = 'changed direct history or a difference across a cut'
            outside.append(y)
        if problem:
            raise ValueError(f'{wire} contrast {j} y={y}, {problem}')
    result = dict(all=list(map(sum, all_cols)),
                  equal_categories=restricted(h*w-sum(light), list(map(sum, fixed_cols))))
    if far:
        exterior = restricted(w*len(outside), [sum(c[y] for y in outside) for c in fixed_cols])
        exterior['delivery_by_y'] = [[y, fixed_cols[0][y]] for y in outside if fixed_cols[0][y]]
        result['exterior'] = exterior
    return result


def inspect(before, after, clip):
    if clip:
        wires = ('connected', 'isolated')
        h, w = (before['decoded'][key] for key in ('height', 'width'))
        spec = before['spec']
        same = all(before[key] == after[key] for key in
                   ('case', 'file', 'decoded', 'spec', 'frame_sequences'))
    else:
        wires = ('connected', 'separated', 'isolated')
        h, w = before['h'], before['w']
        spec = before['result']['film']
        same = (all(before[key] == after[key] for key in ('tag', 'h', 'w')) and
                all(before['result'][key] == after['result'][key] for key in ('id', 'film')))
    if not same:
        raise ValueError('Input descriptors differ')
    old = unpack(before, len(wires), 66, h, w)
    new = unpack(after, len(wires), 132, h, w)
    compare(old, new, wires)
    keys = CAMERA if clip else CONTROLLED
    report = dict(height=h, width=w, s=spec['s'], half=spec['half'])
    for wire, rows in zip(wires, new):
        report[wire] = {key: summarize(rows, wire, clip, j, h, w, spec)
                        for j, key in enumerate(keys)}
    return report, len(wires)*h


def verify(old_dir=OLD, new_dir=HERE):
    result = dict(count_order=FIELDS,
                  partition_order=['forced_only', 'exposed_without_changed_firing', 'changed_firing'],
                  wiring_rows={}, controlled={}, camera={})
    tags = [f'hd-{i:02}' for i in range(26)] + ['uhd-06']
    for label, filename, index, expected in (
            ('controlled', 'pixels.json', 'tag', tags),
            ('camera', 'camera.json', 'case', list(range(7)))):
        old, new = (json.loads((Path(d) / filename).read_text()) for d in (old_dir, new_dir))
        for records in (old, new):
            if [r[index] for r in records] != expected:
                raise ValueError(f'Wrong cases or order in {filename}')
        result['wiring_rows'][label] = 0
        for a, b in zip(old, new):
            key = str(a[index])
            try:
                report, n = inspect(a, b, label == 'camera')
            except (ValueError, zlib.error, KeyError) as exc:
                raise ValueError(f'{label} {key}, {exc}') from exc
            result[label][key] = report
            result['wiring_rows'][label] += n
    result['old_counts_compared'] = 66 * sum(result['wiring_rows'].values())
    return result


if __name__ == '__main__':
    if len(sys.argv) > 2:
        raise SystemExit('Usage: python3 -B paired_rows.py [old-evidence-directory]')
    print(json.dumps(verify(*sys.argv[1:]), separators=(',', ':')))
