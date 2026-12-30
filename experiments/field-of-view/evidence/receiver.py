"""One unmeasured later square. There is no image or source label input
to either of the two subsequent uses. Positions are (row, column).

A port stores all steps still open at one measured light. This retains
the addresses of the lights. It is not a minimal memory claim. A shared
set of still allowed velocity sets is the only contact between a distant
update and an unchanged port. Compare a rival in uses.py.
"""
from dataclasses import dataclass
from functools import lru_cache
from itertools import combinations, product

STEPS = tuple(product((-1, 0, 1), repeat=2))


def move(site, velocity, sign=1):
    return site[0]+sign*velocity[0], site[1]+sign*velocity[1]


@lru_cache(None)
def grants(k):
    if type(k) is not int or not 1 <= k <= 9:
        raise ValueError('the bound must be an integer in 1..9')
    return frozenset(map(frozenset, combinations(STEPS, k)))


@dataclass(frozen=True)
class Port:
    late: bool
    site: tuple
    options: frozenset

    def connection(self, velocity):
        if self.late:
            return move(self.site, velocity, -1), self.site
        return self.site, move(self.site, velocity)


def retain(controls, options):
    """Each lit square must have some possible path in that case."""
    return frozenset(c for c in controls if not c.isdisjoint(options))


@dataclass(frozen=True)
class Bank:
    ports: tuple
    live: frozenset
    pending: Port | None

    def read(self, on):
        """Return a new state after the only remaining measurement."""
        if self.pending is None or type(on) is not bool:
            raise ValueError('one pending position and one Boolean needed')
        if on:
            return Bank(self.ports+(self.pending,),
                        retain(self.live, self.pending.options), None)
        changed = []
        live = self.live
        for port in self.ports:
            if not port.late:
                left = frozenset(v for v in port.options
                                 if move(port.site, v) != self.pending.site)
                if left != port.options:
                    port = Port(False, port.site, left)
                    live = retain(live, left)
            changed.append(port)
        return Bank(tuple(changed), live, None)

    def port(self, late, site):
        for p in self.ports:
            if (p.late, p.site) == (late, site):
                return p
        raise ValueError('the use requires a measured light')


def prepare(height, width, early, late, k, missing=None):
    """Start with two exposures. Omitted sites are dark, except missing
    in the later exposure. Exterior sites in both exposures are unseen.
    """
    def inside(p):
        return 0 <= p[0] < height and 0 <= p[1] < width

    early, late = frozenset(early), frozenset(late)
    if min(height, width) < 1 or not all(map(inside, early | late)):
        raise ValueError('invalid measurements')
    if missing is not None and (missing in late or not inside(missing)):
        raise ValueError('invalid pending position')

    def build(t, site):
        def eligible(v):
            q = move(site, v, -1 if t else 1)
            return (not inside(q) or q in (early if t else late)
                    or (not t and q == missing))
        return Port(t, site, frozenset(filter(eligible, STEPS)))

    ports = tuple(build(t, site) for t, picture in ((False, early), (True, late))
                  for site in sorted(picture))
    live = grants(k)
    for p in ports:
        live = retain(live, p.options)
    return Bank(ports, live, build(True, missing) if missing is not None else None)


def send(port, controls, value):
    """An independent output at each possible destination. No selection."""
    if port.late or not controls:
        raise ValueError('need an earlier light and a compatible film')
    return {move(port.site, v): value for v in port.options
            if any(v in c for c in controls)}


def compare(port, controls, values, fresh):
    """A separate physical line from each source carrying an extra value.
    The outputs are the signs of the fresh change, keyed by source.
    """
    if not port.late or not controls:
        raise ValueError('need a later light and a compatible film')
    out = {}
    for v in port.options:
        p = move(port.site, v, -1)
        if p in values and any(v in c for c in controls):
            out[p] = int(fresh > values[p])-int(fresh < values[p])
    return out
