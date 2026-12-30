"""Finite translating lights. Run with python3 -ISB paths.py.

The supplied coordinates are (column, row), starting at zero. Exact velocity
labels are retained. Use distinct cyclic classes for the sharpness example.
The mask generator and the probes below belong to the examiner.
"""

from collections import Counter, defaultdict
from copy import copy
from itertools import combinations, product
import json
from math import comb, lcm


def subsets(items, lower=0, upper=None):
    items = tuple(items)
    end = len(items) if upper is None else min(upper, len(items))
    for count in range(lower, end + 1):
        yield from combinations(items, count)


def shift(size, site, v, steps=1):
    return ((site[0] + steps * v[0]) % size[0],
            (site[1] + steps * v[1]) % size[1])


def grid(size):
    return frozenset(product(range(size[0]), range(size[1])))


def edges(size):
    """Distinct undirected orthogonal edges, including the seams."""
    return {tuple(sorted((x, y))) for x in grid(size)
            for step in ((1, 0), (0, 1)) if (y := shift(size, x, step)) != x}


class Paths:
    """Compute the maximal origins and all viable sets of active velocities.

    No choice means conflict. One empty choice means an all-dark movie.
    For a legal movie an empty relation means a dark end of the queried pair.
    """

    def __init__(self, size, velocities, k, film):
        self.size = size
        self.film = tuple(map(frozenset, film))
        if min(size) < 1 or k < 0 or not self.film:
            raise ValueError("Need a positive rectangle, k >= 0 and at least one view")
        camera = grid(size)
        if not all(frame <= camera for frame in self.film):
            raise ValueError("Bright site outside camera")
        self.K = {}
        coverage = {}
        for v in sorted(set(velocities)):
            origins = frozenset.intersection(*(
                frozenset(shift(size, x, v, -t) for x in frame)
                for t, frame in enumerate(self.film)))
            self.K[v] = origins
            if origins:
                coverage[v] = {(t, shift(size, o, v, t)) for o in origins
                               for t in range(len(self.film))}
        required = {(t, x) for t, frame in enumerate(self.film) for x in frame}
        self.choices = frozenset(
            frozenset(H) for H in subsets(coverage, upper=k)
            if set().union(*(coverage[v] for v in H)) == required)
        self.live = frozenset().union(*self.choices)

    def possible(self, events):
        """Can all positive (time, site, velocity) events occur together?"""
        needed = set()
        for t, x, v in events:
            if not (0 <= t < len(self.film) and x in self.film[t]
                    and v in self.live and shift(self.size, x, v, -t) in self.K[v]):
                return False
            needed.add(v)
        return any(needed <= H for H in self.choices)

    def lists(self, t):
        if not 0 <= t < len(self.film):
            raise IndexError("No such exposure")
        if not self.choices:
            return None
        return {x: frozenset(v for v in self.live
                             if shift(self.size, x, v, -t) in self.K[v])
                for x in self.film[t]}

    def relation(self, t, p, q):
        if not 0 <= t < len(self.film):
            raise IndexError("No such exposure")
        if not self.choices:
            return None
        return frozenset((v, w) for v, w in product(self.live, repeat=2)
                         if self.possible(((t, p, v), (t, q, w))))


def sharing(relation):
    if relation is None:
        return "conflict"
    if not relation:
        return "dark"
    if all(v == w for v, w in relation):
        return "required"
    if all(v != w for v, w in relation):
        return "excluded"
    return "optional"


def recover(size, lists, last):
    """Use the last labelled map and the timing alone."""
    return tuple(frozenset(shift(size, x, v, t - last)
                           for x, choices in lists.items() for v in choices)
                 for t in range(last + 1))


# Independent check. A history is a set of (origin, velocity) rays. Generate
# the nonempty masks from all subsets before testing them by forward motion.
def paint(size, history, length):
    moving = list(history)
    frames = []
    for _ in range(length):
        frames.append(frozenset(x for x, _ in moving))
        moving = [(((x + u) % size[0], (y + v) % size[1]), (u, v))
                  for (x, y), (u, v) in moving]
    return tuple(frames)


