"""D1 r1. Run with python3 -ISB check_many.py. No files read or written."""
from collections import Counter
from hashlib import sha256
from itertools import permutations, product
from typing import NamedTuple
from sys import argv

if not __debug__:
    raise SystemExit("Assertions must be on")


# Receiver. The only sources of case information are w and send(word).
def remember(known, head, count):
    assert known.setdefault(head, count) == count


def residual(w, known):
    """Use the supplied opening after collecting direct arity facts."""
    abc = tuple(dict.fromkeys(w))
    choices = [(known[c],) if c in known else range(len(w)) for c in abc]
    answers = []
    for vector in product(*choices):
        arity = dict(zip(abc, vector))
        slots = 1
        for c in w:
            if not slots:
                break
            slots += arity[c] - 1
        else:
            if slots:
                continue
            ends = []
            for i in range(len(w)):
                left, j = 1, i
                while left:
                    left += arity[w[j]] - 1
                    j += 1
                ends.append(j)
            answers.append((vector, tuple(ends)))
    assert answers
    return tuple(answers)


class Record(NamedTuple):
    default: object
    opening: object
    mode: str
    known: tuple
    options: tuple
    intervals: tuple
    representatives: tuple
    sweep_ends: tuple
    context: tuple
    roots: tuple


def receive(w, send):
    n, z = len(w), w[-1]
    abc = tuple(dict.fromkeys(w))
    d, observed = send(z + z), send(w)
    known, intervals, reps, sweep_ends = {}, [], {}, []
    context, roots = (), ()
    if observed != d:
        mode = "interval"
        ends = []
        for i in range(n):
            left = w[:i]
            passing = []
            for j in range(i + 1, n + 1):
                right = w[j:]
                once = left + w + right
                row = (send(w[i:j]) != d, send(once) != d,
                       send(left + once + right) != d)
                intervals.append((i, j, *row))
                if any(row):
                    passing.append(j)
            ends.append(passing[0])
        for i, c in enumerate(w):
            j, k = i + 1, 0
            while j < ends[i]:
                j = ends[j]
                k += 1
            assert j == ends[i]
            remember(known, c, k)
    else:
        reps[d] = w
        while True:
            before = tuple(reps)
            for c in abc:
                for k in range(n):
                    for values in product(before, repeat=k):
                        children = tuple(reps[v] for v in values)
                        trial = c + "".join(children)
                        value = send(trial)
                        if value == d:
                            continue
                        remember(known, c, k)
                        reps.setdefault(value, trial)
                        if not context and d in values:
                            j = values.index(d)
                            context = (c + "".join(children[:j]), "".join(children[j+1:]))
            sweep_ends.append(len(reps))
            if len(reps) == len(before):
                break
        roots = tuple(known.items())
        mode = "closure"
        if context:
            mode = "context"
            left, right = context
            for c in abc:
                if c in known:
                    continue
                for j in range(n):
                    trial = c + z * j
                    first, second = send(trial), send(left + trial + right)
                    if first != d or second != d:
                        remember(known, c, j)
    return Record(d, observed, mode, tuple(known.items()), residual(w, known),
                  tuple(intervals), tuple(reps.items()), tuple(sweep_ends), context, roots)


def binary_shortcut(w, send):
    """Literal two-round shortcut of 02. Only for negative controls."""
    z, n = w[-1], len(w)
    abc = tuple(dict.fromkeys(w))
    d, leaf = send(z + z), send(z)
    if leaf != d:
        B = z
    else:
        B = next((c + z*k for c in abc for k in range(n)
                  if send(c + z*k) != d), None)
        if B is None:
            return (), residual(w, {})
    known = {}
    for c in abc:
        for k in range(n):
            blocks = (z, B) if leaf == d else (B, c + B*k)
            for seq in product(blocks, repeat=k):
                if send(c + "".join(seq)) != d:
                    remember(known, c, k)
    fixed = tuple(known.items())
    missing = tuple(t for t in abc if t not in known)
    for c, k in fixed:
        for t in missing:
            for j in range(n):
                for flags in product((False, True), repeat=k):
                    if any(flags):
                        word = c + "".join(t + z*j if flag else B for flag in flags)
                        if send(word) != d:
                            remember(known, t, j)
    return tuple(known.items()), residual(w, known)


# Independent source. Tables in lexicographic order on (0,1,2).
V = (0, 1, 2)


def deliver(word, rules, default):
    """Right-to-left evaluation with a value stack."""
    stack = []
    for c in reversed(word):
        k, cells = rules[c]
        if len(stack) < k:
            return default
        index = 0
        for _ in range(k):
            index = 3 * index + stack.pop()
        stack.append(cells[index])
    return stack[0] if len(stack) == 1 else default


