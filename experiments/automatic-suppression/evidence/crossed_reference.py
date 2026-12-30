"""Independent calculation for agenda/automatic-suppression/crossed.md.

Run python3 -ISB crossed_reference.py. The ten undirected loads are stored
in half units since no more than three sites can pulse in these contacts.
All contributions and signed drives, including those printed, are in eighths.
"""
import json
from itertools import combinations
from typing import NamedTuple


SITES = "XYRCD"
EDGES = tuple(a + b for a, b in combinations(SITES, 2))
ROWS = {a: {e.replace(a, ""): e for e in EDGES if a in e} for a in SITES}
ADMITS = ("", "X", "Y", "XY")
TAIL = ["RC"] + "XRC YRC XRD YRD XCD YCD".split() * 3 + ["XRD", "YRD"]
N = 24


class State(NamedTuple):
    active: str
    loads: dict[str, int]


def weights(s, site, sources):
    row = ROWS[site]
    total = sum(s.loads[e] for e in row.values())
    return [total - 4 * s.loads[row[b]] for b in sources if b != site]


def contact(s, high="", mid="", hold=(), cut="", log=None):
    # Every test uses the old state. A cut affects only R's input.
    active = ""
    for a in SITES:
        seen = s.active.replace(cut, "") if a == "R" and cut else s.active
        d = sum(weights(s, a, seen))
        if a in mid and log is not None:
            log.append(d)
        if a in high or (a in mid and d > 0):
            active += a
    assert len(active) <= 3
    loads = s.loads.copy()
    for a, b in combinations(active, 2):
        if a + b not in hold:
            loads[a + b] += 2 // (len(active) - 1)
    return State(active, loads)


def prepare(h):
    x, y = map(int, h)
    counts = dict(XR=26, YR=26, RC=29, RD=25, XC=21-2*x, XD=33+2*x,
                  YC=21-2*y, YD=33+2*y, XY=0, CD=0)
    s = State("", dict.fromkeys(EDGES, 0))
    for pair, n in counts.items():
        for _ in range(n):
            s = contact(s, pair)
    assert s.loads == {e: 2 * n for e, n in counts.items()}
    return contact(s)


class Read(NamedTuple):
    steps: list[State]
    drives: list[int]

    @property
    def pulses(self):
        return [s.active for s in self.steps[1:]]

    @property
    def final(self):
        return self.drives[-1]


def read(s, admit="XY", hold3=(), hold5=(), cut="", early=None):
    log = []
    one = contact(s, "C")
    two = contact(one, "D", admit, log=log)
    three = contact(two, "R" if early else "", "XYR" if early is None else "XY",
                    hold=hold3, log=log)
    four = contact(three, mid="XY", log=log)
    five = contact(four, "XY", "R", hold=hold5, cut=cut, log=log)
    return Read([one, two, three, four, five], log)


def tail(s):
    for high in TAIL:
        s = contact(s, high)
        yield s


def complete(trial):
    return list(tail(trial.steps[-1]))[-1]


def probes(s):
    return [read(s, a) for a in ADMITS]


def drives(trials):
    return [t.final for t in trials]


def record_change(changes, b, t, value):
    if not changes or changes[-1][-1] != value:
        changes.append([b, t, value])


def continues(before, after):
    # With equal pulse sets at corresponding stages, the added loads are
    # identical. The next pair of blocks therefore differs by the same
    # vector of loads. Every intermediate drive is linear in those loads
    # at fixed inputs. A drift further into its current half-line keeps
    # its decision, including a stationary tie. Apply in contact order,
    # first to the joint path, then to the fresh probes at its cuts.
    return before.pulses == after.pulses and all(
        new >= old if old > 0 else new <= old
        for old, new in zip(before.drives, after.drives, strict=True))


