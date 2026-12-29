"""Update one completed contact. Only the declared fields persist.

Events are ('move', site) and ('read', part, line, bit). Line names are private.
None denotes any site whose control has yet to operate visibly.
"""
from dataclasses import dataclass
from hashlib import sha256
from pathlib import Path
import sys

PRIOR = Path(__file__).resolve().parents[2] / "ongoing-lines" / "evidence"
for filename, identity in (
    ("table.py", "25528340fbdf197d45378e5324712035b62b65fa3280f59f23990fc567889802"),
    ("matching.py", "4212f1f6967030c119c54f2ebb19a9327ac461b1c8c68a4b9ebe376c3b0a4bd3"),
):
    if sha256((PRIOR / filename).read_bytes()).hexdigest() != identity:
        raise ValueError("Different one-part receiver")
sys.path.insert(1, str(PRIOR))
from table import Table, begin, name, OPEN, CONFLICT, ABSENT

KINDS = ("disjoint", "free", "common", "install-free", "install-common")


def validate(event):
    if type(event) is tuple and event:
        if event[0] == "move" and len(event) == 2:
            name(event[1])
            return
        if event[0] == "read" and len(event) == 4:
            name(event[1])
            name(event[2])
            if type(event[3]) is int and event[3] in (0, 1):
                return
    raise ValueError("expected a named reversal or an addressed reading")


def ordered(mapping):
    return tuple(sorted(mapping.items()))


@dataclass(frozen=True, slots=True)
class Part:
    table: Table
    changes: tuple = ()
    flags: frozenset = frozenset()

    def step(self, event, kind):
        old = self.table
        new = old.take(event)
        if new.K is None or kind == "disjoint":
            return Part(new)
        counts = dict(self.changes)
        if kind in ("free", "common") and event[0] == "read":
            _, line, bit = event
            last = next((b for i, b, _ in old.lines if i == line), bit)
            counts[line] = counts.get(line, 0) + int(bit != last)

        # First delivery reaching the visible count has zero reserve.
        # A newly named control inherits the always-true unregistered flag.
        flags = set()
        if kind in ("common", "install-common"):
            fresh = (event[0] == "move" and event[1] not in old.required
                     and event[1] not in dict(old.free))
            for i, _, links in new.lines:
                for p, s in links:
                    if p is None:
                        continue
                    if ((i, p) in self.flags or (fresh and p == event[1])
                            or (event[0] == "read" and i == event[1] and s == 0)):
                        flags.add((i, p))
        return Part(new, ordered(counts), frozenset(flags))

    def reached(self, line, p):
        return p is None or (line, p) in self.flags


def unused_part(d, totals):
    # A silent part has received all visible operations.
    return Part(Table(d, True, d, free=totals))


