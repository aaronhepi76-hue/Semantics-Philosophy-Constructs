"""The added recipients. No outside paths or pasts reach these routines."""
from collections import Counter
from dataclasses import dataclass
from itertools import permutations


def near(i, j):
    return (j-i) % 6 in (5, 0, 1)


def move(previous, places):
    """Bring each current position its predecessor's work.

    The location convention, one-to-one rule and bound are all supplied.
    No external names. We decline an ambiguous continuation in this study.
    """
    if not previous:
        return {j: None for j in places}
    orders = [a for a in permutations(previous)
              if len(a) == len(places) and all(near(i,j) for i,j in zip(a,places))]
    if len(orders) != 1:
        raise ValueError("no unique movement under the stated restriction")
    return {j: previous[i] for i,j in zip(orders[0],places)}


def contacts(report):
    values, branches = report
    if not branches:
        return tuple((j,x,"start") for j,x in values)
    if len(branches) != 1:
        raise ValueError("only one complete report allowed here")
    assert tuple(j for j,x in values)==tuple(k for k,_,_,v in branches[0])
    return tuple((j,x,vis) for (j,x),(k,_,_,vis) in
                 zip(values,branches[0],strict=True))


class Group:
    """One repeated sign accompanies a value until an exception arrives.

    The rule is general over equality of signs. It keeps no ordered archive.
    """
    def __init__(self):
        self.buckets = {}

    def add(self, x, signal):
        old = self.buckets.get(x)
        if old is None:
            self.buckets[x] = (signal, 1)
            return 'begin'
        if isinstance(old, tuple):
            other, n = old
            if other == signal:
                self.buckets[x] = (other, n+1)
                return 'continue'
            self.buckets[x] = Counter({other:n, signal:1})
            return 'split'
        old[signal] += 1
        return 'add'

    def entries(self):
        ans = []
        for x, obj in self.buckets.items():
            for sign,n in ((obj,) if isinstance(obj, tuple) else obj.items()):
                ans.append((x,sign,n))
        return tuple(sorted(ans))

    def raw(self):
        return tuple((x,'one',v) if isinstance(v,tuple) else (x,'divided',tuple(sorted(v.items())))
                     for x,v in sorted(self.buckets.items()))


class Record:
    """One of several isolated recipients of early arrivals."""
    def __init__(self, kind):
        self.kind = kind
        self.slots = {}

    def take(self, frames):
        slots = move(self.slots, tuple(j for j,_,_ in frames))
        activity = {}
        for j, x, sign in frames:
            v = slots[j]
            if self.kind == 'present':
                v = (v or frozenset()) | {x}
            elif self.kind == 'counts':
                v = v or Counter()
                v[x] += 1
            elif self.kind == 'ordered':
                v = (v or ()) + (x,)
            elif self.kind == 'group':
                v = v or Group()
                activity[j] = v.add(x,sign)
            elif self.kind == 'loose':
                values,marks,sums = v or (Counter(),Counter(),Counter())
                values[x] += 1
                marks[sign] += 1
                sums[sign] += x
                v = values, marks, sums
            else:
                raise ValueError(self.kind)
            slots[j] = v
        self.slots = slots
        return activity

    def deliver(self,j):
        v = self.slots[j]
        if self.kind == 'present':
            return tuple(sorted(v))
        if self.kind == 'counts':
            return tuple(v[x] for x in (1,2,3))
        if self.kind == 'group':
            return v.entries()
        if self.kind == 'loose':
            return tuple(tuple(sorted(k.items())) for k in v)
        return v


@dataclass(frozen=True)
class Last:
    level: int
    count: int
    change: str
    visit: str


def last_only(report):
    now, (branch,) = report
    assert tuple(j for j,x in now)==tuple(k for k,_,_,v in branch)
    return {j:Last(x,n,c,v) for (j,x),(k,n,c,v) in zip(now,branch,strict=True)}


def compare(x,n,total):
    diff = x*n - total
    return 'above' if diff>0 else 'below' if diff<0 else 'equal'


def alternatives(last, kind, message):
    """Use only the delivered envelope, no early records or actual old total."""
    n = last.count
    if kind == "ordered":
        counts = tuple(message.count(v) for v in (1,2,3))
        rows = [counts]
    elif kind == "counts":
        rows = [message]
    else:
        rows = [(a,b,n-a-b) for a in range(n+1) for b in range(n-a+1)]
        if kind == "present":
            rows = [r for r in rows if tuple(i for i,v in enumerate(r,1) if v)==message]
        elif kind != 'last' or message is not None:
            raise ValueError(kind)
    return tuple(sorted(r for r in rows if sum(r)==n and
                        compare(last.level,n,r[0]+2*r[1]+3*r[2]) == last.change))


def apply_scale(counts, scale):
    return tuple(sorted({sum(a*b for a,b in zip(r,scale,strict=True)) for r in counts}))


def one_occasion(rows, ordered, index):
    """Revalue only old 2 at index as 1. Without a dated exposure, keep
    both cases whenever any order of a compatible count permits both."""
    if ordered is not None:
        return (sum(ordered)-int(ordered[index]==2),)
    totals=set()
    for a,b,c in rows:
        old=a+2*b+3*c
        if b:
            totals.add(old-1)
        if a+c:
            totals.add(old)
    return tuple(sorted(totals))


def by_signal(entries, scales):
    return sum(n*scales[mark][x-1] for x,mark,n in entries)


class Recurrence:
    """Report membership immediately before registering a mark."""
    def __init__(self):
        self.seen=set()

    def receive(self, item):
        old = item in self.seen
        self.seen.add(item)
        return old


class Late:
    """Attach with no initial history. The pulse alphabet has no given meaning.

    A place on the first wire is kept apart from the same place on a second
    wire on the first pass. The later comparison drops the wire distinction.
    """
    def __init__(self, admit_repeats=False):
        self.lanes = {}
        self.common = Recurrence()
        self.admit_repeats = admit_repeats

    def take(self, frame):
        slots = move(self.lanes,tuple(j for j,_ in frame))
        entered,duplicates = [],[]
        for j,pulse in frame:
            if slots[j] is None:
                slots[j] = Recurrence()
            if slots[j].receive(j) and not self.admit_repeats:
                continue
            key = (j,pulse)
            entered.append(key)
            if self.common.receive(key):
                duplicates.append(key)
        self.lanes = slots
        return tuple(entered),tuple(duplicates)

    def state(self):
        return (tuple((j,tuple(sorted(b.seen))) for j,b in sorted(self.lanes.items())),
                tuple(sorted(self.common.seen)))


class Plates:
    """Each site starts blank. A duplicate sends a mark to the plate.
    An identical sweep of all plates makes a copy of their current marks.
    """
    def __init__(self):
        self.cells = ['.']*6

    def feed(self, marks):
        for j,mark in marks:
            self.cells[j]=mark

    def print_row(self):
        return ''.join(self.cells)