def generate(size, velocities, k, length, observed=None):
    """Yield every mask history once. Optional pruning rejects a whole mask
    if its own direct illumination reaches a known dark site.
    """
    sites = sorted(grid(size) if observed is None else observed[0])
    masks = defaultdict(list)
    for v in sorted(set(velocities)):
        for origins in subsets(sites, lower=1):
            mask = frozenset((o, v) for o in origins)
            if observed is None or all(A <= B for A, B in
                                       zip(paint(size, mask, length), observed, strict=True)):
                masks[v].append(mask)
    for velocities_used in subsets(masks, upper=k):
        for chosen in product(*(masks[v] for v in velocities_used)):
            history = frozenset().union(*chosen)
            movie = paint(size, history, length)
            if observed is None or observed == movie:
                yield movie, history


def hidden(size, velocities, k, film):
    return {history for _, history in generate(size, velocities, k, len(film), film)}


def complete(size, velocities):
    """Compare all three-frame inputs, even those with no hidden history."""
    groups = defaultdict(list)
    for film, history in generate(size, velocities, 2, 3):
        groups[film].append(history)
    # Derive each single ray once by forward rendering, without shift().
    rays = {(o, v): tuple(next(iter(frame)) for frame in paint(size, [(o, v)], 3))
            for o in grid(size) for v in velocities}
    frames = tuple(map(frozenset, subsets(grid(size))))
    neighbours = edges(size)
    counts = Counter()
    pairs = Counter()
    for film in product(frames, repeat=3):
        model = Paths(size, velocities, 2, film)
        histories = groups.get(film, ())
        counts["movies"] += 1
        counts["mask_histories"] += len(histories)
        for v in velocities:
            assert model.K[v] == {o for o in grid(size)
                                  if all(x in film[t] for t, x in enumerate(rays[o, v]))}
        active = {frozenset(v for _, v in h) for h in histories}
        assert active == model.choices
        if not histories:
            counts["conflicts"] += 1
            assert model.lists(2) is None
            assert all(sharing(model.relation(2, p, q)) == "conflict" for p, q in neighbours)
            continue

        counts["legal"] += 1
        assert recover(size, model.lists(2), 2) == film
        # Include subsets needing more than two distinct motions and repeated
        # sites. Each member can be named by its origin or its final site.
        positives = {frozenset(S) for h in histories for S in subsets(h)}
        for S in subsets(frozenset().union(*histories)):
            events = [(2, rays[x, v][2], v) for x, v in S]
            assert model.possible(events) == (frozenset(S) in positives)
            counts["positive_sets"] += 1
        for t, frame in enumerate(film):
            direct = [{x: {v for origin, v in h if x == rays[origin, v][t]}
                       for x in frame} for h in histories]
            lists = model.lists(t)
            assert lists == {x: set.union(*(d[x] for d in direct)) for x in frame}
            for p, q in neighbours:
                relation = model.relation(t, p, q)
                expected = {(v, w) for d in direct for v in d.get(p, ()) for w in d.get(q, ())}
                assert expected == relation
                assert {v for v, w in expected if v == w} == lists.get(p, set()) & lists.get(q, set())
                pairs[sharing(relation)] += 1
            for S in subsets(frame, lower=1):
                common = frozenset.intersection(*(lists[x] for x in S))
                actual = set().union(*(set.intersection(*(d[x] for x in S)) for d in direct))
                assert actual == common
                if not common:
                    witness = {next(x for x in S if v not in lists[x]) for v in velocities}
                    assert len(witness) <= len(velocities)
                    assert not frozenset.intersection(*(lists[x] for x in witness))
                counts["common_sets"] += 1
    masks = 2 ** (size[0] * size[1]) - 1
    assert counts["mask_histories"] == sum(comb(len(velocities), n) * masks**n for n in range(3))
    assert counts["movies"] == (masks + 1) ** 3 == counts["conflicts"] + counts["legal"]
    assert counts["legal"] == len(groups)
    assert sum(pairs.values()) == 3 * len(neighbours) * len(groups)
    return dict(size=size, velocities=velocities, k=2, views=3, **counts,
                edges_per_view=len(neighbours), edges_in_legal_movies=dict(sorted(pairs.items())))


def frame_text(size, frame):
    return "/".join("".join(str(x) for x in range(size[0]) if (x, y) in frame) or "-"
                    for y in range(size[1]))


