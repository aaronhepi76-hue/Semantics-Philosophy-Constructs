"""Prepare for one partly sampled exposure on the integer plane.

Only positive superposition of independent paths within each velocity case.
Each case permits unused velocities. Any number of alternative cases.
A contact has an address (time, (column, row)) and a Boolean value.
Addresses absent from the dictionary supply no measurement. The new
contact field is a set of spatial positions. Transmission is a separate
operation on the prepared state. See agenda/camera-edges/theory.md.
"""
from dataclasses import dataclass
from itertools import product

S, R, U, J = (0, 0), (1, 0), (0, -1), (1, 1)
V = tuple(product((-1, 0, 1), repeat=2))


def advance(xy, velocity, ticks):
    return (xy[0] + ticks * velocity[0], xy[1] + ticks * velocity[1])


def rectangle(x0, x1, y0, y1):
    return frozenset(product(range(x0, x1+1), range(y0, y1+1)))


def frame(t, field, bright):
    if not bright <= field:
        raise ValueError("measurement outside the visible field")
    return {(t, p): p in bright for p in field}


@dataclass(frozen=True)
class Case:
    allowed: frozenset             # Velocity pair or other specified set
    possible: frozenset            # Landings possible at new exposure
    needs: frozenset               # Simultaneous losses that destroy this case
    mark_paths: frozenset          # (motion, next landing) at the mark's source
    adjacent: frozenset            # Same information for a second visible site

    @property
    def forced(self):
        return frozenset(next(iter(s)) for s in self.needs if len(s) == 1)

    def isolated(self):
        # State visible under the earlier isolated-sample proposal.
        return self.allowed, self.possible, self.forced, self.mark_paths, self.adjacent


@dataclass(frozen=True)
class Decision:
    surviving: frozenset
    routes: frozenset       # (motion, landing in sample picture)
    pairs: frozenset        # (neighbour's motion, mark's motion)
    share: bool | None      # None when no second site, or on conflict

    def send(self, payload, extra=0, *, via_shared=None):
        """None means no independent payload. Zero is a genuine message.

        Normally each route opens directly. The alternative wiring reads the
        common-motion value for one named route instead. Callers supply this
        special wire only when comparing the two circuits on a fixed family.
        """
        if not self.surviving or payload is None:
            return {}
        active = set(self.routes)
        if via_shared is not None:
            if self.share is None:
                raise ValueError("missing common-movement signal")
            active.discard(via_shared)
            if self.share:
                active.add(via_shared)
        return {advance(x, v, extra): payload for v, x in active}


@dataclass(frozen=True)
class Prepared:
    field: frozenset
    cases: tuple
    compare: bool

    def contact(self, light=frozenset(), dark=frozenset()):
        """Use the retained state only. Silence is allowed anywhere."""
        if not (light | dark) <= self.field:
            raise ValueError("new contact outside prepared field")
        cases, routes, pairs = set(), set(), set()
        for c in self.cases:
            if not light <= c.possible or light & dark or any(d <= dark for d in c.needs):
                continue
            cases.add(c.allowed)
            mark = {(v, x) for v, x in c.mark_paths if x not in dark}
            routes.update(mark)
            pairs.update((u, v) for u, y in c.adjacent if y not in dark for v, _ in mark)
        share = any(u == v for u, v in pairs) if self.compare and cases else None
        return Decision(frozenset(cases), frozenset(routes), frozenset(pairs), share)


def minimal(sets):
    """Drop a requirement only when another is already contained in it."""
    ordered = sorted(set(sets), key=len)
    kept = []
    for s in ordered:
        if not any(t < s for t in kept):
            kept.append(s)
    return frozenset(kept)


def prepare(readings, field, next_time, mark, laws, other=None, contained=None):
    """No later sample values or payload supplied. The mark source is fixed.

    contained optionally requires every path to stay in a specified region
    from first through last inclusive. Otherwise the exterior is unmeasured.
    A case may have no used velocity. A marked reading, if given, must be lit.
    """
    field = frozenset(field)
    if any(t >= next_time for t, p in readings):
        raise ValueError("preparation contains a later exposure")
    if any(e is not None and readings.get(e) is not True for e in (mark, other)):
        raise ValueError("use a known light for each selected site")
    if other is not None and mark is None:
        raise ValueError("use two known lights for comparison")
    laws = tuple(dict.fromkeys(frozenset(law) for law in laws))
    old = [e for e, on in readings.items() if on]
    zeros = [e for e, on in readings.items() if not on]
    motions = set().union(*laws)
    # Index a ray by its velocity and its position at the future exposure.
    # A previous positive or a possible new sample is enough to generate it.
    valid = {}
    for v in motions:
        landings = set(field)
        landings.update(advance(p, v, next_time-t) for t, p in old)
        landings.difference_update(advance(p, v, next_time-t) for t, p in zeros)
        if contained is not None:
            region, first, last = contained
            landings = {x for x in landings
                        if all(advance(x, v, t-next_time) in region for t in range(first, last+1))}
        valid[v] = landings

    def paths(event, law):
        if event is None:
            return frozenset()
        t, p = event
        return frozenset((v, x) for v in law
                         if (x := advance(p, v, next_time-t)) in valid[v])

    cases = []
    for law in laws:
        needs = set()
        for event in old:
            dests = frozenset(x for v, x in paths(event, law))
            if not dests:
                break
            # One landing beyond the new camera suffices to protect the
            # whole requirement from this exposure. Never clip it first.
            if dests <= field:
                needs.add(dests)
        else:
            possible = field.intersection(set().union(*(valid[v] for v in law)))
            cases.append(Case(law, possible, minimal(needs), paths(mark, law), paths(other, law)))
    return Prepared(field, tuple(cases), other is not None)
