"""Constant high at four linked four-state sites with no other storage."""
import json
from collections import Counter


def least(bits):
    return next(k for k in range(1, len(bits)+1)
                if bits == bits[:k] * (len(bits)//k))


def four(p):
    return any(p % k == 0 and p//k <= b
               for a, b in [(4, 64), (16, 16)] for k in range(1, a+1))


def many(p):
    for k in range(2, 65):
        while p % k == 0:
            p //= k
    return p == 1


def cycle(table, family):
    base = [(table >> (2*j)) & 3 for j in range(8)]
    laws = [base[:7]+[base[7] ^ (int(i == 0) if family else i)] for i in range(4)]
    state, seen, trace = (3, 3, 3, 3), {}, []
    while state not in seen:
        seen[state] = len(trace)
        trace.append(state)
        state = tuple(laws[i][2*s + (state[i-1] >> 1)] for i, s in enumerate(state))
    j = seen[state]
    return trace[:j], trace[j:]


def describe(table, family):
    prefix, loop = cycle(table, family)
    acts = ''.join(str(s[0] >> 1) for s in loop)
    return dict(table=table, base=''.join(str((table >> (2*j)) & 3) for j in range(8)),
                transient=len(prefix), cycle=len(loop), act_period=least(acts),
                acts=acts, first_state_on_loop=''.join(map(str, loop[0])))


def sweep(family):
    hist, hidden, examples = Counter(), Counter(), {}
    for i in range(65536):
        _, loop = cycle(i, family)
        p = least([row[0] >> 1 for row in loop])
        hidden[len(loop)] += 1
        hist[p] += 1
        examples.setdefault(p, i)
    failures = {}
    for name, allows in [('four_members', four), ('any_number', many)]:
        selected = [p for p in hist if not allows(p)]
        first = min((examples[j] for j in selected), default=None)
        failures[name] = dict(exclusions=sum(hist[j] for j in selected),
                              periods=sorted(selected),
                              first=None if first is None else describe(first, family))
    assert sum(hist.values()) == 65536
    return dict(family=family, private_period=hist, state_period=hidden,
                maximum_private=describe(examples[max(hist)], family), rivals=failures)


if __name__ == '__main__':
    products = [a*b for a in range(1, 65) for b in range(1, (16 if a <= 16 else 4)+1)]
    for p in range(1, 257):
        assert four(p) == any(j % p == 0 for j in products)
    print(json.dumps([sweep(0), sweep(1)], indent=2, sort_keys=True))
