"""A recipient. No external arities, tables, correctness test or requested part."""
from itertools import product


class ContactError(Exception):
    """A supplied condition for the construction failed in a detectable way."""


def possible(opening, fixed, bound=None):
    """Retain all ways of finishing the promised whole, after contact."""
    letters = tuple(dict.fromkeys(opening))
    total = len(opening) - 1
    gaps = [x for x in letters if x not in fixed]
    cap = total if bound is None else min(bound, total)
    if any(j < 0 or j > cap for j in fixed.values()):
        return
    ranges = [range(min(cap, total // opening.count(t)) + 1) for t in gaps]
    for assigned in product(*ranges):
        row = {**fixed, **dict(zip(gaps, assigned))}
        remaining = 1
        for letter in opening:
            if remaining == 0:
                break
            remaining += row[letter] - 1
        else:
            if remaining == 0:
                yield {x: row[x] for x in letters}


def ends(word, arities):
    """For one retained arrangement, form the end of every part."""
    result = []
    for i in range(len(word)):
        due = 1
        for j in range(i, len(word)):
            due += arities[word[j]] - 1
            if due == 0:
                result.append(j+1)
                break
        else:
            raise ContactError("unfinished part")
    if not word or result[0] != len(word):
        raise ContactError("not one whole")
    return result


def replacements(word, boundaries, donor):
    """Automatic further acts. No returned values are consulted here."""
    return [word[:i] + donor + word[end:] for i, end in enumerate(boundaries)]


def blocks(x, k, unchanged, other, nonempty=False):
    """Generate every supplied arrangement of two kinds of block."""
    for mask in range(int(nonempty), 1 << k):
        yield x + ''.join(other if mask & (1 << i) else unchanged for i in range(k))


class Recipient:
    def __init__(self):
        self.opening = ""
        self.log = []

    def take(self, token):
        if len(token) != 1:
            raise ValueError("one mark at a time")
        self.opening += token

    def probe(self, stage, word):
        value = yield word
        self.log.append((stage, word, value))
        if value not in (0, 1):
            raise ContactError("the two-value construction needs a delivered bit")
        return value

    def activity(self, *, bound=None, catalogue_only=False, reverse=False):
        """Yield one string at a time. The only feedback is an ordinary bit.

        Normally the first stream was a whole. In catalogue_only it was
        just the list of marks and the caller must give a bound instead.
        """
        w = self.opening
        letters = list(dict.fromkeys(w))
        if not letters or self.log:
            raise ValueError("a fresh nonempty registration is required")
        if reverse:
            letters.reverse()
        if bound is None:
            if catalogue_only:
                raise ValueError("give a declared bound for this version")
            bound = len(w) - 1
        if type(bound) is not int or bound < 0:
            raise ValueError("the arity bound must be a nonnegative integer")
        z = w[-1]
        default = yield from self.probe("calibrate", z+z)
        # With no promised whole, z is arbitrary. Two identical tokens
        # still cannot fill exactly one place between them.
        anchor = None
        seeds = letters if catalogue_only else [z]
        if not catalogue_only:
            if (yield from self.probe("last", z)) != default:
                anchor = z
        if anchor is None:
            for base in seeds:
                for t in letters:
                    for j in range(bound+1):
                        s = t + base*j
                        reply = yield from self.probe("obtain", s)
                        if reply != default and anchor is None:
                            anchor = s
        if catalogue_only and anchor is not None:
            z = anchor  # The only block known whole by this procedure.
        roots, inside, origins = {}, {}, {}

        def bind(target, t, j):
            if target.setdefault(t, j) != j:
                raise ContactError("incompatible counts")
            # First use to bind an arity, possibly after an earlier exposure.
            origins.setdefault(t, len(self.log)-1)

        if anchor is not None:
            for g in letters:
                for k in range(bound+1):
                    other = (g + anchor*k) if z == anchor else z
                    for word in blocks(g, k, anchor, other):
                        if (yield from self.probe("head", word)) != default:
                            bind(roots, g, k)
            for g, k in roots.items():
                for t in letters:
                    if t in roots:
                        continue
                    for j in range(bound+1):
                        for word in blocks(g, k, anchor, t + z*j, True):
                            if (yield from self.probe("within", word)) != default:
                                bind(inside, t, j)
        fixed = {**roots, **inside}
        forms = None if catalogue_only else list(possible(w, fixed, bound))
        if forms == []:
            raise ContactError("no parse of the promised whole fits")
        return dict(default=default, anchor=anchor, roots=roots, inside=inside,
                    first=origins, fixed=fixed, forms=forms)


def run(w, reply, **options):
    r = Recipient()
    for mark in w:
        r.take(mark)
    generator = r.activity(**options)
    word = next(generator)
    while True:
        result = reply(word)
        try:
            word = generator.send(result)
        except StopIteration as done:
            return done.value, r.log
