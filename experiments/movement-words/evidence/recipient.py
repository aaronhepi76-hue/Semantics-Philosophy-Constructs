"""Finite automatic receiver. Site sets use bit masks only inside the compiler.

At delivery the donor answers fixed containment tests. A receiver after transfer
holds their truth values and constant wiring. One step just copies test values.
No state-selection or search is performed while a command is processed.
"""
from dataclasses import dataclass


def same_form(given, expected):
    """The header contains only tuples, plain strings and integer masks."""
    if type(given) is not type(expected):
        return False
    if type(expected) is tuple:
        return (len(given) == len(expected)
                and all(same_form(a, b) for a, b in zip(given, expected)))
    return given == expected


@dataclass(frozen=True, slots=True)
class Packet:
    contract: tuple
    bits: tuple[bool, ...]


@dataclass(frozen=True, slots=True)
class Wires:
    """A fixed contract, compiler's regions and their preimages in command order."""

    names: tuple[str, ...]
    labels: tuple[str, ...]
    regions: tuple[int, ...]
    lengths: tuple[int, ...]
    instructions: tuple[tuple[int, ...], ...]
    contract: tuple

    def transmit(self, sites):
        """Donor. The explicit empty set means conflict, never an unknown site."""
        return Packet(self.contract, self.signature(sites))

    def signature(self, sites, remaining=None):
        if type(sites) is not int or not 0 <= sites < (1 << len(self.names)):
            raise ValueError("site outside the declared domain")
        if remaining is None:
            return tuple(sites & region == sites for region in self.regions)
        if type(remaining) is not int or remaining < 0:
            raise ValueError("expected nonnegative bound")
        return tuple(sites & region == sites for region, depth in
                     zip(self.regions, self.lengths) if depth <= remaining)

    def deliver(self, starts):
        """Donor. Boundary with the earlier switch model. No conflict guessed."""
        if getattr(starts, 'elsewhere', None) is not False:
            raise ValueError("other sites may be possible")
        if not isinstance(getattr(starts, 'known', None), frozenset) or not starts.known:
            raise ValueError("missing or empty list of possible starts")
        if not starts.known.issubset(self.names):
            raise ValueError("unknown site")
        sites = sum(1 << i for i, x in enumerate(self.names) if x in starts.known)
        return self.transmit(sites)

    def receive(self, packet):
        if type(packet) is not Packet or not same_form(packet.contract, self.contract):
            raise ValueError("changed contract")
        if (type(packet.bits) is not tuple or len(packet.bits) != len(self.regions)
                or any(type(x) is not bool for x in packet.bits)):
            raise ValueError("missing or malformed test outcomes")
        # The largest possible witness is the intersection of all asserted
        # regions. This checks realizability on the declared sites only.
        witness = (1 << len(self.names)) - 1
        for included, region in zip(packet.bits, self.regions, strict=True):
            if included:
                witness &= region
        if self.signature(witness) != packet.bits:
            raise ValueError("unattainable test pattern")
        return Reader(self.labels, self.instructions, packet.bits)


@dataclass(frozen=True, slots=True)
class Reader:
    # .labels and .instructions are fixed. Only .bits changes.
    labels: tuple[str, ...]
    instructions: tuple[tuple[int, ...], ...]
    bits: tuple[bool, ...]

    def answer(self):
        if self.bits[0]:
            return ("conflict",)
        for index, label in enumerate(self.labels, 1):
            if self.bits[index]:
                return ("fixed", label)
        return ("open",)

    def advance(self, command):
        if type(command) is not int or not 0 <= command < len(self.instructions):
            raise ValueError("missing command")
        values = tuple(self.bits[i] for i in self.instructions[command])
        return Reader(self.labels, self.instructions, values)


def compile_wires(names, rules, reports=None):
    """rules[a][i] is a bit mask of possible next sites. Zero removes that branch.

    Start with empty and the report fibers. For a target region R include a site
    iff every possible successor is in R. This includes a site with no successor.
    BFS gives the first allowed word length for each test.
    """
    names = tuple(names)
    reports = names if reports is None else tuple(reports)
    n = len(names)
    if (n == 0 or len(set(names)) != n or len(reports) != n or
            any(type(x) is not str or not x for x in names + reports)):
        raise ValueError("expected distinct sites and one report per site")
    rules = tuple(tuple(row) for row in rules)
    if any(len(row) != n or any(type(v) is not int or not 0 <= v < (1 << n)
                                 for v in row) for row in rules):
        raise ValueError("invalid site relation")
    labels = tuple(dict.fromkeys(reports))
    regions = [0] + [sum(1 << i for i, v in enumerate(reports) if v == label)
                     for label in labels]
    at = {mask: i for i, mask in enumerate(regions)}
    lengths = [0] * len(regions)
    inputs = [[] for _ in rules]
    i = 0
    while i < len(regions):
        avoid = ~regions[i]
        for line, row in zip(inputs, rules):
            before = sum(1 << j for j, outcomes in enumerate(row)
                         if not outcomes & avoid)
            if before not in at:
                at[before] = len(regions)
                regions.append(before)
                lengths.append(lengths[i] + 1)
            line.append(at[before])
        i += 1
    return Wires(names, labels, tuple(regions), tuple(lengths),
                 tuple(tuple(row) for row in inputs), (names, rules, reports))


def maps(names, functions, reports=None):
    """Convenience for a list of total functions with integer destinations."""
    names = tuple(names)
    rules = []
    for f in functions:
        f = tuple(f)
        if any(type(i) is not int or not 0 <= i < len(names) for i in f):
            raise ValueError("invalid destination")
        rules.append(tuple(1 << i for i in f))
    return compile_wires(names, rules, reports)
