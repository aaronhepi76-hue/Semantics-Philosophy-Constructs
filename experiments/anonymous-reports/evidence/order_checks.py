"""Physical assignments for the first two checks in without-an-address-order.md."""
import json
import sys
from collections import Counter
from itertools import combinations, permutations, product
from pathlib import Path
from string import ascii_uppercase
from typing import NamedTuple

sys.path.insert(0, str(Path(__file__).resolve().parent))
from interleaved import Subject


def patterns(n, letters=""):
    """Name each new kind by the next unused letter, in order of first sight."""
    if len(letters) == n:
        yield letters
        return
    for kind in ascii_uppercase[:len(set(letters)) + 1]:
        yield from patterns(n, letters + kind)


def interleavings(letters, ones):
    size = len(letters) + ones
    for slots in combinations(range(size), len(letters)):
        tokens = ["1"] * size
        for i, kind in zip(slots, letters):
            tokens[i] = kind
        yield "".join(tokens)


def records(letters):
    for r in range(len(letters) + 2):
        for word in interleavings(letters, r):
            yield word
            for i, token in enumerate(word):
                if token == "1":
                    yield word[:i] + "0" + word[i + 1:]


def step(letters, worlds, token, limits):
    """Keep the entire ordered source tuple, even for interchangeable ones."""
    if token not in "01":
        return letters + token, worlds
    extended = []
    for sources, sent, zero in worlds:
        for i, kind in enumerate(letters):
            if i in sources:
                continue
            if token == "0":
                extended.append((sources + (i,), sent, i))
            elif sent.count(kind) < limits[kind]:
                extended.append((sources + (i,), sent + kind, zero))
    return letters, extended


def sole_bit(worlds):
    if not worlds:
        return 0
    i = worlds[0][2]
    return 1 << i if all(zero == i for _, _, zero in worlds) else 0


def constructions(letters, worlds, limits):
    """Try no additions and each one-kind addition, then every feasible run of ones."""
    additions = {""}
    for kind in set(letters):
        additions.add(kind * max(0, limits[kind] + 1 - letters.count(kind)))
    possible = trials = 0
    for extra in sorted(additions):
        branch = worlds
        while branch:
            trials += 1
            possible |= sole_bit(branch)
            _, branch = step(letters + extra, branch, "1", limits)
    return possible, trials


def direct_unit(word, letters, worlds, limits):
    """Enumerate a complete finite family, independent of the construction.

    A feasible suffix has at most one one per kind less those already sent.
    Keep only the earliest *new* arrival of each kind. A history using a
    deleted place can move its one to that earlier new arrival, as no second
    one of the kind is allowed and the zero is in the past. Conversely, any
    history of the shortened suffix can ignore all deleted arrivals. Thus the
    deletion preserves exactly the possible zero places, even for long waits.
    """
    kinds = sorted(set(letters))
    possible = trials = 0
    for size in range(len(kinds) + 1):
        for new in permutations(kinds, size):
            for ones in range(len(kinds) - word.count("1") + 1):
                for suffix in interleavings(new, ones):
                    seen, branch = letters, worlds
                    for token in suffix:
                        seen, branch = step(seen, branch, token, limits)
                    possible |= sole_bit(branch)
                    trials += 1
    return possible, trials


class Frame(NamedTuple):
    letters: str
    worlds: list
    expected: tuple
    trials: int


def examine(word, limits, memo):
    """Finish all physical assignments of every prefix before any comparison."""
    if word in memo:
        return memo[word]
    if word:
        prior = examine(word[:-1], limits, memo)
        letters, worlds = step(prior.letters, prior.worlds, word[-1], limits)
    else:
        letters, worlds = "", [((), "", None)]
    places = {zero for _, _, zero in worlds}
    installed = next(iter(places)) if len(places) == 1 else None
    mask = None if None in places else sum(1 << i for i in places)
    future, trials = (constructions(letters, worlds, limits) if mask else (mask, 0))
    memo[word] = Frame(letters, worlds, (not worlds, mask, installed, future), trials)
    return memo[word]


def compare(word, limits, states):
    subject = Subject(dict(limits))
    for end in range(len(word) + 1):
        if end:
            subject.add(word[end - 1])
        prefix = word[:end]
        actual = (subject.conflict, subject.candidates, subject.installed, subject.future())
        expected = states[prefix]
        if actual != expected:
            raise AssertionError((word, limits, prefix, "expected", expected, "got", actual))


def run():
    unit, varied, direct = Counter(), Counter(), Counter()
    checks = []
    for n in range(5):
        shapes = list(patterns(n))
        if len(shapes) != (1, 1, 2, 5, 15)[n]:
            raise AssertionError(("patterns", n, shapes))
        for letters in shapes:
            words = list(records(letters))
            if len(words) != len(set(words)) or len(words) != (3, 14, 65, 294, 1302)[n]:
                raise AssertionError(("records", letters, len(words)))
            kinds = sorted(set(letters))
            for values in product(*(range(letters.count(k) + 1) for k in kinds)):
                limits = dict(zip(kinds, values))
                is_unit = all(v == 1 for v in values)
                memo = {}
                for word in words:
                    frame = examine(word, limits, memo)
                    conflict, mask, installed, future = frame.expected
                    if is_unit and n <= 3 and mask:
                        found, trials = direct_unit(word, letters, frame.worlds, limits)
                        if found != future:
                            raise AssertionError((word, "direct", found, "constructed", future))
                        direct["feasible_records_with_zero"] += 1
                        direct["continuations_including_empty"] += trials
                    for totals in ([varied, unit] if is_unit else [varied]):
                        totals["records"] += 1
                        totals["prefix_visits_including_empty"] += len(word) + 1
                        totals["legal_assignments"] += len(frame.worlds)
                        if conflict:
                            totals["conflict"] += 1
                        elif mask is None:
                            totals["feasible_without_zero"] += 1
                        else:
                            totals["feasible_with_zero"] += 1
                            totals["settled"] += int(installed is not None)
                            totals["construction_trials"] += frame.trials
                            totals["possible_sole_places"] += future.bit_count()
                            totals["no_sole_in_constructions"] += int(not future)
                states = {w: f.expected for w, f in memo.items()}
                checks.append((words, limits, states))
                if is_unit:
                    checks.append((words, {}, states))
    regressions = {}
    for word in ("1X0", "X0X11"):
        memo = {}
        examine(word, {"X": 1}, memo)
        states = {w: f.expected for w, f in memo.items()}
        checks.append(([word], {}, states))
        regressions[word] = {
            "conflict": [states[word[:i]][0] for i in range(1, len(word) + 1)],
            "installed": [states[word[:i]][2] for i in range(1, len(word) + 1)],
        }

    # No receiver answers have been inspected in any family up to this point.
    for words, limits, states in checks:
        for word in words:
            compare(word, limits, states)
    return {
        "unit": unit,
        "all_allowances_including_unit": varied,
        "direct_unit_through_three_places": direct,
        "after_each_contact": regressions,
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
