"""Independent event-word placements against the counter grid."""
from collections import Counter
from itertools import product
import json
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from inlets import Receiver, possible
import positions


def sweep(alphabet, caps):
    results = []
    lists = ["".join(word) for n in range(4) for word in product(alphabet, repeat=n)]
    for cap in caps:
        c = Counter()
        for words in product(lists, repeat=3):
            original = positions.possible(words, cap, alphabet)
            received = possible(words, cap)
            assert received == original, (words, cap, original, received)
            c["records"] += 1
            if received is None:
                c["conflicts"] += 1
                continue
            assert len(received) == 2 * sum(map(len, words))
            for options in received.values():
                if not options:
                    raise AssertionError("a possible report must have some outcome")
                if options == {None}:
                    c["no_partner"] += 1
                elif None in options:
                    c["may_lack_partner"] += 1
                elif len(options) == 1:
                    c["fixed_partner"] += 1
                else:
                    c["has_partner_but_open"] += 1
        results.append(dict(alphabet=alphabet, cap=cap, **c))
    return results


def varied():
    count = 0
    for words in ((), ("",), ("b",), ("aba", ""), ("aa", "aa"),
                  ("aaa", "aa", "b", "a"), ("a", "ab", "b", "ab", "a", "b"),
                  ("aa", "bb", "ab", "ba", "a", "b", "bb", "aa")):
        for cap in range(5):
            assert possible(words, cap) == positions.possible(words, cap, "ab")
            count += 1
    live = Receiver(5)
    for name, mark in (("other", "sun"), ("west", "sun"),
                       ("west", "rain"), ("late", "snow")):
        live.take(name, mark)
    assert live.on("other", 0, "silent") == {None}
    assert live.on("other", 0, "west") == {0, None}
    assert live.on("late", 0, "west") == {None}
    return count


def contrast():
    words = ("aba", "cac", "bcc")
    key = (1, 1, 0)
    strict = positions.possible(words, 5)
    repeated = positions.possible(words, 5, repeats=True)
    slack = positions.possible(words, 6)
    assert strict[key] == {2} and 0 in repeated[key]
    assert None in slack[key]
    assert possible(words, 4) is None
    assert possible(words, 5) == strict and possible(words, 6) == slack
    source = "cabac"
    trial = [(1, 2, 3), (0, 1, 4), (2, 4, 4)]
    assert all(p in positions.placements(source, word, True) for p, word in zip(trial, words))
    assert trial[0][0] == trial[1][1]

    def one_based(answers):
        return sorted(i+1 for i in answers if i is not None) + (["none"] if None in answers else [])

    return dict(positions_in_A=list(words[0]), local_words=words,
                strict=one_based(strict[key]), with_repeats=one_based(repeated[key]),
                with_one_more_event=one_based(slack[key]),
                repeated_source=source, one_based_positions=[[p+1 for p in row] for row in trial])


if __name__ == "__main__":
    print(json.dumps(dict(grants=contrast(), varied_words=varied(),
                          sweeps=sweep("ab", range(5)) + sweep("abc", [5])),
                     sort_keys=True, indent=2))
