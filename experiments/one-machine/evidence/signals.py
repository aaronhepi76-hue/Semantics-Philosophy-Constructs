"""Outside comparisons of finite local transmission rules. No tape program.

A and B incur no delay signal other than an explicit unused window here.
The examiner universally varies the site values and the product demands.
"""

from collections import Counter
from itertools import product
import json

BIT = (0, 1)
PAIRS = tuple(product(BIT, repeat=2))


def exhaustive():
    """Two consecutive products after the first 'different'.

    Restrict the outside to equal-valued fresh sites, so B gets t then u
    regardless of the correct physical setting. Fix the initial y to 0.
    Only B can signal and there is no address return. There are 2 + 4
    decision points at B indexed by t and (t,u). Its own earlier settings
    and messages are determined by this prefix. No previous communication
    could have conveyed the fresh values before they arrived.

    For each complete B policy, a(x,history) is forced by each row.
    Check compatibility, giving A all its own past. The unused-window
    symbol '-' is explicitly recognized and costs no transmission.
    """
    choices = tuple(product(("-", "0", "1"), BIT))
    points = [(t,) for t in BIT] + list(PAIRS)
    attempts = Counter()
    feasible = Counter()
    one_case = {}
    for b in product(choices, repeat=len(points)):
        table = dict(zip(points, b))
        forced = {}
        consistent = True
        needed = 0
        for t, u in PAIRS:
            messages = ()
            for point in ((t,), (t, u)):
                signal, switch = table[point]
                messages += (signal,)
                for x in BIT:
                    a = (x * point[-1]) ^ switch
                    if forced.setdefault((x, messages), a) != a:
                        consistent = False
            needed = max(needed, sum(m != "-" for m in messages))
        attempts[needed] += 1
        if consistent:
            feasible[needed] += 1
            if not one_case:
                one_case = {"B": {"".join(map(str, k)): v for k, v in table.items()},
                            "A": {str(x) + ":" + "".join(h): a for (x, h), a in forced.items()}}
    assert sum(attempts.values()) == 6**6 and set(feasible) == {2}
    return dict(tested_by_maximum_spend=attempts, feasible=feasible,
                one_available_table_pair=one_case)


def take(x, y, instructions, places, policy, stock):
    """Run fixed protocols. The inspector knows x and y, each part sees only
    its own and whatever has crossed in the recorded direction.
    """
    held = None
    taken = []
    for n, (word, pair) in enumerate(zip(instructions, places, strict=True)):
        message = None
        if n == 0 and policy == "carry old":
            if not stock:
                break
            message = ("A to B", x)
            held = message[1]
            stock -= 1
        if word == "different" and (n != 0 or policy != "spend early"):
            a, b = x, y
        elif policy == "carry old":
            assert held is not None and word == "both"
            a, b = 0, held * y
        else:
            if not stock:
                break
            message = ("B to A", y)
            stock -= 1
            a, b = (x * message[1] if word == "both" else x ^ message[1]), 0
        site = a ^ b
        assert site == (int(x != y) if word == "different" else int(bool(x and y)))
        y = pair[site]
        taken.append(dict(mode=word, message=message, settings=[a, b], site=site,
                          return_to_B=y, remaining=stock))
    return taken


def constructions():
    sizes = Counter()
    for n in range(1, 5):
        for rest in product(("both", "different"), repeat=n-1):
            words = ("different", *rest)
            k = words.count("both")
            for x, y in PAIRS:
                for places in product(PAIRS, repeat=n):
                    direct = take(x, y, words, places, "current each time", k)
                    reverse = take(x, y, words, places, "carry old", 1)
                    assert len(direct) == len(reverse) == n
                    assert direct[-1]["remaining"] == reverse[-1]["remaining"] == 0
                    for d, r in zip(direct, reverse):
                        assert (d["site"], d["return_to_B"]) == (r["site"], r["return_to_B"])
                    if k:
                        spent = take(x, y, words, places, "spend early", k)
                        assert len(spent) < n and words[len(spent)] == "both"
                        for d, r in zip(direct, spent):
                            assert (d["site"], d["return_to_B"]) == (r["site"], r["return_to_B"])
                    sizes[n] += 1
    sample = {p: take(1, 1, ("different", "both", "both"),
                      ((1, 0), (0, 1), (1, 0)), p, 1 if p == "carry old" else 2)
              for p in ("current each time", "spend early", "carry old")}
    return dict(trials_by_length=sizes, example_x1_y1=sample)


if __name__ == "__main__":
    print(json.dumps(dict(two_products=exhaustive(), all_pairs=constructions()),
                     indent=2, sort_keys=True))
