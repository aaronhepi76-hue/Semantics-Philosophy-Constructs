"""Two ways of making a further use of a continuing recipient's alternatives."""
from dataclasses import dataclass
from after import Directed, Route, noun
from before import PLACEMENTS, SITES
from itertools import permutations
from relations import Table


def add_total(ada, words):
    """A new, supplied utterance form and rule. No answer names a site."""
    match words:
        case (a, 'and', b, 'total', number) if a != b:
            amount = {'three': 3, 'four': 4, 'five': 5}[number]
        case _:
            raise ValueError('Not a total in the new fragment')
    rows = ((p + (i, j), 0) for p in PLACEMENTS
            for i, j in permutations(range(3), 2) if p[i]+p[j] == amount)
    ada._attach((a, b), Table.make(SITES + (noun(a), noun(b)), rows))


@dataclass(frozen=True)
class Report:
    count: int
    valid: bool
    occupied: frozenset


def summarize(count, assignments):
    return Report(count, bool(assignments), frozenset(i for row in assignments for i in row))


def export(ada):
    """Build from the recipient's retained alternatives alone."""
    if ada.incomplete:
        return None
    indices = [ada.joint.columns.index(noun(n)) for n in ada.names]
    return summarize(len(indices), tuple(tuple(r[i] for i in indices) for r in ada.rows))


def receive(report, n, fresh=True):
    """The recipient has already checked that this name has not been applied."""
    if report is None:
        return 'missing', None
    if not report.valid:
        return 'conflict', None
    if (not fresh and n > 1) or report.count != n-1:
        return 'open', None
    sites = set(range(n)) - report.occupied
    if len(sites) == 1:
        return 'directed', sites.pop()
    return 'open', None


def new_reader(name, report, fresh=True):
    noun(name)
    status, site = receive(report, 3, fresh)
    return status, None if site is None else Directed(name, site, Route(site))


def new_access(ada, name):
    """Wire a bare fresh-name directive to the existing introduction operation."""
    if ada.incomplete:
        return 'missing', None
    if name not in ada.names:
        ada._attach((name,), Table.make((), [((), 0)]))
    ada.feed('Look')
    ada.feed(name)
    return ada.end()


class LaterDirective:
    """A supplied change to how a bare designation reaches an operation."""
    def __init__(self, recipient, via_existing=False, delivery=lambda s: s):
        self.ada = recipient
        self.via_existing = via_existing
        self.delivery = delivery

    def hear(self, tokens):
        match tuple(tokens):
            case ('Look', name):
                noun(name)
                if self.via_existing or name in self.ada.names:
                    return new_access(self.ada, name)
                return new_reader(name, self.delivery(export(self.ada)))
            case _:
                raise ValueError('Expected a directive')
