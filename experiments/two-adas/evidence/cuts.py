"""Complete isolated states against A's future acts, agenda section 4.2.

Use only the published local rules. Each state below contains two bits, A
first. The examiner runs an isolated copy and a linked copy on the same past.
Only the examiner groups pasts by length and checks for a previous high.
"""

from collections import defaultdict, deque
from itertools import combinations, product
import json


LEVELS = (0, 1)
ZERO = (0, 0)


def step(job, state, mark, linked):
    a, b = state
    to_a, to_b = (b, a) if linked else ZERO
    if job == "adjacent":
        return (a & mark if to_a else a | mark,
                0 if to_b else b | mark)
    if job == "position":
        if mark:
            return 1, 1
        return int(a == to_a), int(b == to_b == 0)
    assert job == "runs"
    return (1 if to_a else a ^ mark,
            int(not b or mark) if to_b else b ^ mark)


def bits(values):
    return "".join(map(str, values))


def pulses(states):
    # A fetches a fresh value before either update, even on a high.
    return bits(LEVELS[a] for a, b in states)


def distinguish(job, states, linked, need_high=False):
    """Shortest common marks *before* a fresh differing pulse, or None.

    If either position history has no earlier mark, a required difference
    needs a high strictly before the read. This filter is external to step.
    """
    queue = deque([(states, "")])
    visited = set()
    while queue:
        pair, word = queue.popleft()
        eligible = not need_high or "1" in word
        if (pair, eligible) in visited:
            continue
        visited.add((pair, eligible))
        if eligible and pulses(pair) in ("01", "10"):
            return word
        for x in (0, 1):
            after = tuple(step(job, s, x, linked) for s in pair)
            queue.append((after, word + str(x)))
    return None


def layers(job):
    """All pasts until an exact length's set of endpoints recurs.

    Each next set is determined by this set alone. Pasts can be chosen
    independently within one layer, so all equal-length contrasts recur too.
    """
    layer = {(ZERO, ZERO, job != "position"): [""]}
    seen, history = {}, []
    while frozenset(layer) not in seen:
        seen[frozenset(layer)] = len(seen)
        history.append(layer)
        following = defaultdict(list)
        for (solo, linked, eligible), pasts in layer.items():
            for x in (0, 1):
                key = (step(job, solo, x, False), step(job, linked, x, True),
                       eligible or x == 1)
                following[key].extend(p + str(x) for p in pasts)
        layer = following
    return history, {"length": len(seen), "repeats": seen[frozenset(layer)]}


def example(job, pasts, solo, states, word):
    record = {"pasts": pasts, "solo": bits(solo), "linked": list(map(bits, states)),
              "A_now": pulses(states)}
    if not word:
        return record
    record["common_marks"] = word
    for linked, label in [(False, "A_after_cut_suffix"), (True, "A_after_linked_suffix")]:
        pair = states
        for x in word:
            pair = tuple(step(job, s, int(x), linked) for s in pair)
        record[label] = pulses(pair)
    return record


def examine(job):
    history, repeat = layers(job)
    classes, marked = defaultdict(dict), defaultdict(dict)
    first = {"both_required": {"immediate": [], "needs_links": []}}
    if job == "position":
        for name in ("one_unmarked", "both_unmarked"):
            first[name] = {"immediate": [], "needs_links": []}

    for length, layer in enumerate(history):
        for (solo, state, eligible), pasts in layer.items():
            classes[bits(solo)].setdefault(bits(state), min(pasts))
            if job == "position" and eligible:
                marked[bits(solo)].setdefault(bits(state), min(pasts))
        # Identical linked states always have identical future pulse streams.
        for u, v in combinations(layer, 2):
            (solo, s, valid), (other, t, valid2) = u, v
            if solo != other or s == t:
                continue
            scope = ("both_unmarked", "one_unmarked", "both_required")[valid + valid2]
            word = distinguish(job, (s, t), True)
            if word is None:
                continue
            if word and distinguish(job, (s, t), False) is not None:
                continue
            rows = first[scope]["needs_links" if word else "immediate"]
            if rows and len(rows[0]["pasts"][0]) < length:
                continue
            for p, q in product(layer[u], layer[v]):
                pasts, states = ((p, q), (s, t)) if p < q else ((q, p), (t, s))
                rows.append(example(job, pasts, solo, states, word))
    for categories in first.values():
        for rows in categories.values():
            rows.sort(key=lambda row: row["pasts"])

    # Include all distinct linked states sharing an isolated preparation,
    # even if their shortest representative pasts have different lengths.
    contrasts = sorted({(s, t) for group in classes.values()
                        for s, t in combinations(sorted(group), 2)})
    futures = {}
    for s, t in contrasts:
        states = (tuple(map(int, s)), tuple(map(int, t)))
        row = {"cut": distinguish(job, states, False),
               "intact": distinguish(job, states, True)}
        if job == "position":
            row["cut_need_high"] = distinguish(job, states, False, True)
            row["intact_need_high"] = distinguish(job, states, True, True)
        futures[s + " vs " + t] = row
    result = {"shortest_past_by_solo_then_linked": classes,
              "repeated_layer": repeat, "separating_marks": futures,
              "earliest_equal_length": first}
    if job == "position":
        result["shortest_marked_past_by_solo_then_linked"] = marked
    return result


if __name__ == "__main__":
    report = {
        "levels": {"left": LEVELS[0], "right": LEVELS[1]},
        "guide": [
            "Each state lists A then B. Each A pulse string lists the two pasts in order.",
            "Separating marks precede the next fresh read. Empty means immediate. Null means none.",
            "Cut or intact refers to the links during the common marks. The fresh read is private.",
            "The need_high cases require a high among the common marks before that read.",
            "The position layer also tracks prior marking for the examiner.",
            "Unmarked rows show actual uses only. An empty list means no qualifying pair.",
        ],
        **{job: examine(job) for job in ("adjacent", "position", "runs")},
    }
    print(json.dumps(report, indent=2, sort_keys=True))
