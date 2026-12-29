"""First check the downstream programs alone. Then run the complete arrangements."""
from collections import Counter
from itertools import product
import json
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))

from apparatus import Run
from channels import WIDTH, BITS, RELATIVE, cells


def words(n):
    return tuple(map("".join, product(BITS, repeat=n)))


def mismatch(pair):
    return "1" if pair[0] != pair[1] else "0"


def opposite(b):
    return "0" if b == "1" else "1"


def expect(run, s, t, field, force=None):
    """Check actual sources, positions and directions including inconsistent preloads."""
    values = run.values()
    kind = run.kind
    x = WIDTH[kind] * int(s)
    pos = [x]
    d = values[x]
    if kind == "address":
        pos.append(x + 1 + int(d))
        d = values[pos[1]]
    if WIDTH[kind] == 2:
        pos.append(x + 1)
        d = mismatch(values[x:x+2])
    delivered = d if force is None else force
    right = t == "1" and delivered == "1"
    target = "right" if right else "left"
    assert run.select(s, t, force) == target
    assert run.used == values
    assert run.reads == [(run.cells[j], values[j]) for j in pos]
    requests = [e.to[0] for e in run.trial if e.part == "reader" and e.send[0] != "answer"]
    assert requests == [name for name, bit in run.reads]
    assert run.answer == d and run.taken == delivered
    assert run.receipt == field[int(right)]
    assert all(run.g.view(name)[0] == ("spent" if j in pos else "full/"+values[j])
               for j, name in enumerate(run.cells))
    return d


def preloads():
    count = Counter()
    for kind in WIDTH:
        for data, s, t, field in product(words(len(cells(kind))), BITS, BITS, words(2)):
            r = Run(kind, contents=field, preset=data)
            assert r.prepared == data
            expect(r, s, t, field)
            count[kind] += 1
    return count


def answer(old):
    return mismatch(old[:2]) + mismatch(old[2:])


def intended(kind, old, refs=None):
    d = answer(old)
    if kind == "single":
        return d
    if kind == "originals":
        return old
    if kind == "address":
        return "".join(old[i:i+2] + opposite(old[i+1]) for i in (0, 2))
    return "".join(r + (r if val == "0" else opposite(r)) for r, val in zip(refs, d))


def preparation(r, old, refs):
    assert r.prepared == intended(r.kind, old, refs)
    for j, i in enumerate(BITS):
        x, y = old[2*j:2*j+2]
        if r.kind == "single":
            drivers = [e.send[1] for e in r.events if e.part.startswith("first" + i) and e.send]
            assert drivers == [y if x == value else "idle" for value in BITS]
        if r.kind in RELATIVE:
            bit, = [e.send[1] for e in r.events if e.part == "first" + i and e.send]
            assert bit == mismatch(x + (y if r.kind == RELATIVE[0] else refs[j]))
    assert r.end == len(r.events)
    assert not any(e.part == "reader" for e in r.events)


def same(labelled, key, value):
    saved = labelled.setdefault(key, value)
    assert saved == value


def ordinary():
    counts = Counter()
    schedules, pairs, ends, records, references, samples = {}, {}, {}, {}, {}, {}
    identical = 0
    for old, field, s, t in product(words(4), words(2), BITS, BITS):
        all_raw = None
        for kind in WIDTH:
            for refs in words(2) if kind in RELATIVE else (None,):
                r = Run(kind, old, refs, field)
                preparation(r, old, refs)
                same(schedules, kind, tuple(e.part for e in r.events))
                same(pairs, (kind, old, refs, field), (r.sealed, r.events[:]))
                assert expect(r, s, t, field) == answer(old)[int(s)]
                counts[kind] += 1
                if kind in RELATIVE:
                    same(ends, (old, field, refs, s, t),
                         ({k: r.sealed[k] for k in r.late}, r.trial))
                    references.setdefault(old, set()).add(r.prepared)
                    if refs == old[::2]:
                        assert (r.prepared, r.trial) == all_raw
                        identical += 1
                if kind == "originals":
                    all_raw = r.prepared, r.trial
                if kind == "single":
                    same(records, answer(old), r.sealed)
                if (old, field, s, t) == ("0010", "00", "1", "1") and refs in (None, "10"):
                    samples[kind] = r.report()
    assert len(records) == 4
    for old, forms in references.items():
        assert forms == {x for x in words(4) if answer(x) == answer(old)}
        assert all({x[j] for x in forms} == set(BITS) for j in range(4))
    return dict(runs=counts, same_raw_when_reference_is_first=identical,
                possible_pairs={k: sorted(v) for k, v in references.items()}, examples=samples)


def altered(value, mask):
    return "".join(b if swap == "0" else opposite(b) for b, swap in zip(value, mask, strict=True))