@dataclass(frozen=True, slots=True)
class Display:
    d: int
    kind: str
    totals: tuple = ()
    parts: tuple = ()

    def take(self, event):
        validate(event)
        parts = dict(self.parts)
        totals = self.totals
        if event[0] == "move":
            p = event[1]
            counts = dict(totals)
            counts[p] = counts.get(p, 0) + 1
            totals = ordered(counts)
            parts = {g: part.step(event, self.kind) for g, part in parts.items()}
        else:
            _, g, i, bit = event
            if self.kind.startswith("install-") and g != "A":
                raise ValueError("install the other senses before they receive")
            part = parts.get(g, unused_part(self.d, totals))
            parts[g] = part.step(("read", i, bit), self.kind)
        return Display(self.d, self.kind, totals, ordered(parts))

    def after(self, events):
        state = self
        for e in events:
            state = state.take(e)
        return state

    def combine(self, *others):
        """Assumes the promised common movement word. No order is retained."""
        parts = dict(self.parts)
        for other in others:
            if (self.d, self.kind, self.totals) != (other.d, other.kind, other.totals):
                raise ValueError("incompatible reports")
            for g, item in other.parts:
                if g in parts:
                    raise ValueError("part supplied twice")
                parts[g] = item
        return Display(self.d, self.kind, self.totals, ordered(parts))

    def rows(self):
        if self.kind not in ("free", "common"):
            raise ValueError("only parts with possible sharing from reset")
        c = dict(self.totals)
        result = {}
        for g, part in self.parts:
            if part.table.K is None:
                return None
            changes = dict(part.changes)
            for i, bit, links in part.table.lines:
                r = changes[i]
                result[g, i] = {p: (s + r - c.get(p, 0), bit ^ (r % 2), part.reached(i, p))
                                for p, s in links}
        return result

    def possibilities(self):
        if self.kind.startswith("install-"):
            return self.install().possibilities()
        if any(part.table.K is None for g, part in self.parts):
            return None
        if self.kind == "disjoint":
            return separate(dict(self.parts), self.d)
        return shared(self.rows(), self.d, self.kind == "common")

    def install(self):
        from installed import Installed
        if not self.kind.startswith("install-"):
            raise ValueError("choose installation before forming the old record")
        old = dict(self.parts).get("A", unused_part(self.d, self.totals))
        return Installed(old, self.totals, self.kind == "install-common")


def start(d, kind):
    begin(d)  # validate allowance
    if kind not in KINDS:
        raise ValueError("unknown arrangement")
    return Display(d, kind)


def direction(possible, key):
    if possible is None:
        return CONFLICT
    if key not in possible:
        return ABSENT
    sites = possible[key]
    if len(sites) == 1 and None not in sites:
        return ("fixed", next(iter(sites)))
    return OPEN


def original(p):
    # Numerical sites are temporary names introduced only for this calculation.
    return p if type(p) is str else None


def placements(options, distinct=False):
    """All partitions of unregistered connections, up to renaming."""
    rows = tuple(options.items())
    used, here = set(), {}

    def extend(idx, n):
        if idx == len(rows):
            yield dict(here)
            return
        key, entries = rows[idx]
        for column in entries:
            candidates = (column,) if column is not None else range(n+1)
            for p in candidates:
                tag = (None if distinct else key[0], p)
                if tag in used:
                    continue
                used.add(tag)
                here[key] = p
                yield from extend(idx + 1, n + int(p == n))
                used.remove(tag)
                del here[key]

    yield from extend(0, 0)


def collect(options, valid, distinct=False):
    keep = {key: set() for key in options}
    found = False
    for assignment in placements(options, distinct):
        if valid(assignment):
            found = True
            for key, p in assignment.items():
                keep[key].add(original(p))
    return {key: frozenset(sites) for key, sites in keep.items()} if found else None


def remainder(table, selected):
    """Use only K, reserves, required columns and free counts."""
    if not set(table.required).issubset(selected.values()):
        return -1
    free = dict(table.free)
    left = table.K
    for i, _, links in table.lines:
        p = selected[i]
        left -= dict(links)[p] - free.get(p, 0)
    return left


def separate(parts, d):
    entries = {(g, i): dict(links) for g, part in parts.items()
               for i, _, links in part.table.lines}

    def feasible(assignment):
        total = 0
        for g, part in parts.items():
            left = remainder(part.table, {i: original(p) for (h, i), p in assignment.items()
                                         if h == g})
            if left < 0:
                return False
            total += d - left
        return total <= d

    return collect(entries, feasible, distinct=True)


def shared(rows, d, common):
    """Direct small calculation. choices.py gives a second implementation."""
    def feasible(assignment):
        needs = {}
        for key, p in assignment.items():
            a, f, reached = rows[key][original(p)]
            at = needs.setdefault(p, [0, 0])
            for bit in (0, 1):
                at[bit] = max(at[bit], a + int(common and reached and bit != f))
        return sum(map(min, needs.values())) <= d

    return collect(rows, feasible)
