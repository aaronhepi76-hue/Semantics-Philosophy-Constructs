"""Later contacts. A language fragment, a term reader and a directed colour contact.

Nothing here can consult the examiner's account of the earlier contacts.
"""
from dataclasses import dataclass
from itertools import permutations

from before import PLACEMENTS, SITES
from relations import Table


@dataclass(frozen=True, slots=True)
class Term:
    argument: int
    operation: str
    unit: int


def structural_contact(tokens):
    """Bounded mechanical decomposition of a five-place formal expression."""
    if len(tokens) != 5:
        raise ValueError('Expression length')
    left, argument, operation, unit, right = tokens
    if ((left, right) != ('(', ')') or argument not in (1, 2, 3)
            or operation not in ('+', '-') or unit != 1):
        raise ValueError('Out of range')
    return Term(argument, operation, unit)


def evaluate(term):
    """The toy evaluator returns a two-entry trace."""
    delta = term.unit if term.operation == '+' else -term.unit
    return term.argument, term.argument + delta


def numerical_contact(trace):
    if trace is None:
        return None
    if len(trace) != 2 or trace[0] not in (1, 2, 3) or trace[1] not in range(5):
        raise ValueError('Missing or malformed signal')
    return trace[1]


def unchanged(value):
    return value


class Arithmetic:
    """An allowed edit may replace either delivery independently."""

    def __init__(self, combined=False, term_line=unchanged, return_line=unchanged):
        self.combined = combined
        self.term_line = term_line
        self.return_line = return_line

    def relation(self, word):
        observations = []
        allowed = []
        for argument in (1, 2, 3):
            if self.combined:
                answer = argument + (1 if word == 'more' else -1)
                sent = heard = trace = delivery = None
            else:
                symbol = {'more': '+', 'fewer': '-'}[word]
                sent = ('(', argument, symbol, 1, ')')
                heard = self.term_line(sent)
                trace = evaluate(structural_contact(heard))
                delivery = self.return_line(trace)
                answer = numerical_contact(delivery)
            tests = []
            if answer is not None:
                for left in (1, 2, 3):
                    equal = left == answer
                    tests.append((left, answer, equal))
                    if equal:
                        allowed.append((left, argument))
            observations.append(dict(sent=sent, delivered_term=heard,
                                     evaluated=trace, delivered_trace=delivery,
                                     operand=answer, tests=tests))
        if any(o['operand'] is None for o in observations):
            return None, observations
        return tuple(allowed), observations


@dataclass(slots=True, eq=False)
class Route:
    site: int


@dataclass(frozen=True, slots=True)
class Directed:
    name: str
    site: int
    via: Route


class Colour:
    """A single later sampling operation. No count is returned."""
    def __init__(self, colours):
        if len(colours) != 3:
            raise ValueError('Expected three sites')
        self.colours = tuple(colours)

    def receive(self, directed):
        if directed is None:
            return None
        return directed.site, self.colours[directed.site]


def noun(token):
    if not (token.isalpha() and token.istitle() and token != 'Look'):
        raise ValueError('Expected a name')
    # Old placement columns are lower case. The prefix makes the types explicit.
    return 'name/' + token


class Recipient:
    """The existing filing still serves its old display after the additions."""

    def __init__(self, filing, arithmetic, off=0):
        self.filing = filing
        self.arithmetic = arithmetic
        self.input_words = []
        self.off = off
        self.incomplete = False
        self.joint = filing.evidence
        self.names = ()
        self.routes = {}
        self.refresh(off)

    def refresh(self, off):
        self.filing.display(off)  # validate permissions on old slots
        self.off = off
        self.rows = self.joint.possible(off)
        self.routes = {}
        if not self.incomplete and self.rows:
            for name in self.names:
                column = self.joint.columns.index(noun(name))
                choices = {r[column] for r in self.rows}
                if len(choices) == 1:
                    self.routes[name] = Route(choices.pop())

    def status(self, name):
        if self.incomplete:
            return 'missing'
        if not self.rows:
            return 'conflict'
        if name not in self.names:
            return 'unknown'
        return 'directed' if name in self.routes else 'open'

    def _attach(self, names, binding):
        self.names = tuple(dict.fromkeys(self.names + names))
        if len(self.names) > 3:
            raise ValueError('The grammar assumes at most three names')
        # The designer supplies injectivity. This step does not set a dictionary.
        all_names = Table.make(tuple(map(noun, self.names)),
                               ((sites, 0) for sites in permutations(range(3), len(self.names))))
        self.joint = self.joint.join(all_names).join(binding)
        self.refresh(self.off)

    def _claim(self, subject, word, other):
        noun(subject)
        noun(other)
        if subject == other:
            raise ValueError('The comparative fragment uses distinct names')
        allowed, evidence = self.arithmetic.relation(word)
        if allowed is None:
            # An incomplete utterance cannot be acted on. A fresh delivery is
            # required. Keep earlier constraints available for an independent use.
            self.incomplete = True
            self.refresh(self.off)
            return 'missing', evidence
        rule = Table.make(SITES + (noun(subject), noun(other)),
                          ((counts + (s, t), 0) for counts in PLACEMENTS
                           for s, t in permutations(range(3), 2)
                           if (counts[s], counts[t]) in allowed))
        self._attach((subject, other), rule)
        return 'asserted', evidence

    def feed(self, token):
        if (not token or len(token) > 16 or len(self.input_words) >= 7
                or any(ch.isspace() for ch in token)):
            raise ValueError('Only one bounded token per receipt')
        self.input_words.append(token)

    def end(self, point=None):
        words, self.input_words = tuple(self.input_words), []
        if self.incomplete:
            return 'missing', None
        match words:
            case ('Look', name):
                noun(name)
                # The selector receives only the saved route for this name.
                route = self.routes.get(name)
                return self.status(name), (None if route is None else
                                           Directed(name, route.site, route))
            case ('Quote', name, 'has', 'one', 'more' | 'fewer', 'than', other):
                noun(name)
                noun(other)
                return 'quoted', words[1:]
            case (name, 'is', 'here'):
                if point not in range(3):
                    raise ValueError('A point must accompany this occurrence')
                self._attach((name,), Table.make((noun(name),), [((point,), 0)]))
                return 'pointed', point
            case (name, 'has', 'one', ('more' | 'fewer') as word, 'than', other):
                return self._claim(name, word, other)
            case _:
                raise ValueError('Outside the specified language fragment')