def edited():
    count = Counter()
    held, address, checks = [], [], {}
    for old, s, t in product(words(4), BITS, BITS):
        for kind in WIDTH:
            for refs in words(2) if kind in RELATIVE else (None,):
                start = int(s) * WIDTH[kind]
                masks = []
                for edit in words(WIDTH[kind]):
                    span = "0" * WIDTH[kind]
                    masks.append(edit+span if s == "0" else span+edit)
                if kind == "single":
                    masks = words(2)
                for mask in masks:
                    r = Run(kind, old, refs)
                    original = intended(kind, old, refs)
                    assert r.prepared == original
                    for j, b in enumerate(mask):
                        if b == "1":
                            r.replace(j, opposite(original[j]))
                    assert r.values() == altered(original, mask)
                    got = expect(r, s, t, "01")
                    count[kind] += 1
                    d = answer(old)[int(s)]
                    if kind == "single":
                        assert got == (d if mask[start] == "0" else opposite(d))
                        if (old, t) == ("0001", "1"):
                            held.append(dict(old=old, reversed=mask, entry=s, side=r.side))
                    elif kind == "address":
                        pick = start + 1 + int(r.used[start])
                        assert got == r.used[pick]
                        if mask.count("1") == 1:
                            assert (got != d) == (mask[pick] == "1" or mask[start] == "1")
                        if old in ("0000", "1000") and s == "0" and t == "1":
                            address.append(dict(old=old, reversed=mask, path=r.reads, side=r.side))
                    else:
                        assert (got != d) == (mask.count("1") == 1)
                        if kind in RELATIVE:
                            same(checks, (old, refs, s, t, mask), (r.used, r.trial))
    return dict(runs=count, held=held, address=address)


def between():
    trials, different, separated = 0, 0, 0
    samples = []
    for old, refs, s, t, selected, bit in product(words(4), words(2), BITS, BITS, BITS, BITS):
        k = int(selected)
        x, y = old[2*k:2*k+2]
        unmodified = answer(old)
        acts = []
        for kind in RELATIVE:
            r = Run(kind, old, refs, intermediate=(selected, bit))
            j = "first" + selected
            initial, = [e.send[1] for e in r.events if e.part == j and e.send]
            received, = [e.incoming[1] for e in r.events
                         if e.part == "second" + selected and e.incoming[0] == "0"]
            assert initial == mismatch(x + (y if kind == RELATIVE[0] else refs[k]))
            assert received == bit
            d = bit if kind == RELATIVE[0] or y == refs[k] else opposite(bit)
            profile = unmodified[:k] + d + unmodified[k+1:]
            assert answer(r.prepared) == profile
            assert r.prepared == "".join(ref + (ref if bit_d == "0" else opposite(ref))
                                         for ref, bit_d in zip(refs, profile, strict=True))
            source_case = Run(kind, old, refs)
            affected = {"second" + selected, "store" + selected + "1"}
            assert ([e for e in r.events if e.part not in affected]
                    == [e for e in source_case.events if e.part not in affected])
            assert expect(r, s, t, "01") == profile[int(s)]
            acts.append((r.answer, r.side))
            if (old, refs, s, t, selected) == ("0001", "10", "0", "1", "0"):
                samples.append(r.report())
        assert (acts[0][0] != acts[1][0]) == (s == selected and y != refs[k])
        assert (acts[0][1] != acts[1][1]) == (s == selected and y != refs[k] and t == "1")
        trials += 1
        different += acts[0][0] != acts[1][0]
        separated += acts[0][1] != acts[1][1]
    return dict(pairs=trials, different_bit=different, different_site=separated, examples=samples)


def final_delivery():
    pairs, same_side = 0, 0
    examples = []
    for old, s, t, field, v in product(words(4), BITS, BITS, words(2), BITS):
        after = []
        for kind in ("single", "address"):
            intact = Run(kind, old, contents=field)
            expect(intact, s, t, field)
            r = Run(kind, old, contents=field)
            assert expect(r, s, t, field, v) == answer(old)[int(s)]
            assert r.events[:-2] == intact.events[:-2]
            assert r.events[-2].part == "valve" and r.reads == intact.reads
            after.append((r.answer, r.taken, r.side, r.receipt))
            if (old, s, t, field, v) == ("0010", "1", "1", "00", "0"):
                examples.append(r.report())
        assert after[0] == after[1]
        pairs += 1
        same_side += after[0][-2] == intact.side
    return dict(pairs=pairs, same_site_as_intact=same_side, examples=examples)


if __name__ == "__main__":
    print(json.dumps(dict(preloaded=preloads(), ordinary=ordinary(), stored=edited(),
                          intermediate=between(), last_delivery=final_delivery()),
                     sort_keys=True, indent=2))
