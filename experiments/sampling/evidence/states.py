"""When can two different histories become indistinguishable to this receiver?"""
import json
import sys
from itertools import product
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from reconstruct import run


def fields(x, *, ordered=False):
    """Recursively compare values, including all attributes. No digest test of equality."""
    def descend(y):
        return fields(y, ordered=ordered)
    if x is None or type(x) in (str, int, bool, float):
        value = x
    elif isinstance(x, (tuple, list)):
        value = tuple(map(descend, x))
    elif isinstance(x, (set, frozenset)):
        value = frozenset(map(descend, x))
    elif isinstance(x, dict):
        entries = ((descend(k), descend(v)) for k, v in x.items())
        value = tuple(entries) if ordered else frozenset(entries)
    else:
        value = descend(vars(x))
    return type(x).__name__, value


def reconstructed(profile, readings, dups):
    snapshots = {}
    def capture(t, worker, bank):
        if 24 <= t <= 48:
            # The two counters are indexed by key. Insertion order is never queried.
            snapshots[t] = fields(worker), fields(bank)
    records = list(run(profile, 'sample', readings, dups, inspect=capture))
    used = [records[t]['source'] for t in (28, 37)]
    return snapshots, used


def compare(snapshots=reconstructed):
    results = []
    for profile, bits in product(('short', 'full'), product((0, 1), repeat=2)):
        a, sources_a = snapshots(profile, bits, (9, 10))
        b, sources_b = snapshots(profile, bits, (10, 9))
        control, sources_c = snapshots(profile, bits, (9, 9))
        assert (sources_a, sources_b, sources_c) == ([25, 37], [28, 34], [25, 34])
        assert sorted(a) == sorted(b) == sorted(control) == list(range(24, 49))
        different = [t for t in a if a[t] != b[t]]
        assert different == list(range(28, 43))
        assert all(a[t][0] == b[t][0] == control[t][0] for t in a)
        assert a[48] != control[48] and b[48] != control[48]
        results.append(dict(profile=profile, readings=bits, supply_a=sources_a, supply_b=sources_b,
                            worker_equal_throughout=True, different_after=different,
                            equal_after_48=a[48] == b[48], both_saved_control_differs=True))
    return results


if __name__ == '__main__':
    print(json.dumps(compare(), indent=2))