def missing_site():
    size = (2, 2)
    sites = grid(size)
    checks = 0
    examples = []
    all_histories = {}
    for hole in sorted(sites):
        film = (sites - {hole}, sites)
        for V in subsets(sorted(sites), lower=2):
            assert not Paths(size, V, 1, film).choices
            for k in range(2, len(V) + 1):
                model = Paths(size, V, k, film)
                assert set(map(frozenset, subsets(V, 2, k))) == model.choices
                lists = model.lists(1)
                assert recover(size, lists, 1) == film
                target = [shift(size, hole, v) for v in V]
                assert all(lists[x] == set(V) - {v} for x, v in zip(target, V))
                for S in subsets(target, lower=1):
                    can_share = bool(frozenset.intersection(*(lists[x] for x in S)))
                    assert can_share == (len(S) < len(V))
                checks += 1
                if hole == (0, 0) and k == 2 and (len(V) == 4 or set(V) == sites - {(1, 1)}):
                    examples.append(dict(velocities=V, k=k, first=frame_text(size, film[0]),
                                         last=frame_text(size, film[1]), sites=target,
                                         lists=[sorted(lists[x]) for x in target],
                                         common=False, all_proper_subsets_share=True))
        all_histories[hole] = hidden(size, sorted(sites), 2, film)

    def grouping(h):
        # Keep the sets of endpoints within each moving part, lose the names
        # of the velocities. Repeated endpoint sets remain visible.
        return tuple(sorted(tuple(sorted(shift(size, o, w) for o, w in h if w == v))
                            for v in {w for _, w in h}))

    changes = 0
    for hole, histories in all_histories.items():
        assert histories
        assert {paint(size, h, 3)[2] for h in histories} == {sites - {hole}}
        for d in sites - {(0, 0)}:
            moved = set()
            for h in histories:
                transformed = frozenset((shift(size, o, d), shift(size, v, d, -1))
                                        for o, v in h)
                assert grouping(h) == grouping(transformed)
                moved.add(transformed)
                changes += 1
            assert moved == all_histories[shift(size, hole, d)]
    return dict(size=size, sharp_cases=checks,
                scope="All holes, distinct velocity sets of size 2 through 4, and k from 2 to that size. With k=1 every case conflicts.",
                examples=examples,
                all_four_velocities_k2=dict(
                    histories_per_hole=len(all_histories[(0, 0)]),
                    groupings_per_hole=len({grouping(h) for h in all_histories[(0, 0)]}),
                    relabelled_histories=changes,
                    rule="Shift origins by d and subtract d from each velocity. Every unlabelled endpoint grouping survives.",
                    forecasts=[dict(hole=h, next_view=frame_text(size, sites - {h}))
                               for h in sorted(sites)],
                    copy_first_also_works=True))


# The receiving parts below can access only the value in their slot, the
# separate indication at p, the new payload at q and fixed wiring.
LEFT, STILL, RIGHT = (-1, 0), (0, 0), (1, 0)
RAYS = (LEFT, RIGHT)
NINE = tuple(product((-1, 0, 1), repeat=2))
CODES = {LEFT: "L", STILL: "S", RIGHT: "R"}
TAGS = (0, 37, -9)


def deliver(origin_column, directions, tag):
    """A sparse output at row 1. An absent input is different from zero."""
    if tag is None:
        return ()
    return tuple(sorted(((origin_column + dx) % 4, 1, tag) for dx, _ in directions))


class ClassRoute:
    __slots__ = ("retained",)

    def __init__(self, relation):
        self.retained = sharing(relation)

    def send(self, signal, tag):
        if self.retained not in ("required", "excluded") or signal not in RAYS:
            return ()
        dx, _ = signal
        direction = signal if self.retained == "required" else (-dx, 0)
        return deliver(2, [direction], tag)


class PairRoute:
    __slots__ = ("retained",)

    def __init__(self, relation):
        self.retained = relation

    def send(self, signal, tag):
        if not self.retained or signal not in RAYS:
            return ()
        return deliver(0, (w for v, w in self.retained if v == signal), tag)


class CopyBit:
    __slots__ = ("retained",)

    def __init__(self, relation):
        diagonal = {(v, v) for v in RAYS}
        if relation not in (diagonal, set(product(RAYS, repeat=2))):
            raise ValueError("The copying bit applies to the two stripe relations only")
        self.retained = (relation == diagonal)

    def send(self, signal, tag):
        if self.retained is None or signal not in RAYS:
            return ()
        return deliver(0, [signal] if self.retained else RAYS, tag)


