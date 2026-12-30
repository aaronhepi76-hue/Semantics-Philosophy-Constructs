"""Can any state be identified by all simultaneous releases together?

Construct ordinary examples BEFORE varying any active input line. Geometry
is spelled out independently of the recipient's tables of movement masks.
An external mark is added to the later picture only, exactly as in the plan
at 7349f88 with controls from 01f3e90. Both orders of the six-bit example
at k=2 and the sixteen and forty-seven cases are included.

The keys of wires below are velocity indices. A wire specifies its source
by xy digits. Tests take their values from the activated lines only.
"""
from itertools import combinations, product

STEP = ("NW","N","NE","W","O","E","SW","S","SE")


def families(limits=()):
    sides = ("W", "N", "E", "S")
    corners = ("NW","NE","SW","SE")
    for bits in product((False,True), repeat=4):
        chosen = {s for s,b in zip(sides,bits) if b}
        if any(set(pair) <= chosen for pair in limits):
            continue
        available = [c for c in corners if chosen.isdisjoint(c)]
        for count in range(len(available)+1):
            for extra in combinations(available, count):
                yield tuple(sorted(chosen | set(extra)))


def scenes(shape, k):
    """w,h,old,new,added requirements. S denotes entry from the top."""
    w = 7
    h = 3 if shape == "short" else 7
    x = 1 if h == 3 else 3
    extras = {
        "S":(x,0), "N":(x,h-1), "E":(0,1), "W":(6,1),
        "SE":(0,0), "SW":(6,0), "NE":(0,h-1), "NW":(6,h-1)}
    if shape == "short":
        assert k == 2
        first = set(product((3,4),(0,2)))
        next_ = {(3,1),(4,1)}
        limits = ("EW",)
    elif shape == "alternating":
        assert k == 2
        first = set(product((0,2,4,6),(3,4)))
        next_ = set(product((1,3,5),(3,4)))
        limits = ("NS",)
    else:
        assert shape == "solid" and 3 <= k <= 6
        first = set(product(range(w), (3,4)))
        next_ = first.copy()
        limits = ()
    for group in families(limits):
        if k >= 5 and any(len(c) > 1 for c in group):
            continue
        added = {extras[c] for c in group}
        assert all(max(abs(i-x),abs(j-y)) > 1
                   for x,y in added for i,j in first)
        yield (w,h,k,frozenset(first),frozenset(next_|added),group)


def wiremaps(shape):
    if shape == "short":
        # Only four active positions. Select a fresh matching for each
        # subset. Eligibility is checked on the common record below.
        return None
    if shape == "alternating":
        return {"E":23,"W":44,"NE":4,"NW":64,"SE":3,"SW":63}
    return dict(NW=14, N=24, NE=34, SW=13, S=23, SE=33, E=43, W=64, O=63)


def wires(shape, w, h, k, first, later, routes):
    fixed = wiremaps(shape)
    if fixed:
        targets = set()
        for name, p in fixed.items():
            i = STEP.index(name)
            x,y = divmod(p,10)
            target = (x+i%3-1, y+i//3-1)
            assert (x,y) in first and target in later and target not in targets
            assert routes[x+w*y] >> i & 1
            targets.add(target)
        assert len(set(fixed.values())) == len(fixed)
    options = []
    for i in range(9):
        sites = [p for p, mask in enumerate(routes) if mask >> i & 1]
        if fixed and sites:
            x,y = divmod(fixed[STEP[i]],10)
            assert x+w*y in sites
            sites = [x+w*y]
        options.append(sites)

    def assign(group, used=frozenset()):
        if not group:
            return ()
        i = group[0]
        for p in options[i]:
            if p in used:
                continue
            result = assign(group[1:], used | {p})
            if result is not None:
                return ((p,i),) + result
        return None

    # Every simultaneously requestable set of distinct velocities up to
    # the allowance. Duplicate velocities add no new velocity requirement.
    for d in range(k+1):
        for group in combinations(range(9),d):
            act = assign(group)
            if act is not None:
                yield act
