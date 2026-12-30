"""Run the two finite programs on the unmodified one-machine interpreter.

Programs have no access to these checks, event records or scheduling choices.
A pulse sent on an unwired outlet is an observable level, not another input.
"""
from itertools import product
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from programs import (BLANK, HOST_HASH, NAMES, OTHER, OUTSIDE, TABLE_PROGRAMS,
                      TABLES, finished, fresh, take)
from histories import HISTORIES, record


def alone(host, who, triple, first, replacement="0"):
    letters = [("out", triple), ("peer", replacement)]
    for pin, data in (letters[::-1] if first else letters):
        host.offer(who, pin, data)
    events = [take(host, who) for _ in range(4)]
    assert [e.incoming for e in events if e.incoming] == (letters[::-1] if first else letters)
    assert all(e.to is None for e in events)
    return [e.send for e in events if e.send], events


def local(job):
    a, b = TABLE_PROGRAMS[job].values()
    assert a.rows.keys() == b.rows.keys() and a.receive == b.receive and a.start == b.start
    differences = [k for k in a.rows if a.rows[k] != b.rows[k]]
    (d,) = differences
    assert d[0][0] == "C"
    controls = {k[0] for k in a.rows}
    counts = {}
    for who, rule in zip(NAMES, TABLES[job], strict=True):
        visited = set()
        program = TABLE_PROGRAMS[job][who]
        assert all(r.write == BLANK and r.move == 0 for r in program.rows.values())
        samples = 0
        for s, m, triple, first in product("01", "01", OUTSIDE, (False, True)):
            host = fresh(job, False, who)
            if s == "1":
                alone(host, who, "101", False)
            assert finished(host) == s
            sent, events = alone(host, who, triple, first, m)
            assert sent == [("pulse", triple[1+int(s)]), ("share", s)]
            assert finished(host) == rule[int(m+s+triple[0], 2)]
            visited.update((e.before, e.symbol, e.incoming) for e in events)
            samples += 1
        assert visited == set(program.rows)
        counts[who] = dict(rows_used=len(visited), cases=samples)
    return dict(controls=len(controls), ready=sorted(c for c in controls if c[0]=="R"),
                receive=sorted(a.receive), rows=len(a.rows), checked=counts,
                changed_row=d[0], A_next=a.rows[d].state, B_next=b.rows[d].state)


def edit_head(host, who, how):
    """Optionally change, or change then restore, the peer letter before use."""
    ((pin, actual),) = host.view(who)[2]
    assert pin == "peer"
    other = str(1-int(actual))
    seen = [actual]
    edits = {"flip": [other], "restore": [other, actual], None: [],
             "0": ["0"], "1": ["1"]}
    for value in edits[how]:
        host.change(who, "peer", value)
        ((kind, read),) = host.view(who)[2]
        assert kind == "peer" and read == value
        seen.append(read)
    assert take(host, who).incoming == ("peer", seen[-1])
    return "".join(seen)


def contact(host, triple, first=None, target=None, edit=None):
    """One controlled execution. At most one participant takes its peer first."""
    old = finished(host)
    order = NAMES if first is None else (OTHER[first], first)
    changes, pulses = {}, {}

    def read_peer(who):
        changes[who] = edit_head(host, who, edit if who == target else None)
        assert changes[who][0] == old[NAMES.index(OTHER[who])]

    if first is None:
        for who in order:
            host.offer(who, "out", triple)
    for who in order:
        if who == first:
            read_peer(who)
        if first is not None:
            host.offer(who, "out", triple)
        e = take(host, who)
        assert e.incoming == ("out", triple) and e.to is None
        assert e.send == ("pulse", triple[1+int(old[NAMES.index(who)])])
        pulses[who] = e.send[1]
        sent = take(host, who)
        assert sent.send == ("share", old[NAMES.index(who)])
        assert sent.to == (OTHER[who], "peer")
    for who in NAMES:
        if who != first:
            read_peer(who)
        assert take(host, who).after.startswith("R")
    return dict(before=old, pulse="".join(pulses[w] for w in NAMES),
                peer_at_A=changes["A"], peer_at_B=changes["B"], after=finished(host))