def sweep(start, h):
    s = start
    boundary, changes, early, increments = [], [], [], []
    failures, checked = [], 0
    after_read = []
    previous = None
    for b in range(N):
        joint = read(s)
        path = [s, *joint.steps, *tail(joint.steps[-1])]
        assert len(path) == 27
        current = []
        for t, snapshot in enumerate(path):
            if t == 26 and b < N - 1:
                continue  # This is the next block's opening boundary.
            trials = probes(snapshot)
            if t < 26:
                current.extend(trials)
            if t == 0 and b < 3:
                boundary.append(drives(trials))
            if t == 26:
                boundary.append(drives(trials))
            outputs = "".join(str(int("R" in p.pulses[-1])) for p in trials)
            record_change(changes, b, t, outputs)
            record_change(early, b, t, int("R" in trials[-1].pulses[1]))
            if h == "11" and (b > 0 or t >= 5):
                u, v = weights(snapshot, "R", "XY")
                after_read.append([u, v, u + v, *drives(trials)[1:]])
            for admit, p in zip(ADMITS, trials, strict=True):
                signals = "".join(a for a, bit in zip("XY", h) if a in admit and bit == "1")
                swapped = "".join(a for a, other in (("X", "Y"), ("Y", "X")) if other in signals)
                two, three, four, _ = p.pulses
                if (two != signals + "D" or three.replace("R", "") != swapped
                        or four != signals or (signals and "R" not in three)):
                    failures.append([b, t, admit, p.pulses])
                checked += 1
        if b == N - 1:
            stable = all(continues(p, q) for p, q in zip(previous, current, strict=True))
        previous = current
        end = path[-1]
        delta = [new - old for site, row in (("X", "CDRY"), ("Y", "CDRX"), ("R", "XYCD"))
                 for new, old in zip(weights(end, site, row), weights(s, site, row))]
        if not increments or increments[-1][1] != delta:
            increments.append([b, delta])
        s = end
    result = dict(boundary_drives=boundary, response_changes=changes,
                  joint_third_R_changes=early, row_increment_changes=increments,
                  probe_count=checked, signal_or_swap_failures=len(failures),
                  last_two_blocks_certify_continuation=stable)
    if failures:
        result["first_failure"] = failures[0]
    if h == "11":
        names = ("weight_X", "weight_Y", "sum", "X_only", "Y_only", "joint")
        result["ranges_after_first_read"] = {
            label: [min(col), max(col)] for label, col in zip(names, zip(*after_read))}
    return result


def follow(trial):
    s = complete(trial)
    return [trial.final, weights(s, "R", "XY"), drives(probes(s))]


def controls(starts):
    first = starts["11"]
    second = complete(read(first))
    options = dict(joint={}, no_third_write=dict(hold3=("XR", "YR", "XY")),
                   no_third_RX_RY=dict(hold3=("XR", "YR")), no_third_XY=dict(hold3=("XY",)),
                   no_last_X=dict(cut="X"), no_last_Y=dict(cut="Y"),
                   admit_X=dict(admit="X"), admit_Y=dict(admit="Y"))
    variants = {}
    for name, args in options.items():
        p = read(second, **args)
        variants[name] = [p.pulses, p.final]
    # Delta from separate.md. Hold the same two edges on all four copies.
    mixed = []
    for hold in ((), ("XR", "YR")):
        d = [read(second, a, hold3=hold).final for a in ADMITS]
        mixed.append([d, d[3] - d[1] - d[2] + d[0]])
    # With neither actual signal, vary only R's third pulse. Compare
    # the entire state starting at the next contact, on changed copies.
    same = True
    for start in starts.values():
        s = start
        for _ in range(N + 1):
            same &= read(s, "", early=False).steps[3:] == read(s, "", early=True).steps[3:]
            s = complete(read(s))
    return dict(second_11=variants, second_11_drives_and_delta_with_then_without_third_R_write=mixed,
                no_first_RX_RY_at_five=follow(read(first, hold5=("XR", "YR"))),
                only_Y_on_opening_11=follow(read(first, "Y")),
                only_X_after_joint_11=follow(read(second, "X")),
                cut_X_on_first_read={h: follow(read(s, cut="X")) for h, s in starts.items()},
                no_admissions_same_from_four_regardless_of_third_R=same)


def main():
    starts = {h: prepare(h) for h in ("00", "01", "10", "11")}
    return dict(units="eighths", blocks=N, admission_order=["neither", "X", "Y", "both"],
                boundary_drives_after=[0, 1, 2, N],
                changes_at="[complete blocks, further contacts, new value] for fresh probes",
                row_increment_changes_at="[blocks already completed, X(CDRY) Y(CDRX) R(XYCD)]",
                ordinary={h: sweep(s, h) for h, s in starts.items()},
                second_11_format="[active sets at contacts 2-5, last drive]",
                other_controls_format="[last drive, next R(XY), next four drives]",
                controls=controls(starts))


if __name__ == "__main__":
    print(json.dumps(main(), sort_keys=True))
