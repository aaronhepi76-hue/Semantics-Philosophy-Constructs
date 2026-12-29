"""A single original part called A and simultaneous installation of all others."""
from dataclasses import dataclass
from receiver import Part, collect, ordered, original, remainder, validate


@dataclass(frozen=True, slots=True)
class Later:
    bit: int
    turns: int
    needs: tuple

    def on(self, p):
        return dict(self.needs).get(p, self.turns)


@dataclass(frozen=True, slots=True)
class Installed:
    old: Part
    before: tuple
    common: bool
    moved: tuple = ()
    delivered: tuple = ()

    def take(self, event):
        validate(event)
        if self.old.table.K is None:
            return self
        c = dict(self.moved)
        later = dict(self.delivered)
        if event[0] == "move":
            c[event[1]] = c.get(event[1], 0) + 1
        else:
            _, g, i, bit = event
            key = (g, i)
            old = {line: b for line, b, links in self.old.table.lines}
            if key in later:
                turns = later[key].turns + int(later[key].bit != bit)
            else:
                turns = int(g == "A" and i in old and old[i] != bit)
            # -1 can denote any more negative result. A mismatching first
            # reading adds at most one. Unknown sites had no visible turns.
            needs = {}
            for p in dict(self.before).keys() | c.keys():
                prev = later[key].on(p) if key in later else -1
                needs[p] = max(prev, turns - c.get(p, 0))
            later[key] = Later(bit, turns, ordered(needs))
        return Installed(self.old, self.before, self.common, ordered(c), ordered(later))

    def after(self, events):
        state = self
        for event in events:
            state = state.take(event)
        return state

    def possibilities(self):
        table = self.old.table
        if table.K is None:
            return None
        pre = dict(self.before)
        later = dict(self.delivered)
        sites = tuple(sorted(pre.keys() | dict(self.moved).keys())) + (None,)
        known = {("A", i): (b, dict(row)) for i, b, row in table.lines}

        def column(p):
            return p if p in pre else None

        options = {key: [p for p in sites if column(p) in row]
                   for key, (b, row) in known.items()}
        for key in later:
            options.setdefault(key, sites)

        def allowance(p, keys):
            # One old assignment fixes the possible cut settings at a site.
            anchored = next((key for key in keys if key in known), None)
            if anchored is None:
                versions = [(0, 0), (1, 0)]
            else:
                bit, row = known[anchored]
                s = row[column(p)]
                v = bit ^ (s % 2)
                versions = [(v, s)]
                if self.common and not self.old.reached(anchored[1], column(p)):
                    assert s > 0
                    versions.append((v ^ 1, s - 1))

            def cost(v, reserve):
                maximum = 0
                for key in keys:
                    if key not in later:
                        continue
                    record = later[key]
                    demand = record.on(original(p))
                    if key == anchored:
                        demand -= reserve
                    else:
                        # A newly reporting line in A can have sampled from
                        # reset on an unoccupied site.
                        past = pre.get(p, 0) if key[0] == "A" else 0
                        first = record.bit ^ (record.turns % 2)
                        mismatch = first != (v ^ (past % 2))
                        demand += int(self.common and mismatch) - past
                    maximum = max(maximum, demand)
                return maximum

            return min(cost(*version) for version in versions)

        def feasible(assignment):
            left = remainder(table, {i: column(assignment[g, i]) for g, i in known})
            if left < 0:
                return False
            occupied = {}
            for key, p in assignment.items():
                occupied.setdefault(p, []).append(key)
            return sum(allowance(p, keys) for p, keys in occupied.items()) <= left

        return collect(options, feasible)
