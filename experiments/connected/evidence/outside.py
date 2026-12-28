"""Examiner's instrument and checks. Nothing here enters the recipient
other than letters of the opening, its end and replies to actual words."""
from functools import lru_cache
from itertools import product


class Device:
    def __init__(self, rules, default):
        self.rules = rules
        self.default = default
        for k, table in rules.values():
            assert len(table) == 2**k and set(table) <= {0, 1}

    def value(self, text):
        # Prefix evaluation with an explicit list of waiting calls.
        stack = []
        for index, t in enumerate(text):
            count, values = self.rules[t]
            if count:
                stack.append([count, values, 0])
                continue
            result = values[0]
            while stack:
                row = stack[-1]
                row[2] = row[2]*2 + result
                row[0] -= 1
                if row[0]:
                    break
                result = row[1][row[2]]
                stack.pop()
            else:
                return result if index+1 == len(text) else None
        return None

    def reply(self, text):
        value = self.value(text)
        return self.default if value is None else value

    def arities(self):
        return {t: k for t, (k, _) in self.rules.items()}

    def exposure(self):
        """Close pairs (value, marks used) from the leaves up.
        A mark is exposed if at least one positively valued term contains it.
        Keep all possible ingredient names per value by union, sufficient
        for the existential claim about each single name.
        """
        part, roots = {}, set()
        while True:
            old = {a: set(s) for a, s in part.items()}
            for t, (k, table) in self.rules.items():
                for args in product(old, repeat=k):
                    key = 0
                    for b in args:
                        key = 2*key+b
                    mark = table[key]
                    if mark != self.default:
                        roots.add(t)
                    names = part.setdefault(mark, set())
                    names.add(t)
                    for bit in args:
                        names.update(old[bit])
            if old == part:
                return roots, part.get(1-self.default, set())

    def check(self, w, result, log, *, bound=None, catalogue_only=False, **unused):
        actual = self.arities()
        assert set(w) == set(actual)
        if not catalogue_only:
            assert self.value(w) is not None
        k = (len(w)-1) if bound is None else bound
        assert max(actual.values()) <= k
        root, exposed = self.exposure()
        assert result["default"] == self.default
        assert set(result["roots"]) == root
        assert result["fixed"] == {t: actual[t] for t in exposed}
        assert set(result["first"]) == exposed
        assert {t for _, word, v in log if v != self.default for t in word} == exposed
        for t, i in result["first"].items():
            assert t in log[i][1] and log[i][2] != self.default
        length = max(len(attempt) for _, attempt, _ in log)
        limit = (1+k)*(1+k*k) if catalogue_only else 1+k*(1+k)
        assert length <= max(2, limit)
        if not catalogue_only:
            assert actual in result["forms"]
            assert {tuple(form[x] for x in sorted(actual)) for form in result["forms"]} == {
                r for r in openings(w) if max(r) <= k and all(s == actual[x] for x, s in zip(sorted(actual), r)
                                            if x in exposed)}
        return length


@lru_cache(None)
def openings(w):
    """A separate recognition test, building a forest from the right."""
    letters = sorted(set(w))
    out = []
    for v in product(range(len(w)), repeat=len(letters)):
        arity = dict(zip(letters, v))
        needed = 0
        for x in reversed(w):
            if needed < arity[x]:
                break
            needed += 1-arity[x]
        else:
            if needed == 1:
                out.append(v)
    return out


def study_cases():
    tables = list(product([0, 1], repeat=4))
    ends = [''.join(t) for t in product('uv', repeat=3) if len(set(t)) == 2]
    for x, y, s, default in product(tables, tables, ends, (0, 1)):
        rules = {'q': (2, x), 'r': (2, y), 'u': (0, (0,)), 'v': (0, (1,))}
        yield 'qr'+s, Device(rules, default)
