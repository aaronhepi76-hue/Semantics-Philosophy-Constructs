"""Replay named discovery examples only. Run python3 -ISB interventions.py.

All bit strings run left to right in site, parent (P,Q) or line (PP,PQ,QP,QQ)
order. A slash separates p from r. Times are zero based. A state at time t
precedes read t, with 64 the final boundary. Null means no difference seen.
"""
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from reference import FourReplay, reference

LINES = ("PP", "PQ", "QP", "QQ")
OFFERS = ((0, 1), (1, 0), (0, 0), (1, 1))


def bits(values):
    return "".join(map(str, values))


def acts(lives):
    return bits(l.act for l in lives)


def maps(state):
    return bits(state.p) + "/" + bits(state.r)


def local(state):
    return state.s[0], state.p[0], state.r[0]


def first(rows):
    return next((t for t, row in enumerate(zip(*rows)) if len(set(row)) > 1), None)


def inventory(starts):
    pairs = [list(zip(s.p, s.r)) for s in starts]
    joint = [[row.count((p, r)) for p in (0, 1) for r in (0, 1)] for row in pairs]
    totals = [[sum(s.p), sum(s.r)] for s in starts]
    assert totals == [[c+d, b+d] for a, b, c, d in joint]
    return dict(maps=[maps(s) for s in starts], local=[pr[0] for pr in pairs],
                high=totals, joint=joint, equal_local=len({pr[0] for pr in pairs}) == 1,
                equal_high=totals.count(totals[0]) == 4, equal_joint=joint.count(joint[0]) == 4)


def founders(sim):
    """Rows of playback hold the marks fixed. Columns hold the schedules fixed."""
    controls = {}
    for mode, change, label in (("zero", True, "zero"), ("self", True, "self"),
                                ("ring", False, "fixed"), ("ring", True, "free")):
        pair = sim.founders(mode, change)
        controls[label] = dict(acts=acts(pair), s=[f.end.s for f in pair],
                               maps=[maps(f.end) for f in pair])
    pair = sim.founders()
    played = []
    for mark_source in pair:
        for schedule in pair:
            opts = dict(marks=mark_source.marks, clamp=schedule.states)
            replay = sim.life(0, **opts)
            held = sim.life(0, change=False, **opts)
            assert replay.states[:64] == held.states[:64]
            assert replay.incoming == held.incoming and replay.end.s == held.end.s
            assert replay.act == held.act and held.end[1:] == schedule.states[63][1:]
            assert all(a[1:] == b[1:] for a, b in zip(replay.states[:64], schedule.states))
            if mark_source is schedule:
                assert replay == schedule
            played.append(replay)
    controls["playback"] = dict(acts=acts(played), s=[l.end.s for l in played],
                                before63=[maps(l.states[63]) for l in played],
                                after63=[maps(l.end) for l in played])
    return controls, played


def paths(sim, c, age, parents=None, reset=False, details=None):
    """Check entire reset trajectories and fill gaps between the inspected ages."""
    trace = range(1, age+1) if reset or details is not None else ()
    for g, lives in enumerate(sim.path(c, age, parents=parents, reset=reset,
                                     trace_ages=trace), 1):
        if reset:
            assert lives.count(lives[0]) == 4
        if details is None:
            continue
        for key, rows in (("out", [l.pulses for l in lives]),
                          ("in", [l.incoming for l in lives]),
                          ("in0", [l.inputs() for l in lives]),
                          ("p0", [[st.p[0] for st in l.states] for l in lives]),
                          ("r0", [[st.r[0] for st in l.states] for l in lives]),
                          ("s", [[st.s for st in l.states] for l in lives])):
            if key not in details:
                t = first(rows)
                if t is not None:
                    details[key] = [g, t]
        if len({local(l.start) for l in lives}) > 1:
            details.setdefault("unequal_local_birth", g)
        if lives[0].act != lives[3].act:
            details.setdefault("diagonal_split", g)
    return lives