def separate(host, triple, first):
    before = finished(host)
    for who in host.names:
        host.unwire(who, "share")
    return independent(host, triple, first, before)


def independent(host, triple, first, before):
    assert not host.wires and finished(host) == before
    pulses = ""
    for who, s in zip(host.names, before, strict=True):
        sent, _ = alone(host, who, triple, first)
        assert sent == [("pulse", triple[1+int(s)]), ("share", s)]
        pulses += sent[0][1]
    return pulses


def cuts(job, word):
    results = {}
    for joined in (True, False):
        mode = "both" if joined else "apart"
        reference = record(job, word, mode)
        rows = {}
        for triple, first in product(OUTSIDE, (False, True)):
            host = fresh(job, joined)
            for i, x in enumerate(word):
                expected = reference["steps"][i]
                if joined:
                    pulse = contact(host, x+"01", NAMES[i % 2] if first else None)["pulse"]
                else:
                    pulse = independent(host, x+"01", first, expected["old"])
                assert pulse == expected["pulse"] and finished(host) == expected["after"]
            state = finished(host)
            pulse = (separate(host, triple, first) if joined
                     else independent(host, triple, first, state))
            assert pulse == "".join(triple[1+int(s)] for s in reference["cut"])
            assert rows.setdefault(triple, pulse) == pulse
        results[mode] = dict(cut=state, fresh_pulses=rows, orders_per_offer=2)
    return results


def interventions(job, word, at):
    ordinary = record(job, word)
    start = ordinary["steps"][at-1]["old"]
    assert job in ("adjacent", "runs") and len(word) == at+1
    changes = (None, "0", "1", "flip", "restore")
    rows = []
    for d, r in product(changes, repeat=2):
        variants = []
        for first in (False, True):
            host = fresh(job)
            for x in word[:at-1]:
                contact(host, x+"01")
            assert finished(host) == start
            out = contact(host, word[at-1]+"01", "B" if first else None, "B", d)
            back = contact(host, word[at]+"01", "A" if first else None, "A", r)
            passed, returned = out["peer_at_B"], back["peer_at_A"]
            assert out["after"] == back["before"] == "1"+str(1-int(passed[-1]))
            assert returned[0] == back["before"][1]
            after = (str(1-int(returned[-1]))+"0" if job == "adjacent"
                     else returned[-1]+"1")
            assert finished(host) == after
            pulse = separate(host, "001", first)
            assert pulse == after
            if d in (None, "restore") and r in (None, "restore"):
                assert pulse == ordinary["cut"]
            if d == "flip" and r == "flip":
                assert pulse == ordinary["cut"]
            if (d, r) in (("flip", None), (None, "flip")):
                assert pulse[0] != ordinary["cut"][0]
            if d == "flip" and r == str(1-int(start[0])):
                assert pulse == ordinary["cut"] and returned[0] != returned[-1]
            variants.append(dict(edit_out=d, edit_return=r, at_B=passed, via=out["after"],
                                 at_A=returned, cut=after, next_pulse=pulse))
        assert variants[0] == variants[1]
        rows.append(variants[0])
    return dict(before=start, outward_at=at, orders_per_case=2, cases=rows)


