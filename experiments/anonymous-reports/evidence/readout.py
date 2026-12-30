"""Re-examine the already specified contacts through an interface of calls alone."""
from collections import defaultdict
from functools import reduce
from itertools import product
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from transfer import MARKS, Bank, Subject, arrangements, covered, coupled, fetched, gate, table
from order_use import histories, name


def together(rows):
    return tuple(reduce(int.__or__, col) for col in zip(*rows, strict=True))


def via_calls():
    worlds = list(arrangements(MARKS))
    groups, old_effect = defaultdict(list), {}
    for r, (_, possible) in table(MARKS).items():
        if any(r):
            _, older = coupled(covered(*r))
            key, allowed = tuple(older.calls), gate(older)
        else:
            key, allowed = (), (3,)*8
        assert old_effect.setdefault(key, allowed) == allowed
        groups[key].append(possible)
    old, restricted, beyond = 0, 0, []
    for calls, answers in groups.items():
        # Two calculations. The first uses everything that could have caused
        # these exact ordered calls. The second uses just the pins, the
        # opposite bit at their partners and the two early group counts.
        union = together(answers)
        augmented = [tuple(1 << int(bit) for bit in word) for word in worlds
                     if all(int(word[i]) == v and int(word[i ^ 1]) != v for i, v in calls)]
        assert augmented and together(augmented) == union, calls
        assert all(m & n == n for m, n in zip(old_effect[calls], union))
        old += sum(v != old_effect[calls] for v in answers)
        restricted += sum(v != union for v in answers)
        if old_effect[calls] != union:
            beyond.append({"calls": [name(i)+"="+str(v) for i, v in calls],
                           "records": len(answers), "old": old_effect[calls],
                           "using_selection": union})
    assert (len(groups), old, restricted) == (49, 1078, 1014)
    return {"call_lists": len(groups), "old_extra": old,
            "extra_given_calls_alone": restricted,
            "records_recovered_in_full": old - restricted,
            "lists_with_tighter_results": beyond}


def ambiguous_ones():
    prior = ("UXY111ZW", "UX11YZW1")
    continuation = "0YZ11"

    def deliver(d, bank, word, local):
        for c in word:
            if c.isalpha():
                bank.data.append(local[len(bank.data)])
            d.add(c)

    counts = []
    for prefix, origins in zip(prior, ({3}, {2,3})):
        rows = histories(prefix+continuation)
        counts.append(len(rows))
        assert {r[3] for r in rows} == origins
        assert all(len({r[j] for r in rows}) >= 2 for j in (0, 1, 2, 4, 5))
    for local in product((0, 1), repeat=7):
        for swap in (False, True):
            a, b = Subject(), Subject()
            banks = Bank(), Bank()
            for d, bank, word in zip((a,b), banks, prior):
                deliver(d, bank, word, local)
            assert [k for k in vars(a) if vars(a)[k] != vars(b)[k]] == ["available"]
            assert (a.available, b.available) == (24, 28)
            if swap:
                a.available, b.available = b.available, a.available
            for d, bank in zip((a,b), banks):
                deliver(d, bank, continuation, local)
            if swap:
                a, b = b, a
                banks = banks[::-1]
            assert (a.candidates, b.candidates) == (8, 12)
            assert fetched(a, banks[0]) == {"read": "D", "equal": local[3] == 0}
            assert fetched(b, banks[1]) == {"read": "", "equal": None}
    return {"prefixes": prior, "continuation": continuation, "histories": counts,
            "stored_difference_at": "C", "seven_bit_patterns": 128,
            "ordinary": ["D", "CD"], "exchanged": ["CD", "D"],
            "all_ones_remain_individually_open": True}


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    print(json.dumps({"same_interface": via_calls(), "single_place": ambiguous_ones()}, indent=2))
