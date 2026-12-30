"""Retain individually feasible routes from measured earlier sites.

Common hardware is the camera geometry and movement allowance. Coordinates
in this file are x,y. The nine step indices run left to right then top to
bottom, with rest at 4. A bright picture is a bit mask over sites in the
same order. The caller supplies no hidden trajectories.

The Record is the only result kept across the two operations. Its sizes
are mathematical binary widths, not the sizes of Python integers. Caches
below hold only fixed functions of geometry and masks of the nine steps.
"""
from dataclasses import dataclass
from functools import lru_cache
from itertools import combinations

STEPS = tuple((x, y) for y in (-1, 0, 1) for x in (-1, 0, 1))
DIRECTIONS = range(9)
ALL = (1 << 9) - 1
BITS = (None, 0, 6, 6, 6, 4, 4, 0, 0, 0)


def masks(indices):
    result = 0
    for i in indices:
        result |= 1 << i
    return result


def movements(*pairs):
    return masks(STEPS.index(p) for p in pairs)


# Inward directions of entry. A corner accepts either of two signs.
E, S, W, N = (masks(i for i, d in enumerate(STEPS) if d[axis] == sign)
              for axis, sign in ((0, 1), (1, 1), (0, -1), (1, -1)))
SIDES = E, S, W, N
CORNERS = E | S, S | W, W | N, N | E


def subsets(items):
    return tuple(tuple(a) for n in range(len(items)+1)
                 for a in combinations(items, n))


def reduced(missing):
    need = set(missing)
    return tuple(sorted(a for a in need
                        if not any(a != b and a & b == b for b in need)))


def reduced_family(types):
    return tuple(sorted({reduced(s) for s in subsets(types)}))


SMALL = ((),)
FOUR = reduced_family(SIDES)
SIX = reduced_family(SIDES+CORNERS)


@lru_cache(None)
def choices(k):
    return masks(masks(p) for p in combinations(DIRECTIONS, k))


# Fix every value in advance. A history of calls cannot change this table.
MEET = tuple(masks(m for m in range(ALL+1) if m & s) for s in range(ALL+1))


def meet(steps):
    # Bits indexed by the 512 subsets of steps, set when a subset
    # intersects the argument.
    return MEET[steps]


def allowed(k, lists):
    live = choices(k)
    for options in lists:
        live &= meet(options)
    return live


def projection(live):
    return masks(i for i in DIRECTIONS if live & meet(1 << i))


@dataclass(frozen=True, slots=True)
class Record:
    routes: tuple  # nine bits per earlier position, including all zeros
    code: int      # zero to six additional binary places, determined by k


@dataclass(frozen=True, slots=True)
class Camera:
    w: int
    h: int
    k: int

    def __post_init__(self):
        if self.w < 1 or self.h < 1 or not 1 <= self.k <= 9:
            raise ValueError("positive sides and a movement bound in 1..9 required")

    @property
    def places(self):
        return range(self.w*self.h)

    def index(self, x, y):
        if 0 <= x < self.w and 0 <= y < self.h:
            return y*self.w+x
        return None

    @property
    @lru_cache(None)
    def ends(self):
        return tuple(tuple(self.index(j % self.w + dx, j // self.w + dy)
                           for dx, dy in STEPS) for j in self.places)

    @property
    @lru_cache(None)
    def entries(self):
        # The reverse displacement has index 8-i.
        return tuple(masks(i for i in DIRECTIONS if row[8-i] is None)
                     for row in self.ends)

    @property
    @lru_cache(None)
    def book(self):
        if self.k == 1 or self.k >= 7:
            return SMALL
        if min(self.w, self.h) == 1:
            return reduced_family(tuple(sorted(set(self.entries)))) if self.k <= 4 else SMALL
        return FOUR if self.k >= 5 else SIX

    def sense(self, earlier, later):
        """First operation, before payloads. None means incompatible input."""
        limit = 1 << len(self.places)
        if not 0 <= earlier < limit or not 0 <= later < limit:
            raise ValueError("a picture exceeds the camera")
        old, new = [0]*len(self.places), [0]*len(self.places)
        for p, row in enumerate(self.ends):
            if earlier >> p & 1:
                old[p] = masks(i for i in DIRECTIONS if row[i] is None
                               or later >> row[i] & 1)
                if not old[p]:
                    return None
            if later >> p & 1:
                new[p] = masks(i for i in DIRECTIONS if row[8-i] is None
                               or earlier >> row[8-i] & 1)
                if not new[p]:
                    return None
        live = allowed(self.k, filter(bool, old+new))
        if not live:
            return None
        possible = projection(live)
        routes = tuple(mask & possible for mask in old)
        # If no feasible inside source can supply this light, an exterior
        # requirement remains. Omit tests met by every k-set, and redundant
        # supersets. At k=1 one requested direction suffices on its own.
        hidden = () if self.k == 1 else reduced(
            entry for z, entry in zip(new, self.entries)
            if z and not (z & possible & ~entry) and entry.bit_count()+self.k <= 9)
        code = self.book.index(hidden)
        if code >= (1 << BITS[self.k]):
            raise AssertionError("outside the proposed storage")
        return Record(routes, code)


    def write(self, record):
        """Fixed wire order. Neither a length nor an address is optional."""
        if len(record.routes) != len(self.places) or not 0 <= record.code < len(self.book):
            raise ValueError("invalid record")
        if any(not 0 <= a <= ALL for a in record.routes):
            raise ValueError("invalid route mask")
        return (tuple(a >> i & 1 for a in record.routes for i in DIRECTIONS)
                + tuple(record.code >> b & 1 for b in range(BITS[self.k])))

    def read(self, wires):
        """The decoder needs only the fixed camera and this many bits."""
        n = len(self.places)*9
        if n+BITS[self.k] != len(wires) or any(b not in (0,1) for b in wires):
            raise ValueError("wrong input format")
        routes = tuple(masks(i for i in DIRECTIONS if wires[start+i])
                       for start in range(0,n,9))
        code = masks(i for i in range(BITS[self.k]) if wires[n+i])
        if code >= len(self.book):
            raise ValueError("unused code")
        return Record(routes,code)

    def decode(self, record):
        """Recover a common gate from the record alone, with fixed hardware.

        Return a bit set of permitted k-sets for use with the recorded lines.
        Values on absent visible lines are always blocked by the input test.
        The gate need not describe any other property of hidden entries.
        """
        if not isinstance(record, Record) or len(record.routes) != len(self.places):
            raise ValueError("wrong camera or an impossible input")
        if not 0 <= record.code < len(self.book):
            raise ValueError("unused code")
        if self.k == 1:
            return choices(1)
        supplies = [0]*len(self.places)
        for p, steps in enumerate(record.routes):
            for i, q in enumerate(self.ends[p]):
                if steps >> i & 1 and q is not None:
                    supplies[q] |= 1 << i
        needs = [a for a in record.routes if a]
        needs.extend(entry | z for entry, z in zip(self.entries, supplies) if z)
        needs.extend(self.book[record.code])
        return allowed(self.k, needs)

    def release(self, record, signals):
        """signals names active (site,step,value) wires at distinct sites.
        A closed group produces no output. Preserve actual zero values.
        """
        live = self.decode(record)
        seen = set()
        payload = []
        for p, velocity, value in signals:
            if p in seen or p not in self.places or velocity not in DIRECTIONS:
                raise ValueError("distinct source positions and specified steps required")
            seen.add(p)
            if not record.routes[p] >> velocity & 1:
                return None
            live &= meet(1 << velocity)
            payload.append(value)
        return tuple(payload) if live else None
