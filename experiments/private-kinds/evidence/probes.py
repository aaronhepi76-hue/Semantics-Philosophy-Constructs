"""Independent checks of continued service after handover of the pattern families."""
from itertools import product
from pathlib import Path
import sys
import json
sys.path.insert(0, str(Path(__file__).resolve().parent))
from future import cut, After
from oracle import possible, patterns


def show(result):
    return sorted(x+1 for x in result if x is not None) + (["none"] if None in result else [])


def extensions(packet, extra):
    client = After(packet)
    for record in extra:
        client.take(record)
    return client.answer()


def replay(cap):
    words = [w for n in range(cap) for w in patterns(n)]
    checked = [0, 0, 0]
    for a, b, c in product(words, repeat=3):
        for j in range(len(b)):
            records = (a, b, c)
            packet = cut(records, cap, 1, j, 0)
            for n in range(3):
                for extra in product(words, repeat=n):
                    actual = extensions(packet, extra)
                    expected = possible(records+extra, cap, 1, j, 0)
                    assert actual == expected, (cap, records, j, extra, actual, expected)
                    checked[n] += 1
    return dict(cap=cap, patterns=len(words), trials_by_added_inlets=checked)


def separation():
    earlier = [("00", "01", c) for c in ("010", "011")]
    packets = [cut(r, 4, 1, 1, 0) for r in earlier]
    assert After(packets[0]).union() == After(packets[1]).union() and packets[0] != packets[1]
    words = [w for n in range(4) for w in patterns(n)]
    full = frozenset({0, 1, None})
    for p in packets:
        assert extensions(p, ()) == full
        assert all(extensions(p, (w,)) == full for w in words)
    various = []
    for extra in product(words, repeat=2):
        a, b = [extensions(p, extra) for p in packets]
        if a != b:
            various.append(dict(added=extra, from010=show(a), from011=show(b)))
    both = [extensions(p, ("001", "012")) for p in packets]
    assert both == [{1, None}, full]
    conflict = [extensions(p, ("000", "001")) for p in packets]
    assert conflict[0] and not conflict[1]
    return dict(earlier=earlier, packets_zero_based=list(map(json.loads, packets)),
                all_one_probe_responses=show(full), single_probes=len(words),
                different=various, compatible=list(map(show, both)), conflict=list(map(show, conflict)))


if __name__ == "__main__":
    print(json.dumps(dict(example=separation(), checks=[replay(k) for k in range(1, 5)]),
                     sort_keys=True, indent=2))
