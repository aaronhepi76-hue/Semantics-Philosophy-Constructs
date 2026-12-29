"""Check two one-report senders and provide actual histories for forced distinctions."""
from collections import Counter, defaultdict
from itertools import combinations, product
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from first import members, name, record, table


def near_reader(a, b):
    # Any nonempty report shares an age with a double, provided a common example exists.
    return "-" not in (a, b) and (a == b or "D" in (a, b))


def recover(extra, five):
    return "5" if extra == "O" and five else extra


def far_reader(a, b):
    return bool(members(a) & members(b))


def first_reports():
    by_set, histories = {}, {}
    for r in table("first.csv"):
        abc = tuple(r[f] for f in "xyz")
        s = r["report"]
        assert name(set.intersection(*(set(x) for x in abc))) == s
        assert abc not in histories
        histories[abc] = s
        msg = (bool(int(r["five"])), *(r[f] for f in ("near", "near_extra", "far", "far_extra")))
        assert by_set.setdefault(s, msg) == msg
    pairs = sorted({x for t in histories for x in t})
    assert len(pairs) == 15 and set(histories) == set(product(pairs, repeat=3))
    assert len(by_set) == 23
    assert [len(set(m[i] for m in by_set.values())) for i in range(1, 5)] == [6, 5, 21, 14]
    return histories, by_set, pairs


def join(histories, gap):
    # Join the two triples only where their shared examples agree in order.
    # No join restriction when three additions have completely replaced the earlier triple.
    width = 2 - gap
    left, right = defaultdict(Counter), defaultdict(Counter)
    prefix, suffix = {}, {}
    for h, s in histories.items():
        last, front = h[3-width:], h[:width]
        left[last][s] += 1
        right[front][s] += 1
        prefix.setdefault((last, s), h)
        suffix.setdefault((front, s), h[width:])
    assert left.keys() == right.keys()
    counts, witness = Counter(), {}
    for shared, older in left.items():
        for a, b in product(older, right[shared]):
            counts[a, b] += older[a] * right[shared][b]
            h = prefix[shared, a] + suffix[shared, b]
            assert len(h) == 4 + gap and (histories[h[:3]], histories[h[-3:]]) == (a, b)
            witness.setdefault((a, b), " ".join(h))
    assert sum(counts.values()) == 15 ** (4 + gap)
    return counts, witness


def lower_bound(gap, states, outcomes, witness):
    # A common later report forces any correct first signal to separate the two cases.
    selected = ["-", "3", "4", "5", "6", "46"] if gap < 2 else [
        s for s in sorted(states) if "1" not in s and "9" not in s]
    need, free = (6, 5) if gap < 2 else (21, 14)
    assert len(selected) == need and sum("5" not in s for s in selected) == free
    for a, c in combinations(selected, 2):
        later = [s for s in sorted(states) if (a, s) in outcomes and (c, s) in outcomes
                 and outcomes[a, s] != outcomes[c, s]]
        assert later, (gap, a, c)
        b = min(later, key=lambda s: (len(s), s))
        yield (gap, a, c, b, witness[a, b], witness[c, b], int(outcomes[a, b]),
               int(outcomes[c, b]), int("5" not in a and "5" not in c))


def main():
    histories, message, alphabet = first_reports()
    reach = [("skipped", "first", "second", "sequences", "example", "required", "near_rule", "far_rule")]
    lower = [("skipped", "first_A", "first_B", "same_second", "history_A", "history_B",
              "answer_A", "answer_B", "both_without_five")]
    for gap in range(3):
        counts, witness = join(histories, gap)
        possible = {(a, b) for a, b in product(message, repeat=2) if gap == 2 or
                    any(members(a) | members(b) <= members(p) for p in alphabet)}
        assert possible == set(counts)
        outcomes = {}
        for (a, b), weight in sorted(counts.items()):
            five, n, ne, f, fe = message[a]
            five2, m, me, g, ge = message[b]
            assert five == ("5" in a) and five2 == ("5" in b)
            expected = bool(members(a) & members(b))
            outcomes[a, b] = expected
            close = near_reader(n, m)
            distant = far_reader(f, g)
            assert close == near_reader(recover(ne, five), recover(me, five2))
            assert distant == (far_reader(fe, ge) or (five and five2))
            assert gap == 2 or close == expected
            assert distant == expected
            reach.append((gap, a, b, weight, witness[a, b], int(expected), int(close), int(distant)))
        # The short rule has an actual failure if the two windows can be disjoint.
        if gap == 2:
            assert not outcomes["2", "7"] and near_reader(message["2"][1], message["7"][1])
        lower.extend(lower_bound(gap, message, outcomes, witness))
        print("Unseen additions", gap, "sequences", sum(counts.values()), "pairs", len(counts),
              "near rule disagreements on report pairs", sum(r[5] != r[6] for r in reach[1:] if r[0] == gap))
    record("deliveries.csv", reach)
    record("forced.csv", lower)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Leave assertions enabled.")
    main()