def intervene(original, donor, signal, tag, rival):
    """Change only the retained input on a copy of the receiving part."""
    route = copy(original)
    saved = route.retained
    before = original.send(signal, tag)
    assert before and before == route.send(signal, tag) == rival()
    route.retained = donor.retained
    exchanged = route.send(signal, tag)
    control = rival()
    assert exchanged and exchanged != before and control == before
    route.retained = None
    assert not route.send(signal, tag)
    route.retained = saved
    assert not route.send(None, tag)
    assert not route.send(signal, None)
    restored = route.send(signal, tag)
    assert restored == before == rival() == original.send(signal, tag)
    return dict(signal=CODES[signal], payload=tag, before=before, exchanged=exchanged,
                rival_during_exchange=control, restored=restored)


def direction(middle, row):
    """A separate wire from just one row of the middle view."""
    columns = {x for x, y in middle if y == row}
    if columns == {1}:
        return RIGHT
    if columns == {3}:
        return LEFT
    raise ValueError("Expected one ray on this row")


def record(model, t, p, q):
    lists = model.lists(t)
    relation = model.relation(t, p, q)
    return dict(H=sorted("".join(CODES[v] for v in sorted(H)) for H in model.choices),
                lists=["".join(CODES[v] for v in sorted(lists[x])) for x in (p, q)],
                R=sorted(CODES[v] + CODES[w] for v, w in relation),
                common=sharing(relation))


def four_films():
    size = (4, 4)
    p, q = (2, 0), (2, 1)
    first = frozenset(((0, 0), (0, 1)))
    last = frozenset((p, q))
    cases = {}
    for i, j in product((1, 3), repeat=2):
        film = (first, frozenset(((i, 0), (j, 1))), last)
        model = Paths(size, NINE, 2, film)
        relation = model.relation(2, p, q)
        route = ClassRoute(relation)
        # The alternative relay keeps the second marginal alone.
        q_saved, = model.lists(2)[q]
        cases[i, j] = (film, model, route, q_saved)

    trials = 0
    examples = []
    for (i, j), (film, model, route, q_saved) in cases.items():
        histories = hidden(size, NINE, 2, film)
        assert len(histories) == 1
        history, = histories
        assert all(not model.K[v] for v in set(NINE) - set(RAYS))
        assert recover(size, model.lists(2), 2) == film
        # No row-1 data enter the signal. Every exchange preserves this sign.
        signal = direction(film[1], 0)
        assert model.relation(2, p, q) == {(signal, direction(film[1], 1))}
        assert route.retained == ("required" if i == j else "excluded")
        donor = cases[i, 4 - j][2]
        destination, = (x for x in paint(size, history, 4)[3] if x[1] == 1)
        example = None
        for tag in TAGS:
            def rival():
                result = deliver(2, (q_saved,), tag)
                assert result == deliver(2, (direction(film[1], 1),), tag)
                return result

            use = intervene(route, donor, signal, tag, rival)
            assert use["before"] == ((*destination, tag),)
            assert use["exchanged"] == ((4 - destination[0], 1, tag),)
            assert use["exchanged"] == donor.send(signal, tag)
            # A reversed signal with this class is also attainable, in the
            # film where both rays are reversed. It is not a reading of this one.
            other_signal = direction(cases[4 - i, 4 - j][0][1], 0)
            assert route.send(other_signal, tag) == use["exchanged"]
            if tag == 37:
                example = use
            trials += 1
        examples.append(dict(film=[frame_text(size, f) for f in film],
                             **record(model, 2, p, q), donor_middle=frame_text(size, cases[i, 4 - j][0][1]),
                             use=example))

    # A middle view inconsistent with the endpoints, or a target in the
    # dark, cannot be routed by the binary class reader.
    bad = Paths(size, NINE, 2, (first, frozenset(), last))
    dark = Paths(size, NINE, 2, (frozenset(),) * 3)
    assert not bad.choices and dark.choices == {frozenset()}
    for model, state in ((bad, "conflict"), (dark, "dark")):
        receiver = ClassRoute(model.relation(2, p, q))
        assert receiver.retained == state
        assert not any(receiver.send(v, tag) for v in RAYS for tag in TAGS)
    return dict(size=size, k=2, sites=[p, q], edge_time=2, destination_time=3,
                retained="common class only", signal="row 0 middle column on a separate wire",
                rivals=["saved q direction", "row 1 middle column"],
                ordinary_exchanges=trials, reversed_signal_checks=trials,
                withheld_classes=["dark", "conflict", "optional (stripe check)"],
                cases=examples)


