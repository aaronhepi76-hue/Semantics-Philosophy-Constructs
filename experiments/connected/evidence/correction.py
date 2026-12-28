"""The old result is retained and reproduced on the narrow-cap control."""
from pathlib import Path
import sys
from itertools import product
base = Path(__file__).resolve().parent
sys.path.insert(0, str(base))
sys.path.insert(0, str(base/"history"))
import outside_v1
import receiver_v1
from cases import compare, deposit
from outside import Device


def main():
    rules = dict(p=(1, [0, 0]), q=(1, [0, 0]), a=(0, [1]))
    old = outside_v1.Device(rules, 0)
    before, log = receiver_v1.run('pqa', old.reply, bound=1)
    old.check('pqa', before, log, bound=1)
    after, current, _ = compare('pqa', Device(rules, 0), bound=1)
    assert log == current
    assert before['forms'] == [dict(p=1, q=1, a=0), dict(p=2, q=0, a=0)]
    assert after['forms'] == [dict(p=1, q=1, a=0)]
    unlimited, _, _ = compare('pqa', Device(rules, 0))
    assert unlimited['forms'] == before['forms']
    # Independently, in a complete string with a cap of one,
    # every position but the last must have one child.
    rows = []
    for order, x, y, atom, d in product(('pqa','qpa','ppa','qqa'),
            product((0, 1), repeat=2), product((0, 1), repeat=2), (0, 1), (0, 1)):
        source = {'p': (1, x), 'q': (1, y), 'a': (0, (atom,))}
        if len(set(order)) != 3 and y != x:
            continue
        rules = {t: source[t] for t in order}
        dev = Device(rules, d)
        result, _, _ = compare(order, dev, bound=1)
        expected = {t: int(t != 'a') for t in order}
        assert result['forms'] == [expected]
        rows.append((order, rules, d, result["forms"]))
    assert len(rows) == 160
    deposit("03-cap.json", dict(before=before, after=after, contacts=log,
            old_examiner_accepted=True, full_bound=unlimited, further=rows))


if __name__ == "__main__":
    main()
