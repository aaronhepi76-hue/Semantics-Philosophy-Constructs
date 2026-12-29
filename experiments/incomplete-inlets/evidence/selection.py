"""A reference to a local entry, never to a hidden event number."""
from dataclasses import dataclass
from inlets import partners


@dataclass(frozen=True, slots=True)
class Relation:
    status: str
    entries: tuple = ()
    missing: bool = False

    @property
    def reference(self):
        return self.entries[0] if self.status == "fixed" else None

    def common_value(self, positions):
        if not self.entries or self.missing:
            return None
        values = {positions[j-1] for j in self.entries}
        return next(iter(values)) if len(values) == 1 else None


def relate(stream, mark, candidates):
    """Use the order of this mark within one inlet as its private address."""
    if candidates is None:
        return Relation("conflict")
    slots = {idx: rank for rank, idx in enumerate(
             (i for i, item in enumerate(stream) if item == mark), start=1)}
    entries = tuple(sorted(slots[j] for j in candidates if j is not None))
    missing = None in candidates
    if not entries:
        assert missing
        return Relation("absent", (), True)
    if len(entries) == 1 and not missing:
        return Relation("fixed", entries)
    return Relation("open", entries, missing)


def current(receiver, source, j, other):
    candidates = receiver.on(source, j, other)
    if candidates is None:
        return Relation("conflict")
    return relate(receiver.words.get(other, ()), receiver.words[source][j], candidates)


def select(records, cap, source=1, mark="a", other=0):
    """Single marked occurrence on source. Records are ordered local strings."""
    if records[source].count(mark) != 1:
        raise ValueError("need exactly one occurrence on the source inlet")
    j = records[source].index(mark)
    return relate(records[other], mark, partners(records, cap, source, j, other))