def stripe_movie(height, extra):
    """extra is either absent or (initial column, signed step per view)."""
    length = lcm(4, height)
    result = []
    for t in range(length):
        lit = {(x, y) for y in (0, 1) for x in range(t % 2, 4, 2)}
        if extra is not None:
            col, dx = extra
            lit.add(((col + t * dx) % 4, 3 if height == 4 else 4))
        result.append(frozenset(lit))
    return tuple(result)


def hits(size, history, twice_time, twice_column):
    """Exact half-step interpolation at row 0 on the continuous torus."""
    return {(o, v) for o, v in history
            if (2 * o[0] + twice_time * v[0] - twice_column) % (2 * size[0]) == 0
            and (2 * o[1] + twice_time * v[1]) % (2 * size[1]) == 0}


def inspect_probes(size, histories, cycle):
    """The examiner alone tests other times and simultaneous apertures."""
    positives = {sign: [] for sign in RAYS}
    p, q = (0, 0), (0, 1)
    relation = set()
    together = 0
    for history in histories:
        assert all(shift(size, o, v, cycle) == o for o, v in history)
        relation.update((v, w) for o, v in history if o == p for a, w in history if a == q)
        for sign in RAYS:
            dx, _ = sign
            late = hits(size, history, 2 * cycle + 1, dx)
            assert late == hits(size, history, 9, dx) == ({(p, sign)} & history)
            early = hits(size, history, 7, dx)
            assert early == ({(p, (-dx, 0))} & history)
            assert all(shift(size, o, v, 3) == (dx % 4, 0) for o, v in early)
            if late:
                positives[sign].append(history)
        if all(hits(size, history, 2 * cycle + 1, dx) for dx, _ in RAYS):
            together += 1
    return relation, positives, together


def recompute(size, k, last, labelled, signal, tag):
    # A rival with no access to the earlier pair relay.
    film = recover(size, labelled, last)
    pairs = Paths(size, NINE, k, film).relation(0, (0, 0), (0, 1))
    return PairRoute(pairs).send(signal, tag)