def omit_sixth(prefix, omit, overlap=False):
    """Two interleaved histories of progress. Only the examiner numbers contacts."""
    word = prefix+"010"
    host = fresh("runs")
    for x in prefix:
        contact(host, x+"01")
    log = []
    pulses, deliveries = {u: "" for u in NAMES}, {u: [] for u in NAMES}
    offered, sent = dict.fromkeys(NAMES, 5), dict.fromkeys(NAMES, 5)
    pending = {u: [] for u in NAMES}  # independent examiner tags, never transmitted

    def step(u, allow_wait=False):
        if allow_wait and not host.enabled(u):
            assert host.step(u) is None
            log.append(dict(who=u, waiting=True))
            return
        e = take(host, u)
        row = dict(who=u, before=e.before, incoming=e.incoming,
                   send=e.send, to=e.to, after=e.after)
        if e.send and e.send[0] == "pulse":
            pulses[u] += e.send[1]
        if e.send and e.send[0] == "share":
            sent[u] += 1
            if e.to:
                assert e.to == (OTHER[u], "peer")
                pending[OTHER[u]].append((sent[u], e.send[1]))
        if e.incoming and e.incoming[0] == "peer":
            source, value = pending[u].pop(0)
            assert e.incoming[1] == value
            deliveries[u].append([6+len(deliveries[u]), source, value])
        log.append(row)

    def begin(u):
        assert host.view(u)[0][0] in ("R", "D") and not host.view(u)[2]
        host.offer(u, "out", word[offered[u]]+"01")
        offered[u] += 1

    def finish(u):
        step(u)
        step(u)
        assert host.view(u)[0].startswith("R")

    # At six, consume both outside offers. Omit only A's outgoing transmission.
    for u in NAMES:
        begin(u)
        step(u)
    if omit:
        host.unwire("A", "share")
    step("A")
    if omit:
        host.wire("A", "share", "B", "peer")
    step("B")
    finish("A")
    if omit:
        assert not host.enabled("B") and host.view("B")[0].startswith("W")
    if not overlap:
        assert not omit
        finish("B")
    checkpoints = [{u: host.view(u) for u in NAMES}]
    # In both overlap runs use the identical attempted step and offer schedule.
    for j in (7, 8):
        begin("A")
        if not overlap:
            begin("B")
        step("A")
        step("A")
        if overlap:
            # Finish the previous contact and try to accept the following peer bit.
            # At eight, an earlier peer-first contact can need only its final commit.
            step("B")
            step("B")
            if j == 7:
                step("B", allow_wait=True)
            begin("B")
        step("B")
        step("B")
        finish("A")
        if not overlap:
            finish("B")
        elif j == 8:
            step("B", allow_wait=True)  # last commit if possible
        checkpoints.append({u: host.view(u) for u in NAMES})
    assert set(offered.values()) == set(sent.values()) == {8}
    assert not any(pending.values()) and all(not host.enabled(u) for u in NAMES)
    if omit:
        assert host.view("B")[0].startswith("W")
        assert [d[1] for d in deliveries["B"]] == [7, 8]
        assert pulses["A"][-1] == "0"
    else:
        reference = record("runs", word)
        assert finished(host) == reference["cut"]
        for i,u in enumerate(NAMES):
            assert pulses[u] == "".join(e["pulse"][i] for e in reference["steps"][5:])
    return dict(offers=offered, pulses_from_six=pulses, received=deliveries,
                snapshots=checkpoints, events=log)


def losses(prefix):
    ordinary, lost, restored = [omit_sixth(prefix, switch, True) for switch in (False, True, False)]
    assert restored == ordinary
    assert [e["who"] for e in ordinary["events"]] == [e["who"] for e in lost["events"]]
    drained = omit_sixth(prefix, False)
    for field in ("offers", "pulses_from_six", "received"):
        assert drained[field] == ordinary[field]
    def first_change(a, b):
        return next((i for i, (x,y) in enumerate(zip(a,b), 6) if x != y), None)
    ordinary_b, lost_b = [[d[2] for d in rec["received"]["B"]] for rec in (ordinary,lost)]
    change = first_change(ordinary_b, lost_b)
    changes = {u: first_change(ordinary["pulses_from_six"][u], lost["pulses_from_six"][u])
               for u in NAMES}
    if prefix == "00111":
        # With old B low and mark high, either delivered level sets B high.
        assert change == 7 and changes == {"A": None, "B": None}
    else:
        assert prefix == "01101" and change == 6 and changes == {"A": 8, "B": 7}
    return dict(ordinary=ordinary, one_send_lost=lost, fresh_restoration_matches=True,
                first_wrong_source_B=6, first_changed_level_B=change,
                first_changed_pulse=changes)


def main():
    return dict(host_sha256=HOST_HASH,
                tables={j: local(j) for j in TABLES},
                cuts={w: cuts(j, w) for j in HISTORIES for w in HISTORIES[j]},
                head_letter_sequence="actual, then each replacement before consumption",
                changes={w: interventions(j, w, at)
                         for j, at in (("adjacent",5), ("runs",6)) for w in HISTORIES[j][:2]},
                received_fields=["recipient contact", "sender contact", "level"],
                loss={w: losses(w) for w in ("00111", "01101")})


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Leave assertions on")
    print(json.dumps(main(), indent=2))