def contact(w, rules, default, method=receive):
    history = []
    letters = set(w)
    assert letters == set(rules)

    def send(word):
        assert word and letters.issuperset(word)
        value = deliver(word, rules, default)
        history.append((word, value))
        return value

    made = method(w, send)
    return made, tuple(history)


def support(rules, default):
    """True grammar, storing a union of attainable marks per value.

    Any one marked child witness can be used independently of the others.
    Neither query histories nor arity constraints enter this calculation.
    """
    sources = {}
    while True:
        previous = {v: frozenset(names) for v, names in sources.items()}
        for c, (k, cells) in rules.items():
            for args in product(previous, repeat=k):
                index = sum(v * 3**i for i, v in enumerate(reversed(args)))
                names = sources.setdefault(cells[index], set())
                names.add(c)
                for a in args:
                    names.update(previous[a])
        if previous == sources:
            break
    exposed = set().union(*(s for v, s in sources.items() if v != default))
    return exposed, set(sources)


def true_ends(w, vector):
    """Recursive descent independent of the receiver's weight tests."""
    counts = dict(zip(dict.fromkeys(w), vector))
    ends = [None] * len(w)

    def part(i):
        j = i + 1
        for _ in range(counts[w[i]]):
            j = part(j)
        ends[i] = j
        return j

    assert part(0) == len(w)
    return tuple(ends)


def alternatives(w, actual, exposed):
    """Short-word classification proved in derivation.md. No receiver inputs."""
    if len(w) == 3 and len(set(w)) == 3 and exposed <= {w[-1]}:
        return ((1, 1, 0), (2, 0, 0))
    if len(w) == 4:
        assert len(set(w)) == 4 and actual in ((1, 1, 1, 0), (2, 0, 1, 0))
        if actual == (2, 0, 1, 0):
            return ((1, 1, 1, 0), (2, 0, 1, 0))
    return (actual,)


# Analyst. These checks run only after the immutable record and contact log exist.
def audit(w, rules, default, record, history):
    n = len(w)
    actual = tuple(rules[c][0] for c in dict.fromkeys(w))
    ends = true_ends(w, actual)
    visible, values = support(rules, default)
    assert record.default == default
    assert record.opening == deliver(w, rules, default)
    expected = {c: rules[c][0] for c in visible}
    assert dict(record.known) == expected, (w, rules, record, expected)
    shapes = alternatives(w, actual, visible)
    assert record.options == tuple((a, true_ends(w, a)) for a in shapes)
    longest = max(len(k) for k, v in history)
    omitted, second, failed = 0, 0, False
    if record.mode == "interval":
        assert record.opening != default
        assert longest <= max(2, 3*n-2)
        assert len(history) == 2 + 3*n*(n+1)//2
        for i, j, alone, once, twice in record.intervals:
            if j < ends[i]:
                assert not any((alone, once, twice))
            if j == ends[i]:
                assert any((alone, once, twice))
                omitted += not (once or twice)
                second += not alone and not once and twice
        failed = bool(omitted)
    else:
        assert record.opening == default
        assert set(dict(record.representatives)) == values
        limit = n
        for _ in record.sweep_ends:
            limit = 1 + (n-1)*limit
        assert len(record.sweep_ends) <= len(values) <= 3
        assert longest <= max(2, limit)
        for v, word in record.representatives:
            assert deliver(word, rules, default) == v
        if record.context:
            left, right = record.context
            assert deliver(left + w + right, rules, default) != default
    return longest, failed, omitted, second


