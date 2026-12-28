"""Property order and the time of use. The recipient sees no examiner labels."""
from collections import Counter
from hashlib import sha256
from itertools import permutations, product
import json

PIECES = ("aaB", "abA", "baB", "bbA")
PAIRS = ("00", "01", "10", "11")
ORDERS = {"AB": (0, 1), "BA": (1, 0)}
DESIGNS = ("keep", "fresh", "copy")
PROBES = ("none", "before", "after", "restore", "private")


def context(number):
    # Same sixteen later contexts as Series 24. Their replies are unavailable here.
    pattern = f"{number+2:05b}".translate(str.maketrans("01", "ab"))
    return "a" * 9 + "b" + pattern + "b", "B" * 10


FRAMES = tuple(context(f) for f in range(16))


def flip(memory, column):
    memory[column] = "1" if memory[column] == "0" else "0"


def prepare(panel, samples, design, probe):
    """Inputs are calibrated candidates, two column/value receipts and controls."""
    record = dict(samples)
    last = samples[-1][0]

    def match(pair):
        return next(piece for piece, code in panel if code == pair[0] + pair[1])

    if probe == "before":
        flip(record, last)
    # Between registration and composition.
    saved = match(record) if design == "keep" else None
    saved_pair = record.copy() if design == "copy" else None
    if probe in ("after", "restore"):
        flip(record, last)
    if probe == "restore":
        flip(record, last)
    if probe == "private":
        if saved_pair is None:
            raise ValueError("No private record in this design")
        flip(saved_pair, last)
    acts = []
    for prefix, suffix in FRAMES:
        if design == "keep":
            piece = saved
        elif design == "fresh":
            piece = match(record)
        elif design == "copy":
            piece = match(saved_pair)
        else:
            raise ValueError("Unknown design")
        acts.append(prefix + piece + suffix)
    return tuple(acts)


def evaluate(words):
    """Examiner decodes completed words under the specified finite reply table."""
    assert len(words) == 16
    used, answers = [], []
    for index, ((prefix, suffix), word) in enumerate(zip(FRAMES, words)):
        assert word.startswith(prefix) and word.endswith(suffix)
        piece = word[len(prefix):-len(suffix)]
        used.append(piece)
        answers.append((index >> (3 - PIECES.index(piece))) & 1)
    assert len(set(used)) == 1
    return used[0], answers


def label(x, early, late):
    if x == early:
        return "both" if early == late else "earlier"
    return "later" if x == late else "neither"


def stage():
    # The first and second pieces can differ. The table is supplied to the examiner.
    for codes, reverse, early, late in product(permutations(PAIRS), (False, True),
                                               range(4), range(4)):
        panel = tuple(zip(PIECES, codes))[::-1 if reverse else 1]
        for order, (first, second) in ORDERS.items():
            receipts = ((first, codes[early][first]), (second, codes[late][second]))
            acts = {(design, probe): prepare(panel, receipts, design, probe)
                    for design in DESIGNS for probe in PROBES
                    if probe != "private" or design == "copy"}
            yield (codes, reverse, early, late, order, receipts, acts)


def experiment():
    staged = list(stage())  # No later answers are available when these words are made.
    assert len(staged) == 24 * 2 * 16 * 2
    digest = sha256()
    for codes, rev, i, j, order, receipts, acts in staged:
        identity = (codes, rev, i, j, order, receipts, list(acts.items()))
        digest.update((json.dumps(identity, separators=(",", ":")) + "\n").encode())
    switches = Counter()
    selections = Counter()
    plain, examples = {}, []
    for codes, rev, i, j, order, receipts, acts in staged:
        base_words = acts["keep", "none"]
        chosen, outcomes = evaluate(base_words)
        index = PIECES.index(chosen)
        first, second = ORDERS[order]
        assert codes[index][first] == codes[i][first] and codes[index][second] == codes[j][second]
        cause = label(index, i, j)
        selections[f"{order} {cause}"] += 1
        plain[codes, rev, i, j, order] = (chosen, outcomes)
        uses = {}
        for (design, probe), words in acts.items():
            member, replies = evaluate(words)
            count_words = sum(a != b for a, b in zip(base_words, words))
            count_answers = sum(a != b for a, b in zip(outcomes, replies))
            should_change = (probe in ("before", "private") or
                             (probe == "after" and design == "fresh"))
            assert count_words == 16 * should_change
            assert count_answers == 8 * should_change
            expected = list(codes[index])
            if should_change:
                expected[second] = str(1 - int(expected[second]))
            assert codes[PIECES.index(member)] == "".join(expected)
            switches[design + " " + probe] += int(count_words > 0)
            uses.setdefault(design, {})[probe] = member
        if codes == PAIRS and not rev:
            examples.append(dict(earlier=codes[i], later=codes[j], order=order,
                                 heard="".join(v for k, v in receipts), used=codes[index],
                                 status=cause, member=chosen, uses=uses,
                                 answers=outcomes, frame4=base_words[4]))
    reversals = Counter()
    for (codes, rev, i, j, order), (word, answers) in plain.items():
        if order == "BA":
            continue
        other, other_answers = plain[codes, rev, i, j, "BA"]
        transpose = tuple(c[::-1] for c in codes)
        assert (other, other_answers) == plain[transpose, rev, i, j, "AB"]
        diff = sum(x != y for x, y in zip(codes[i], codes[j]))
        if diff == 0:
            assert word == other == PIECES[i]
        if diff == 1:
            assert {word, other} == {PIECES[i], PIECES[j]}
        if diff == 2:
            assert len({word, other, PIECES[i], PIECES[j]}) == 4
        reversals[f"{diff} properties differ"] += 1
    return dict(trials=len(staged), variants=sum(len(s[-1]) for s in staged),
                words=sum(len(s[-1]) * 16 for s in staged),
                staged_sha256=digest.hexdigest(), complete_sets_changed=switches,
                counts=selections, reversals=reversals, identity_calibration=examples)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Leave assertions enabled.")
    print(json.dumps(experiment(), sort_keys=True, indent=2))
