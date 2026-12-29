"""Small physical examiner for shared reversing sites.

Only the examiner sees the word. A trial chooses actual wiring, extra
reversals, initial switch settings, line orientations and ordered samples.
The only cached answers concern a single site's physical trace.
"""

from functools import lru_cache
from itertools import combinations_with_replacement, product


def _wirings(lines, names, disjoint):
    """Generate each equality pattern once, including at unoperated sites."""
    def extend(wires, fresh):
        if len(wires) == len(lines):
            yield wires
            return
        part, _ = lines[len(wires)]
        # Integers stand for unoperated sites. Use the next unused integer
        # for a new site, or reuse any earlier one allowed by the wiring law.
        for site in (*names, *range(fresh + 1)):
            if any(prior == site and (disjoint or other == part)
                   for (other, _), prior in zip(lines, wires)):
                continue
            yield from extend(wires + (site,), fresh + (site == fresh))

    yield from extend((), 0)


def _samples(settings, start, deliveries, inverted):
    """Can the delivery queue be filled in order by the given deadlines?"""
    # An index denotes a holding interval between real reversals. It can
    # supply many distinct samples. Keep every reachable last sample index.
    reachable = {start}
    for bit, deadline in deliveries:
        reachable = {j for prev in reachable for j in range(prev, deadline + 1)
                     if settings[j] ^ inverted == bit}
        if not reachable:
            return False
    return True


@lru_cache(maxsize=32768)
def _possible(script, installed, extra, common):
    """Test a site with exactly this many extra reversals, anywhere."""
    for gaps in combinations_with_replacement(range(len(script) + 1), extra):
        trial = list(script)
        for gap in reversed(gaps):
            trial.insert(gap, "move")
        for initial in (0, 1):
            settings = [initial]
            transfer = 0
            queues = [[] for _ in installed]
            for event in trial:
                if event == "move":
                    settings.append(1 - settings[-1])
                elif event == "install":
                    transfer = len(settings) - 1
                else:
                    line, bit = event
                    queues[line].append((bit, len(settings) - 1))
            for signs in product((0,) if common else (0, 1), repeat=len(queues)):
                if all(_samples(settings, transfer if new else 0, queue, sign)
                       for new, queue, sign in zip(installed, queues, signs)):
                    return True
    return False


def _project(events, cut, site, lines):
    # Other sites' events can be erased here. Independently chosen local
    # insertions can be interleaved back into the original word, since each
    # affects just one site. Keep the installation boundary in every script.
    ranks = {line: i for i, line in enumerate(lines)}
    script = []
    for pos, event in enumerate(events):
        if pos == cut:
            script.append("install")
        if event[0] == "move":
            if event[1] == site:
                script.append("move")
        elif (event[1], event[2]) in ranks:
            script.append((ranks[event[1], event[2]], event[3]))
    if cut == len(events):
        script.append("install")
    return tuple(script), tuple(cut is not None and part != "A" for part, _ in lines)


def _joint(scripts, d, common):
    # Select the site of every real unreported reversal from a single
    # allowance. Unobserved sites need never use it. Each site's trial
    # searches all orders of its own reversals among the visible events.
    for number in range(d + 1):
        for sites in combinations_with_replacement(range(len(scripts)), number):
            if all(_possible(script, installed, sites.count(i), common)
                   for i, (script, installed) in enumerate(scripts)):
                return True
    return False


def forecast(events, d, common=True, disjoint=False, cut=None):
    """Return possible sources by (part, line), or None for joint conflict.

    A None member stands for any unoperated site. If cut is given, only A
    samples from reset. Other parts start after exactly cut visible events.
    """
    events = tuple(events)
    if type(d) is not int or d < 0:
        raise ValueError("need a nonnegative integer allowance")
    if type(common) is not bool or type(disjoint) is not bool:
        raise ValueError("common and disjoint must be booleans")
    if cut is not None and (type(cut) is not int or not 0 <= cut <= len(events)):
        raise ValueError("cut must be a visible prefix length")
    names, answers = {}, {}
    for pos, event in enumerate(events):
        match event:
            case ("move", str(site)) if site:
                names[site] = None
            case ("read", str(part), str(line), bit) if (
                    part and line and type(bit) is int and bit in (0, 1)):
                if cut is not None and part != "A" and pos < cut:
                    raise ValueError("delivery before installation")
                answers.setdefault((part, line), set())
            case _:
                raise ValueError(f"invalid event {event!r}")
    if not answers:
        return {}
    lines = tuple(answers)
    projected = {}
    for wires in _wirings(lines, names, disjoint):
        groups = {}
        for line, site in zip(lines, wires):
            groups.setdefault(site, []).append(line)
        scripts = []
        for site, group in groups.items():
            key = (site, tuple(group))
            if key not in projected:
                projected[key] = _project(events, cut, site, group)
            scripts.append(projected[key])
        if _joint(scripts, d, common):
            for line, site in zip(lines, wires):
                answers[line].add(site if site in names else None)
    if not answers[lines[0]]:
        return None
    return {line: frozenset(sites) for line, sites in answers.items()}


def _check():
    p = ("move", "P")
    x, z = ("A", "X"), ("B", "Z")
    x0, x1 = (("read", *x, bit) for bit in (0, 1))
    z0, z1 = (("read", *z, bit) for bit in (0, 1))
    assert forecast((), 0) == {}
    assert forecast((p, z0, z1), 0) == {z: {"P"}}
    assert forecast((p, z0, z1), 0, cut=1) is None
    assert forecast((x0, p, p, x0, x1, x0), 0) == {x: {"P"}}
    opposite = (x0, z1, p, x1, z0)
    assert forecast(opposite, 0) is None
    assert forecast(opposite, 0, common=False) == {x: {"P"}, z: {"P"}}
    assert forecast(opposite, 0, common=False, disjoint=True) is None
    fresh = {x: {None}, z: {None}}
    assert forecast((x0, z1), 0) == fresh        # two different sites
    assert forecast((x0, x1, z0, z1), 1) == fresh  # one shared site
    assert forecast((x0, x1, z0, z1), 1, disjoint=True) is None
    assert forecast((x0, x1, z0, z1), 1, cut=1) == fresh
    assert forecast((x0, x1, z0, z1), 1, cut=2) is None
    assert forecast((x0, x1, z0, z1), 2, cut=2) == fresh
    y0, y1 = (("read", "A", "Y", bit) for bit in (0, 1))
    assert forecast((x0, x1, y0, y1), 1) is None
    same_label = tuple(("read", part, "X", bit)
                       for part in ("A", "B", "C") for bit in (0, 1))
    assert forecast((p, *same_label), 0) == {(part, "X"): {"P"} for part in "ABC"}


if __name__ == "__main__":
    _check()