def census():
    digest = sha256()
    summary = Counter()
    by_mode, by_options, sweeps = Counter(), Counter(), Counter()
    print("CENSUS. Canonical opening, actual arities, cases, interval, closure,"
          " context, multiple shapes, wrapped-only failures, maximum length.")
    for w, vector in (("a", (0,)), ("ab", (1, 0)), ("aab", (1, 0)),
                      ("abb", (2, 0)), ("abc", (1, 1, 0)), ("abc", (2, 0, 0))):
        abc = tuple(dict.fromkeys(w))
        row = Counter()
        for tables in product(*(product(V, repeat=3**k) for k in vector)):
            rules = dict(zip(abc, zip(vector, tables)))
            record, history = contact(w, rules, 0)
            digest.update(repr((w, record, history)).encode("ascii") + b"\n")
            length, failed, omitted, second = audit(w, rules, 0, record, history)
            by_mode[record.mode] += 1
            by_options[len(record.options)] += 1
            if record.sweep_ends:
                sweeps[len(record.sweep_ends)] += 1
            row[record.mode] += 1
            row["total"] += 1
            row["multiple"] += len(record.options) > 1
            row["failed"] += failed
            row["longest"] = max(row["longest"], length)
            summary["systems"] += 1
            summary["acts"] += len(history)
            summary["longest"] = max(summary["longest"], length)
            summary["max_acts"] = max(summary["max_acts"], len(history))
            summary["omitted_true_intervals"] += omitted
            summary["wrapped_only_failed_systems"] += failed
            summary["requiring_second_wrap"] += second
            summary["context_used_on_new_head"] += bool(record.context and
                                                        len(record.known) > len(record.roots))
        print(w, vector, *(row[k] for k in ("total", "interval", "closure", "context",
                                            "multiple", "failed", "longest")))
    assert summary["systems"] == 238548
    assert summary["wrapped_only_failed_systems"] > 0
    assert summary["requiring_second_wrap"] > 0
    assert summary["context_used_on_new_head"] > 0
    print("Summary", dict(summary))
    print("Modes", dict(by_mode))
    print("Sweeps", dict(sweeps))
    print("Joint shape counts", dict(by_options))
    print("SHA256, ordered records and act histories", digest.hexdigest())


def recode(w, rules, default, perm, reverse):
    names = dict(zip(dict.fromkeys(w), w[::-1] if reverse else "ZQVT"))
    changed = {}
    for c, (k, cells) in rules.items():
        new = []
        for values in product(V, repeat=k):
            j = 0
            for v in values:
                j = 3*j + perm.index(v)
            new.append(perm[cells[j]])
        changed[names[c]] = (k, tuple(new))
    return "".join(names[c] for c in w), changed, perm[default], str.maketrans(names)


def controls(reverse=False):
    wrapped = {"h": (1, (0, 2, 0)), "x": (0, (1,))}
    double = {"h": (1, (1, 0, 0)), "x": (0, (0,))}
    hidden = {"g": (1, (0, 0, 0)), "h": (1, (1, 2, 0)), "x": (0, (0,))}
    first = {"f": (1, (0, 0, 0)), "g": (1, (0, 0, 1)),
             "h": (1, (0, 2, 2)), "x": (0, (1,))}
    other = dict(first, f=(2, (0,)*9), g=(0, (0,)))
    w = "fghx"
    prior, trace = contact(w, first, 0, binary_shortcut)
    alternative, trace2 = contact(w, other, 0, binary_shortcut)
    assert trace == trace2 and prior == alternative
    assert "g" not in dict(prior[0]) and len(prior[1]) == 2
    assert (deliver("ghx", first, 0), deliver("ghx", other, 0)) == (1, 0)
    print("CONTROLS, additional to the census.")
    print("Same literal binary shortcut on both fghx devices", prior)
    print("Identical acts and replies", len(trace), "SHA256", sha256(repr(trace).encode()).hexdigest())
    print("The independent probe ghx gives 1 and 0 respectively.")
    controls = (("wrapped", "hx", wrapped), ("second", "hx", double),
                ("expose", "ghx", hidden), ("first", w, first), ("other", w, other))
    recodings = 0
    for name, word, rules in controls:
        record, history = contact(word, rules, 0)
        info = audit(word, rules, 0, record, history)
        print(name, word, record)
        print("  acts", len(history), "max length", info[0],
              "SHA256", sha256(repr(history).encode()).hexdigest())
        if name == "wrapped":
            assert info[1]
            print("  full contact", history)
        elif name == "second":
            assert info[3]
        elif name == "expose":
            assert record.context and "g" in dict(record.known) and "g" not in dict(record.roots)
            assert record.sweep_ends == (2, 3, 3)
        else:
            assert ("ghx", int(name == "first")) in history
        for perm in permutations(V):
            translated, changes, error, tr = recode(word, rules, 0, perm, reverse)
            now, log = contact(translated, changes, error)
            audit(translated, changes, error, now, log)
            assert log == tuple((k.translate(tr), perm[v]) for k, v in history)
            assert now.options == record.options
            assert now.known == tuple((c.translate(tr), k) for c, k in record.known)
            recodings += 1
    print("Recodings with identical translated histories and options", recodings)


if __name__ == "__main__":
    if argv[1:] == ["--reverse"]:
        print("SUPPLEMENT. Reverse the original mark names in each control.")
        controls(reverse=True)
    else:
        assert len(argv) == 1
        controls()
        census()
    print("All assertions passed.")
