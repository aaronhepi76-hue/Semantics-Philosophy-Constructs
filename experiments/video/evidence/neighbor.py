"""One new sample on the 4 x 4 torus. Replay with python3 -ISB neighbor.py.

Comparison recorded before running. Follow waiting-for-one-sample IV and V at
50548d6. Give the local gates the laws, fixed q, site addresses, schedule,
lossless synchronous links, finite parallel wires and free local logic. After
preparation they receive only one site's computed cases, a mark and a possible
sample on separate wires. Silence is absence on the sample wire at the deadline.
One bit or any other fixed-width payload can be copied on the mark wire.

Known from contact.json and dark.json: 02af changes its response at site 0
with the bit at site 10. On 3020/7020 dark at 8 changes whether 13 can receive
a mark. Test for early arrival or late disagreement on each graph. At fixed
input exchange and restore a surviving pair of suppliers before reduction,
then the final F signal alone. An unchanged unique output or failed restoration
would count against that use. Test an unrelated exchange and masking by a
second case too. Compare a rival reading X[14] on just the two latter starts.
These are tests of supplied machinery. No earlier image is an input to the
final gates, even if bits of a movie can be inferred from a retained record.
"""

from itertools import combinations
import json
from typing import NamedTuple


SITES = range(16)                          # x + 4*y
V = tuple((i % 3 - 1, i // 3 - 1) for i in range(9))
CASES = tuple(combinations(range(9), 2))   # either velocity may be unused


def shift(s, v, k):
    dx, dy = V[v]
    return (s % 4 + k*dx) % 4 + 4 * ((s // 4 + k*dy) % 4)


def distance(i, j, diagonal=False):
    x = abs(i % 4 - j % 4)
    y = abs(i // 4 - j // 4)
    a, b = min(x, 4-x), min(y, 4-y)
    return max(a, b) if diagonal else a+b


def links(diagonal):
    steps = [v for v, (x, y) in enumerate(V) if (x or y) and (diagonal or not x*y)]
    return tuple(tuple(shift(i, v, 1) for v in steps) for i in SITES)


AXIAL, DIAGONAL = links(False), links(True)
NEXT = tuple(tuple(i if i == j else next(
    n for n in AXIAL[i] if distance(n, j) == distance(i, j) - 1)
                   for j in SITES) for i in SITES)


def broadcast(sent, diagonal=False):
    """Round zero and then one new inbox per site, reading only old neighbours."""
    graph = DIAGONAL if diagonal else AXIAL
    yield sent
    for _ in range(2 if diagonal else 4):
        inbox = [data.copy() for data in sent]
        for d, neighbours in enumerate(graph):
            for n in neighbours:
                inbox[d].update(sent[n])
        sent = inbox
        yield sent


def delivered(sent, diagonal=False):
    for arrived in broadcast(sent, diagonal):
        pass
    return arrived


class Anchor(NamedTuple):
    absent: set            # (H, v) at this time-1 site
    needs: set             # (H, second anchor) with first anchor here


def exposure(nodes, t, mask):
    """Generate at sensors and deliver to anchors, allowing two axial rounds."""
    if not isinstance(mask, int) or not 0 <= mask < 65536:
        raise ValueError("expect a 16-bit image")
    outgoing = [[] for _ in SITES]
    for s in SITES:
        lit = bool(mask & (1 << s))
        for h in CASES:
            v, w = h
            a, b = shift(s, v, 1-t), shift(s, w, 1-t)
            if lit:
                outgoing[s].append((a, True, (h, b)))
            else:
                outgoing[s].extend(((a, False, (h, v)), (b, False, (h, w))))
    for _ in range(2):
        incoming = [[] for _ in SITES]
        for s, packets in enumerate(outgoing):
            for packet in packets:
                hop = NEXT[s][packet[0]]
                assert hop == s or hop in AXIAL[s]
                incoming[hop].append(packet)
        outgoing = incoming
    for d, packets in enumerate(outgoing):
        for address, bright, key in packets:
            assert address == d
            (nodes[d].needs if bright else nodes[d].absent).add(key)


def prefix(x, m, y):
    nodes = [Anchor(set(), set()) for _ in SITES]
    for t, mask in enumerate((x, m, y)):
        exposure(nodes, t, mask)
    return nodes


class Local(NamedTuple):
    paths: set          # local (H, velocity) still available
    suppliers: dict     # (H, b) -> ordered available flags at anchors a,b


def resolve(nodes):
    # Four rounds to copy the second anchors' flags by source address.
    sent = [{b: {h for h in CASES if (h, h[1]) not in node.absent}}
            for b, node in enumerate(nodes)]
    seen = delivered(sent)
    local = []
    for a, node in enumerate(nodes):
        paths = {(h, v) for h in CASES for v in h if (h, v) not in node.absent}
        survivors = {(h, b): ((h, h[0]) in paths, h in seen[a][b])
                     for h, b in node.needs}
        local.append(Local(paths, survivors))
    return local


class Case(NamedTuple):
    h: tuple
    T: int
    F: int
    routes: tuple        # (time-3 crossing, time-4 destination) for paths at q


class State(NamedTuple):
    q: int
    at: tuple            # separate immutable records at the 16 destinations


def contributions(a, local, q):
    # bit masks union the possible and the forced landing sites separately.
    T, F, failed = {}, {}, set()
    routes = {}
    for h, v in local.paths:
        z = shift(a, v, 2)
        T[h] = T.get(h, 0) | (1 << z)
        if a == q:
            routes.setdefault(h, []).append((z, shift(a, v, 3)))
    for (h, b), (first, second) in local.suppliers.items():
        c = set()
        if first:
            c.add(shift(a, h[0], 2))
        if second:
            c.add(shift(b, h[1], 2))
        if not c:
            failed.add(h)
        elif len(c) == 1:
            F[h] = F.get(h, 0) | (1 << c.pop())
    return T, F, failed, routes


def assemble(sources):
    T, F, failed, routes = {}, {}, set(), {}
    for possible, forced, failures, marked in sources.values():
        failed.update(failures)
        for h, mask in possible.items():
            T[h] = T.get(h, 0) | mask
        for h, mask in forced.items():
            F[h] = F.get(h, 0) | mask
        routes.update(marked)  # only q may originate these
    return tuple(Case(h, T.get(h, 0), F.get(h, 0), tuple(sorted(routes.get(h, ()))))
                 for h in CASES if h not in failed)


def finish(local, q=1):
    if not isinstance(q, int) or q not in SITES:
        raise ValueError("bad mark source")
    sent = [{s: contributions(s, part, q)} for s, part in enumerate(local)]
    return State(q, tuple(assemble(inbox) for inbox in delivered(sent)))


def prepare(x, m, y, q=1):
    """Two axial rounds per view, then two four-round axial broadcasts."""
    return finish(resolve(prefix(x, m, y)), q)


def emit(q, z, value, mark):
    sent = [{} for _ in SITES]
    sent[q]["mark"] = mark
    if (z, value) != (None, None):
        if not isinstance(z, int) or z not in SITES or value not in (0, 1):
            raise ValueError("one site and one bit or (None, None)")
        sent[z]["site"] = z
        sent[z]["bit"] = value
    return sent


def survives(case, z, value):
    if value is None:
        return True
    if value:
        return bool(case.T & (1 << z))
    return not (case.F & (1 << z))


def enables(case, d, z, value):
    return any(target == d and (value != 0 or crossing != z)
               for crossing, target in case.routes)


def gate(d, records, inbox):
    z, value = inbox.get("site"), inbox.get("bit")
    conflict, enabled = True, False
    for case in records:
        if survives(case, z, value):
            conflict = False
            enabled |= enables(case, d, z, value)
    # A payload of zero travels as a real mark. The enable wire is separate.
    return conflict, enabled, inbox["mark"] if enabled else None


def delivery(state, z, value, mark=1, diagonal=False):
    sent = emit(state.q, z, value, mark)
    arrived = delivered(sent, diagonal)
    # No output gate opens before the deadline. Only the examiner pools sites.
    outputs = [gate(d, state.at[d], arrived[d]) for d in SITES]
    assert all(c == outputs[0][0] for c, _, _ in outputs)
    return outputs[0][0], tuple((d, payload) for d, (_, on, payload)
                                 in enumerate(outputs) if on)


def response(state, z, value, mark=1, diagonal=False):
    """Return conflict and the indices where the mark arrived, even for zero."""
    conflict, marked = delivery(state, z, value, mark, diagonal)
    return conflict, tuple(d for d, payload in marked)


# Everything below belongs to the examiner.
WD = (0, 7)  # up-left and down
NL = (2, 3)  # up-right and left


def case_at(state, h, d=0):
    return next(c for c in state.at[d] if c.h == h)


def copy_F(state, donor, h, z, sites=SITES):
    """Transfer a single F bit without changing any T or surviving q path."""
    def transfer(d, c):
        if c.h != h or d not in sites:
            return c
        change = (c.F ^ case_at(donor, h, d).F) & (1 << z)
        return c._replace(F=c.F ^ change)
    return State(state.q, tuple(tuple(transfer(d, c) for c in records)
                                 for d, records in enumerate(state.at)))


def arrival_check(state, diagonal):
    # Check *every* source and round against the geometric metric, including
    # the two four-round preparation broadcasts on the axial graph.
    sources = [{s: True} for s in SITES]
    rounds = list(broadcast(sources, diagonal))
    deadline = 2 if diagonal else 4
    assert len(rounds) == deadline + 1
    for r, board in enumerate(rounds):
        for d, site in enumerate(board):
            assert set(site) == {s for s in SITES if distance(s, d, diagonal) <= r}

    def observe(bit, mark):
        return list(broadcast(emit(state.q, 10, bit, mark), diagonal))

    dark, light, changed = observe(0, 1), observe(1, 1), observe(0, 0)
    for r in range(deadline + 1):
        for d in SITES:
            assert (dark[r][d] != light[r][d]) == (distance(10, d, diagonal) <= r)
            assert (dark[r][d] != changed[r][d]) == (distance(state.q, d, diagonal) <= r)
    assert distance(10, 0, diagonal) == deadline
    assert [gate(0, state.at[0], board[-1][0]) for board in (dark, light)] == [
        (False, True, 1), (False, False, None)]
    return dict(deadline=deadline, dark_at_0=[b[0].get("bit") for b in dark],
                light_at_0=[b[0].get("bit") for b in light],
                first_mark_at_0=next(r for r, b in enumerate(dark) if "mark" in b[0]))


def trials():
    # Expected original destination indices from contact.json and dark.json.
    # None is conflict. A compatible empty mark set is tested separately.
    known = {
        0x02af: ((0,), (2,)), 0x08af: ((2,), (0,)), 0x012f: ((0, 5), None),
        0x0aaf: ((0, 2), (0, 2)), 0x02ad: ((0,), (2,)), 0x0aad: ((0,), (2,)),
        0x3020: ((5,), (13,)), 0x7020: ((5, 13), (13,)),
    }
    rows, states = {}, {}
    for x, (dark, light) in known.items():
        m, y, z = (0x005f, 0x208f, 10) if x < 0x1000 else (0x0b03, 0xa0f0, 8)
        states[x] = state = prepare(x, m, y)
        assert all(data == state.at[0] for data in state.at)
        silent = tuple(sorted(set(dark) | set(light or ())))
        for site, value, expected in ((z, 0, dark), (z, 1, light), (None, None, silent)):
            for graph in (False, True):
                for mark in (0, 1, "amber", "violet"):
                    result = delivery(state, site, value, mark, graph)
                    assert result == (expected is None, tuple((d, mark) for d in expected or ()))
        rows[f"{x:04x}"] = dict(z=z, dark=dark, light=light, silence=silent)

    for x, expected in ((0x02ad, (0,)), (0x0aad, (0, 2))):
        assert response(states[x], 14, 1) == (False, expected)
        rows[f"{x:04x}"]["light_at_14"] = expected
    for x in (0x3020, 0x7020):
        _, targets = response(states[x], 8, 0)
        assert {d % 4 for d in targets} == {1}

    state = states[0x02af]
    same = emit(1, 1, 1, 0)
    assert same[1] == {"site": 1, "bit": 1, "mark": 0}
    assert all(not signals for s, signals in enumerate(same) if s != 1)
    assert delivery(state, 1, 1, 0) == (False, ((0, 0), (2, 0)))
    assert delivery(state, 1, 0, 0) == (True, ())
    for malformed in ((0, None), (None, 0), (16, 0), (0, 2), (-1, 1)):
        try:
            response(state, *malformed)
        except ValueError:
            continue
        raise AssertionError("bad sample reached the gate")
    empty, broken = prepare(0, 0, 0), prepare(1, 0, 0)
    assert response(empty, None, None) == response(empty, 1, 0) == (False, ())
    assert response(empty, 1, 1) == response(broken, None, None) == (True, ())
    full = prepare(65535, 65535, 65535)
    # Here the case can survive darkness where a particular mark path cannot.
    assert response(full, None, None) == (False, (0, 1, 2, 4, 5, 6, 12, 13, 14))
    assert response(full, 3, 0) == (False, (1, 4, 5, 6, 12, 13, 14))
    return states, full, dict(
        named=rows, named_null="conflict", payloads=[0, 1, "amber", "violet"],
        same_site_input=same[1], same_site_result=delivery(state, 1, 1, 0),
        empty_silence=response(empty, None, None),
        broken_silence=response(broken, None, None),
        full_dark_at_3=response(full, 3, 0),
        axial=arrival_check(state, False), diagonal=arrival_check(state, True))


def effect(states):
    row = {}
    for x, state in zip(("3020", "7020"), states):
        wd = next((c for c in state.at[13] if c.h == WD), None)
        row[x] = dict(F8=None if wd is None else int(bool(wd.F & (1 << 8))),
                      WD_possible=wd is not None,
                      dark=delivery(state, 8, 0, "amber"),
                      light=delivery(state, 8, 1, "amber"))
    return row


def interventions(states, full):
    films = (0x3020, 0x7020)
    nodes = [prefix(x, 0x0b03, 0xa0f0) for x in films]
    local = [resolve(n) for n in nodes]
    original = [states[x] for x in films]
    # Up-left at 9 visits X[14], M[9], Y[4], then 3. The other path
    # supplying Y[4] is down at 0, landing at 8. Verify no other singleton
    # forces site 8. The raw pair is present in *both* starts.
    assert [shift(9, 0, t-1) for t in range(4)] == [14, 9, 4, 3]
    assert [shift(0, 7, t-1) for t in range(4)] == [12, 0, 4, 8]
    assert [((WD, 0) in p[9].absent) for p in nodes] == [True, False]
    assert all((WD, 0) in p[9].needs for p in nodes)
    assert [r[9].suppliers[WD, 0] for r in local] == [(False, True), (True, True)]
    assert [[a for a in SITES if contributions(a, r[a], 1)[1].get(WD, 0) & (1 << 8)]
            for r in local] == [[9], []]

    def exchange_survivors(b):
        # Exchange only the two flags at this particular stored requirement.
        left, right = (r[9].suppliers for r in local)
        k = (WD, b)
        assert left[k] != right[k]
        left[k], right[k] = right[k], left[k]
        changed = [finish(r) for r in local]
        left[k], right[k] = right[k], left[k]
        restored = [finish(r) for r in local]
        assert restored == original
        return changed, restored

    changed, restored = exchange_survivors(0)
    control, _ = exchange_survivors(9)  # M[9], singleton destination 1 or pair
    assert control == original
    swapped = [copy_F(s, d, WD, 8) for s, d in zip(original, reversed(original))]
    reset = [copy_F(s, d, WD, 8) for s, d in zip(swapped, original)]
    assert swapped == changed and reset == restored == original
    for s, d, new in zip(original, reversed(original), changed):
        assert response(new, 8, 0) == response(d, 8, 0) != response(s, 8, 0)
        assert response(new, 8, 1) == response(s, 8, 1)
        # Changing only the local wire at 13 is sufficient. At 5 alone it
        # does nothing to this output. All comparisons use the same mark.
        for sites, expected in (((13,), new), ((5,), s)):
            probe = copy_F(s, d, WD, 8, sites)
            assert delivery(probe, 8, 0, "amber") == delivery(expected, 8, 0, "amber")

    # In contrast, transfer the actual W availability at 9 in WD, affecting
    # all its uses. Removing it at 7020 leaves X[14] with no supplier.
    assert (WD, 2) in nodes[1][9].needs and local[1][9].suppliers[WD, 2] == (True, False)
    for n in nodes:
        n[9].absent.symmetric_difference_update({(WD, 0)})
    global_swap = [finish(resolve(n)) for n in nodes]
    for n in nodes:
        n[9].absent.symmetric_difference_update({(WD, 0)})
    assert [finish(resolve(n)) for n in nodes] == original
    assert response(global_swap[1], 8, 1) == (True, ())
    assert response(swapped[1], 8, 1) == (False, (13,))

    # Unblock the same NL case under dark at 10, with and without a second
    # source of site 2. Use a zero F bit from the all-lit prefix.
    masked = {}
    for x in (0x02af, 0x0aaf):
        s = states[x]
        altered = copy_F(s, full, NL, 10)
        assert altered != s and copy_F(altered, s, NL, 10) == s
        def providers(machine):
            return [c.h for c in machine.at[2] if survives(c, 10, 0) and enables(c, 2, 10, 0)]
        before, after = providers(s), providers(altered)
        assert NL not in before and NL in after
        assert (response(altered, 10, 0) == response(s, 10, 0)) == (x == 0x0aaf)
        masked[f"{x:04x}"] = dict(site2_before=before, site2_after=after,
                                  dark_before=response(s, 10, 0), dark_after=response(altered, 10, 0))

    return dict(original=effect(original), Y4_survivors_or_F8=effect(swapped),
                Y4_suppliers=[r[9].suppliers[WD, 0] for r in local],
                Y4_exchange_equals_F8=changed == swapped,
                restored=effect(restored), M9_control_unchanged=control == original,
                WD_W9_availability=effect(global_swap), NL_F10_masking=masked)


def rival(states):
    # A designer-supplied bit code, local at each output after four axial
    # rounds from sensor 14. The rule ignores z. Include silence explicitly.
    def bit_reader(bits, z, value):
        arrived = delivered(emit(1, z, value, "amber"))
        return False, tuple((d, arrived[d]["mark"]) for d in SITES
                            if (d == 5 and arrived[d].get("bit") != 1)
                            or (d == 13 and (arrived[d].get("bit") != 0 or bits[d][14])))

    # Follow-up after seeing that the site-blind rule fails at 0. The two
    # starts can still be indexed by b for all 33 stimuli. Supply each local
    # truth table from the original gate outputs. This is a rival route, not
    # an independent check on the truth of the responses.
    stimuli = [(None, None)] + [(s, bit) for s in SITES for bit in (0, 1)]
    table = [{} for _ in SITES]
    for b, x in enumerate((0x3020, 0x7020)):
        for z, v in stimuli:
            conflict, sites = response(states[x], z, v)
            for d in SITES:
                table[d][b, z, v] = conflict, d in sites

    def lookup(d, b, inbox):
        c, on = table[d][b, inbox.get("site"), inbox.get("bit")]
        return c, on, inbox["mark"] if on else None

    rows = {}
    for x in (0x3020, 0x7020):
        sent = [{} for _ in SITES]
        sent[14][14] = (x >> 14) & 1
        bits = delivered(sent)
        s = states[x]
        for z, value in ((8, 0), (8, 1), (None, None)):
            assert bit_reader(bits, z, value) == delivery(s, z, value, "amber")
        assert bit_reader(bits, 0, 1) != delivery(s, 0, 1, "amber")
        for z, v in stimuli:
            arrived = delivered(emit(1, z, v, "violet"))
            for d in SITES:
                assert lookup(d, bits[d][14], arrived[d]) == gate(d, s.at[d], arrived[d])
        rows[f"{x:04x}"] = dict(b=bits[0][14], light_at_0=delivery(s, 0, 1, "amber"),
                               site_blind_light_at_0=bit_reader(bits, 0, 1),
                               supplied_table_agreements=len(stimuli))
    return rows


if __name__ == "__main__":
    states, full, results = trials()
    results["interventions"] = interventions(states, full)
    results["one_bit_rival"] = rival(states)
    print(json.dumps(results, indent=2, sort_keys=True))