def stripes(height):
    size = (4, height)
    p, q = (0, 0), (0, 1)
    cycle = lcm(*size)
    row = 3 if height == 4 else 4
    settings = [(2, None)] + [(2, (x, dx)) for x in range(4) for dx in (0, -1, 1)]
    settings.extend((3, (x, 0)) for x in range(4))
    cases = {}
    for k, extra in settings:
        film = stripe_movie(height, extra)
        model = Paths(size, NINE, k, film)
        relation = model.relation(0, p, q)
        cases[k, extra] = (model, PairRoute(relation), CopyBit(relation), model.lists(cycle - 1))

    examples = []
    trials = Counter()
    uses = []
    for (k, extra), (model, route, bit, final_map) in cases.items():
        film = model.film
        assert recover(size, final_map, cycle - 1) == film
        assert all(not model.K[v] for v in NINE if v[1])
        assert model.lists(0)[p] == model.lists(0)[q] == set(RAYS)
        if extra is not None:
            x, dx = extra
            assert model.lists(0)[x, row] == {(dx, 0)}
        required = k == 2 and extra is not None and extra[1] == 0
        assert sharing(route.retained) == ("required" if required else "optional")
        assert bit.retained == required
        if not required:
            assert not any(ClassRoute(route.retained).send(v, tag) for v in RAYS for tag in TAGS)

        # Independently render every permitted mask combination including
        # overlapping rays, then query just one positive aperture per trial.
        histories = hidden(size, NINE, k, film)
        assert model.choices == {frozenset(v for _, v in h) for h in histories}
        relation, positives, together = inspect_probes(size, histories, cycle)
        assert relation == route.retained
        assert bool(together) == (not required)
        product_only = frozenset(product(model.lists(0)[p], model.lists(0)[q]))
        assert (product_only == relation) == (not required)

        # Both exchanged values occur at this height and k=2. The k=3
        # restoration of optional sharing is an ordinary-use control only.
        alternate = (2, None if required else (0, 0))
        _, donor, donor_bit, _ = cases[alternate]
        for signal, passing in positives.items():
            assert passing
            q_targets = {shift(size, o, w, cycle + 1) for h in passing for o, w in h if o == q}
            assert q_targets == ({(signal[0] % 4, 1)} if required else {(1, 1), (3, 1)})
            for tag in TAGS:
                expected = tuple(sorted((*target, tag) for target in q_targets))
                assert route.send(signal, tag) == bit.send(signal, tag) == expected
                assert (PairRoute(product_only).send(signal, tag) != expected) == required
                trials["ordinary"] += 1
                trials["local_product_disagrees"] += int(required)
                if k == 3:
                    assert recompute(size, k, cycle - 1, final_map, signal, tag) == expected
                    continue

                def rival():
                    return recompute(size, k, cycle - 1, final_map, signal, tag)

                use = intervene(route, donor, signal, tag, rival)
                assert use == intervene(bit, donor_bit, signal, tag, rival)
                assert use["exchanged"] == donor.send(signal, tag)
                trials["exchanges_per_route"] += 1
                if tag == 37 and extra in (None, (0, 0)):
                    uses.append(dict(extra=extra, donor_extra=alternate[1], **use))

        period = next(n for n in range(1, cycle + 1)
                      if cycle % n == 0 and film[:n] * (cycle // n) == film)
        examples.append(dict(extra=extra, k=k,
                             film=[frame_text(size, f) for f in film[:period]],
                             repeat=cycle // period, **record(model, 0, p, q),
                             histories=len(histories),
                             positive_L=len(positives[LEFT]), positive_R=len(positives[RIGHT]),
                             positive_both=together))
    assert not Paths(size, NINE, 1, stripe_movie(height, (0, 0))).choices
    one = Paths(size, NINE, 1, stripe_movie(height, None))
    assert sharing(one.relation(0, p, q)) == "required"
    return dict(size=size, extra_row=row, extra="[initial column, horizontal step] or absent",
                samples=cycle, signal_time=cycle + 0.5, destination_time=cycle + 1,
                k1_control=dict(no_extra="required", steady="conflict"),
                trials=trials, uses=uses, cases=examples)


def results():
    return {
        "grants": {
            "film": "Lit columns by row, slash between rows, dash for dark. Repeat the indicated block in order.",
            "law": "Fixed cyclic grid, simultaneous integer views, union of at most k nonempty masks in constant translation. Overlap allowed.",
            "coordinates": "[column, row] from zero. The four-column examples allow every displacement in {-1,0,1} squared.",
            "labels": "L left, S stationary, R right. H lists all viable active sets. R lists ordered pairs at p then q.",
            "common": "Required if all pairs agree, excluded if none agree, optional if both occur. Conflict and darkness are separate.",
            "output": "Each [column, row, payload] is a possible delivery. No choice of hidden owner.",
            "payloads": TAGS,
            "controls": "Every exchange changes only the retained value, then cuts and restores it. Missing signal or payload also withholds output.",
        },
        "common_or_excluded": four_films(),
        "stripes": {
            "sites_at_zero": [[0, 0], [0, 1]],
            "retained": "Ordered relation alone. A separate one-bit copy-or-allow-both reader agrees on this family.",
            "signal": "One positive passage half a site left or right of p after a period. Straight uniform interpolation granted.",
            "timing_check": "At 3.5 the right aperture sees a leftward segment from column 1. At 4.5 it sees only a rightward segment from column 0. Reflected aperture checked too.",
            "counts": "Hidden mask histories. A positive includes cases with both apertures lit. The other aperture is unobserved by the reader.",
            "rivals": "Recomputation uses the full final labelled map. Local product uses only the two lists.",
            "settings": [stripes(height) for height in (4, 6)],
        },
        "missing_site": missing_site(),
        "complete": {
            "scope": "All ordered triples, including conflicts. All positive subsets of possible rays, all nonempty bright subsets per view, every orthogonal edge once per legal view.",
            "families": [complete((2, 2), tuple(sorted(grid((2, 2))))),
                         complete((3, 1), (LEFT, STILL, RIGHT))],
        },
        "limits": "These are two supplied routes. The law constrains possible paths. Neither a particular owner, a necessary mechanism, nor an explanation of motion follows.",
    }


def readable(value, level=0):
    """Keep short arrays and objects on one line in the JSON record."""
    inline = json.dumps(value, ensure_ascii=True)
    if len(inline) + 2 * level <= 115 or not isinstance(value, (list, dict)):
        return inline
    if isinstance(value, list):
        opener, closer = "[", "]"
        parts = [readable(v, level + 1) for v in value]
    else:
        opener, closer = "{", "}"
        parts = [json.dumps(k) + ": " + readable(v, level + 1) for k, v in value.items()]
    indent = "\n" + "  " * level
    return opener + indent + "  " + ("," + indent + "  ").join(parts) + indent + closer


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    print(readable(results()))
