"""Independently vary earlier cuts without changing either component stream."""
from copy import deepcopy
from itertools import product, permutations
import json
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))

from connections import OPEN, Result
from switches import Bench, Inlet, send


def separate(events):
    return tuple(tuple(e for e in events if e[0] == tag) for tag in ("move", "read"))


def names(m):
    return [f"word-{i}" for i in range(m)], [f"arm-{i}" for i in range(m)]


def emit(m, retained):
    lines, arms = names(m)
    z = "spare"
    b = Bench(dict(zip(lines, arms, strict=True)))
    for line in lines:
        b.read(line)
    for i, j in permutations(range(m), 2):
        # Every round changes all settings once. The chosen line i is
        # sampled before j moves. Vary only the delivery of that sample.
        for p in arms + [z]:
            if p != arms[j]:
                b.operate(p)
        b.take(lines[i])
        if (i, j) not in retained:
            b.deliver(lines[i])
        b.operate(arms[j])
        if (i, j) in retained:
            b.deliver(lines[i])
        for line in lines:
            if line != lines[i]:
                b.read(line)
    return b


def check(m, cases):
    lines, arms = names(m)
    off = tuple(permutations(range(m), 2))
    first = None
    signatures = set()
    checked = continuations = 0
    for bits in cases:
        retained = {ij for ij, bit in zip(off, bits, strict=True) if bit}
        bench = emit(m, retained)
        streams = separate(bench.contacts)
        state = (streams, tuple(bench.samples), sorted(bench.settings.items()))
        if first is None:
            first = state
        assert first == state
        assert all(not q for q in bench.queues.values())
        inbox = Inlet()
        for event in bench.contacts:
            send(inbox, event)
        r = inbox.receiver
        assert set(r.hand_over().values()) == {OPEN}
        assert r._count == dict.fromkeys(arms + ["spare"], len(off))
        assert all(row.bit == 0 and row.changes == len(off) for row in r._lines.values())
        for i, line in enumerate(lines):
            expected = {arms[j] for j in range(m) if i == j or (i, j) in retained}
            expected.add("spare")
            candidates = r.hand_over(True)[line]
            assert not candidates.elsewhere and candidates.known == expected
            assert set(r.possibilities()[line]) == expected
        signature = []
        for i, j in off:
            # Each check continues a copy at the same cut. The real line
            # still samples its own control, independently of the earlier bit.
            continuing = deepcopy(inbox)
            later = Bench(bench.drivers)
            later.settings.update(bench.settings)
            later.indicators.update(bench.indicators)
            later.operate(arms[i])
            later.operate(arms[j])
            later.read(lines[i])
            assert later.contacts == [("move", arms[i]), ("move", arms[j]),
                                      ("read", lines[i], 1)]
            for event in later.contacts:
                send(continuing, event)
            result = continuing.receiver.address(lines[i])
            assert result == (OPEN if (i, j) in retained else Result("fixed", arms[i]))
            signature.append(int(result == OPEN))
            continuations += 1
        assert tuple(signature) == bits
        signatures.add(tuple(signature))
        checked += 1
    assert checked == len(signatures)
    return dict(lines=m, variable_entries=len(off), histories=checked,
                possible_histories=2**len(off), tested_continuations=continuations,
                different_response_lists=len(signatures), stream_lengths=list(map(len, first[0])))


if __name__ == "__main__":
    all_cases = [check(m, product((0, 1), repeat=m*(m-1))) for m in (2, 3)]
    larger = check(6, [tuple([bit] * 30) for bit in (0, 1)] +
                   [tuple(i % 2 for i in range(30))])
    print(json.dumps(dict(exhaustive=all_cases, examples_only=larger), indent=2))