def exchanges(sim, c, age, lives):
    """Force incoming m at zero. Never force the receiver's stored state."""
    def run(start, **kw):
        return sim.life(age, start, change=bool(c & 1), **kw)

    def feed(recipient, seq):
        return run(recipient.start, inputs={0: seq})

    by_offer = {}
    for offer in OFFERS:
        variants = [run(l.start, offers=offer) for l in lives]
        for l, v in zip(lives, variants):
            assert v == l._replace(act=offer[l.act])
        by_offer[bits(offer)] = acts(variants)

    matrix, stores = [], []
    for recipient in lives:
        row = []
        for donor in lives:
            assert run(recipient.start, clamp=donor.states) == donor
            v = feed(recipient, donor.inputs())
            assert v.inputs() == donor.inputs() and v.marks == recipient.marks
            if recipient == donor:
                assert v == recipient
            if local(recipient.start) == local(donor.start):
                assert all(local(a) == local(b) for a, b in zip(v.states, donor.states))
                assert v.act == donor.act
            row.append(v)
        matrix.append(acts(row))
        stores.append([v.end.s[0] for v in row])

    tests = {}
    for i, j in ((0, 1), (0, 2), (0, 3), (1, 3), (2, 3)):
        a, b = lives[i], lives[j]
        if a.act == b.act:
            continue
        t = first((a.inputs(), b.inputs()))
        if local(a.start) == local(b.start):
            assert t is not None
        result = {}
        if t is not None:
            senders = [(-1-l.states[t].p[0]) % sim.n for l in (a, b)]
            result["first"] = [t, senders, [l.states[t].s[s] for l, s in zip((a,b), senders)],
                               [a.inputs()[t], b.inputs()[t]]]
            # Keep every other m prerecorded, even when the ring feeds back.
            result["flip_first_only"] = acts(
                feed(l, l.inputs()[:t] + (1-l.inputs()[t],) + l.inputs()[t+1:])
                for l in (a, b))
        # Ring free after editing just one birth bit, in both directions.
        singles = {}
        for field in ("p", "r"):
            for site in range(sim.n):
                if getattr(a.start, field)[site] == getattr(b.start, field)[site]:
                    continue
                variants = []
                for l in (a, b):
                    row = list(getattr(l.start, field))
                    row[site] ^= 1
                    variants.append(run(l.start._replace(**{field: tuple(row)})))
                singles[field + str(site)] = acts(variants)
        result["flip_one_birth_bit"] = singles
        tests[LINES[i] + "-" + LINES[j]] = result

    diagonal = lives[::3]
    recross = acts(run(a.start._replace(r=b.start.r)) for a in diagonal for b in diagonal)
    zero = [run(l.start, mode="zero") for l in lives]
    for i, a in enumerate(zero):
        for b in zero[i+1:]:
            if local(a.start) == local(b.start):
                assert local(a.end) == local(b.end)
    return dict(offers=by_offer, input_rows=matrix, input_s0=stores, disconnected=acts(zero),
                current_diagonal_recross=recross, contrasts=tests)


def target(sim, c, age, played):
    first_seen = {}
    lives = paths(sim, c, age, details=first_seen)
    t = first([l.inputs() for l in lives])
    arrival = None
    if t is not None:
        senders = [(-1-l.states[t].p[0]) % sim.n for l in lives]
        states = [l.states[t].s[i] for l, i in zip(lives, senders)]
        pulses = [l.inputs()[t] for l in lives]
        assert pulses == [s >> (sim.d - 1) for s in states]
        arrival = [t, senders, states, pulses]
    controls = {}
    for label, kw in (("free", {}), ("reset", dict(reset=True)),
                      ("zero", dict(parents=sim.founders("zero"))),
                      ("self", dict(parents=sim.founders("self")))):
        controls[label] = [acts(paths(sim, k, age, **kw)) for k in range(4)]
    assert controls["free"][c] == acts(lives)
    controls["playback_pairs"] = {
        label: acts(paths(sim, c, age, parents=(played[i], played[j])))
        for label, i, j in (("marks_P", 0, 1), ("marks_Q", 2, 3),
                            ("schedule_P", 0, 2), ("schedule_Q", 1, 3))}
    return dict(condition=c, generation=age, word=sim.word(lives), acts=acts(lives),
                first_seen=first_seen, starts=inventory([l.start for l in lives]),
                first_in0_this_life=arrival,
                end_s=[l.end.s for l in lives], end_maps=[maps(l.end) for l in lives],
                controls=controls, **exchanges(sim, c, age, lives))


def main():
    if not __debug__:
        raise RuntimeError("Replay checks require assertions")
    data = json.loads((HERE / "discovery.json").read_text())
    assert data["generations"] == [1, 4, 16, 64]
    samples = data["samples"]
    cases = []
    seen = set()
    for item in samples.values():
        spec = item["k"], *item["group"]
        if spec in seen:
            continue
        seen.add(spec)
        sim = FourReplay(*spec)
        words = reference(*spec)
        names = []
        choices = {}
        for label, x in samples.items():
            if (x["k"], *x["group"]) != spec:
                continue
            assert x["words"] == words
            names.append(label)
            if x["generation"] is not None:
                choices.setdefault((x["condition"], x["generation"]), []).append(label)
        # A second cell already printed in the equal_founder_totals sample. An exploratory
        # replay of these four lines, not a new search or an independent test.
        if "equal_founder_totals" in names:
            choices[3, 4] = ["equal_founder_totals_at_3_4"]
        founders_record, played = founders(sim)
        selected = []
        for (c, age), labels in choices.items():
            check = target(sim, c, age, played)
            assert check["word"] == words[c][1+data["generations"].index(age)]
            selected.append(dict(labels=labels, **check))
        cases.append(dict(names=names, k=sim.k, group=item["group"], founders=founders_record,
                          ancestral=inventory(sim.cross(sim.founders())), targets=selected))
    return dict(seed=230237, lines=LINES, group=data["group_order"],
                conditions=data["treatment_order"], joint_order=["00","01","10","11"],
                playback_order=["marks P schedule P", "marks P schedule Q",
                                "marks Q schedule P", "marks Q schedule Q"],
                conventions=["Site 0 first. Maps are p/r. Starts follow any birth flips.",
                             "Control arrays use condition order. Zero and self describe founders only.",
                             "Playback pairs hold the named factor fixed and vary the other P then Q.",
                             "Input rows are recipients, columns donors. Flip pairs use contrast order.",
                             "First is [read,senders,sender stores,pulses]. Missing first_seen means none through this age."],
                cases=cases)


if __name__ == "__main__":
    print(json.dumps(main(), separators=(",", ":")))
