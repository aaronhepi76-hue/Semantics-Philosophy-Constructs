"""Make the lower-bound family with the same sample streams and physical driver."""
from hashlib import sha256
from itertools import product
from math import factorial
from pathlib import Path
import sys
import json
HERE = Path(__file__).resolve().parent
PRIOR = HERE.parents[1] / "new-switch" / "evidence"
for module, digest in {
    "connections": "373f0832f671573235260575fb2aea83cb6cd81c1b330e53b5bf0be24bbfda22",
    "switches": "225e85281773616bf65ca11528767dee04625be29fbe6bcd02a32546d61781e9",
}.items():
    if sha256((PRIOR / (module + ".py")).read_bytes()).hexdigest() != digest:
        raise ValueError("changed prior source " + module)
sys.path[:0] = [str(HERE), str(PRIOR)]
from switches import Bench
from table import begin, OPEN
from compare import verify


def layout(m, p):
    assert p >= max(m + 1, 3)
    names = tuple("line" + str(i) for i in range(m))
    controls = tuple("arm" + str(j) for j in range(p))
    drives = dict(zip(names, controls[:m]))
    varying = tuple((line, j) for line in names for j in controls[:-1] if j != drives[line])
    return names, controls, drives, varying


def produce(names, controls, drives, heights, d):
    bench = Bench(drives)
    by_control = {p: w for w, p in drives.items()}
    b = d + 1
    for i in names:
        bench.read(i)
    for (i, j), height in heights.items():
        for p in controls:
            if p == j:
                continue
            for _ in range(b):
                bench.operate(p)
                if p in by_control:
                    bench.take(by_control[p])
        for t in range(b + 1):
            if t == b - height:
                for _ in range(b):
                    bench.deliver(i)
            if t < b:
                bench.operate(j)
                if j in by_control:
                    bench.take(by_control[j])
        for line in names:
            if line != i:
                for _ in range(b):
                    bench.deliver(line)
    return bench


def check(m, p, d, tail=False):
    names, controls, drives, varying = layout(m, p)
    states = set()
    first = None
    steps = m + m*(p-2)*(m+p)*(d+1)
    count = 0
    for digits in product(range(d + 2), repeat=len(varying)):
        heights = dict(zip(varying, digits))
        b = produce(names, controls, drives, heights, d)
        assert not b.hidden and all(not queue for queue in b.queues.values())
        assert len(b.contacts) == steps
        streams = tuple(tuple(e for e in b.contacts if e[0] == tag)
                        for tag in ("move", "read"))
        fixed = streams, b.samples, b.drivers, b.settings
        if first is None:
            first = fixed
        assert first == fixed
        a, t = (begin(d, service).after(b.contacts) for service in (True, False))
        assert a.fields() == t.fields() and a.K is not None
        assert verify(tuple(b.contacts), d, (t, a))
        assert all(a.answer(i) == OPEN for i in names)
        assert not a.required
        for line, _, entries in a.lines:
            expected = {j: heights.get((line, j), 0) for j in controls
                        if heights.get((line, j), 0) <= d}
            assert dict(entries) == expected
        for more in product(range(2 if tail else 1), repeat=p):
            suffix = tuple(("move", x) for x, used in zip(controls, more) if used)
            after = t.after(suffix)
            assert a.after(suffix).fields() == after.fields()
            assert all(after.answer(i) == OPEN for i in names)
            assert after not in states
            states.add(after)
            count += 1
    assert count == (d+2)**(m*(p-2)) * (2**p if tail else 1)
    return dict(lines=m, controls=p, allowance=d, independent_entries=len(varying),
                extra_operations_per_control=int(tail), events_before_tail=steps,
                different_truthful_states=count,
                different_pairs_of_separate_streams_before_tail=1)


def large(n):
    # No enumeration in this example. The counts are the examiner's deductions
    # from the full square of links, zero reserve, zero K and all sites required.
    names = tuple(f"X{i}" for i in range(n))
    sites = tuple(f"P{i}" for i in range(n))
    bench = Bench(dict(zip(names, sites)))
    for w in names:
        bench.read(w)
    for p in sites:
        bench.operate(p)
    for w in names:
        bench.read(w)
    before = begin(0).after(bench.contacts)
    assert set(before.required) == set(sites) and before.K == 0
    assert all(dict(row) == dict.fromkeys(sites, 0) for _, _, row in before.lines)
    assert all(before.answer(w) == OPEN for w in names)
    bench.operate(sites[0])
    bench.read(names[0])
    after = before.after(bench.contacts[-2:])
    assert after.K == 0 and set(after.required) == set(sites)
    assert after.answer(names[0]) == ("fixed", sites[0])
    assert all(after.answer(w) == OPEN for w in names[1:])
    for i, _, entries in after.lines:
        places = sites[:1] if i == names[0] else sites[1:]
        assert dict(entries) == dict.fromkeys(places, 0)
    return dict(lines=n, actual_entries_before=sum(len(row) for _, _, row in before.lines),
                placements_before_by_formula=str(factorial(n)), settled=after.answer(names[0]),
                actual_entries_after=sum(len(row) for _, _, row in after.lines),
                placements_after_by_formula=str(factorial(n-1)))


if __name__ == "__main__":
    examples = [check(*case) for case in [(2, 3, 0), (2, 3, 1), (2, 4, 1),
                                          (3, 4, 1), (2, 3, 1, True)]]
    print(json.dumps(dict(families=examples, larger=large(40)), indent=2))
