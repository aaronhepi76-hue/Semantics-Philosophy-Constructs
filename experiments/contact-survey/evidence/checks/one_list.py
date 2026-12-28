"""One active list, independent of the Colab implementation. Standard Python only.

Two nodes per variable. Node 2*i says variable i is zero and 2*i+1
says it is one. Negating either statement toggles the last bit.
The first 2*k variables refer to saved values. The remaining k are controls.
"""
from itertools import combinations
from pathlib import Path
from hashlib import sha256
import gzip
import json

RECORDS = Path(__file__).resolve().parents[1] / "records"


def require(ok, label):
    if not ok:
        raise ValueError(label)


def calibration(k, contact):
    """Retain exactly the refusals from every two-on contact, in order."""
    refused = []
    tested = 0
    for i, j in combinations(range(k), 2):
        answer = contact(i, j)
        require(answer in (0, 1), "contact reply")
        tested += 1
        if answer:
            refused.append((i, j))
    require(2 * tested == k * (k-1), "partial calibration")
    return tuple(refused), tested


def components(forward, reverse):
    """Two iterative traversals, without recursion or a transitive closure table."""
    seen = bytearray(len(forward))
    finishing = []
    for root in range(len(forward)):
        if seen[root]:
            continue
        todo = [root]
        while todo:
            node = todo.pop()
            if node < 0:
                finishing.append(~node)
            elif not seen[node]:
                seen[node] = 1
                todo.append(~node)
                todo.extend(forward[node])
    group = [-1] * len(forward)
    number = 0
    for root in reversed(finishing):
        if group[root] != -1:
            continue
        group[root] = number
        todo = [root]
        while todo:
            for node in reverse[todo.pop()]:
                if group[node] == -1:
                    group[node] = number
                    todo.append(node)
        number += 1
    return group


def possible(k, readings, refused, final):
    witness, nodes, arcs = assignment(k, readings, refused, final)
    return witness is not None, nodes, arcs


def assignment(k, readings, refused, final, fixed=()):
    """Returns (one witness or None, nodes, arcs) for this list and exactly this endpoint."""
    require(final in (0, 1), "endpoint")
    forward = [[] for _ in range(6*k)]
    reverse = [[] for _ in range(6*k)]

    def either(x, y):
        # "x or y" gives two directed implications.
        forward[x ^ 1].append(y)
        reverse[y].append(x ^ 1)
        forward[y ^ 1].append(x)
        reverse[x].append(y ^ 1)

    for a in range(2*k):
        # Either the sample was zero or its control hid this side.
        either(2*a, 4*k + 2*(a//2) + a%2)
    for a, b, v in readings:
        require(0 <= a < 2*k and 0 <= b < 2*k and v in (0, 1), "reading outside panel")
        either(2*a+v, 2*b+v)
    if final:
        for i, j in refused:
            require(0 <= i < j < k, "invalid pair")
            either(4*k + 2*i, 4*k + 2*j)
    for i, value in fixed:
        require(0 <= i < k and value in (0, 1), "bad fixed control")
        q = 4*k + 2*i + value
        either(q, q)
    arcs = sum(map(len, forward))
    groups = components(forward, reverse)
    if any(groups[x] == groups[x+1] for x in range(0, 6*k, 2)):
        return None, 6*k, arcs
    # A concrete witness, verified against each receipt and the measured pairs.
    values = [int(groups[x+1] > groups[x]) for x in range(0, 6*k, 2)]
    controls = values[2*k:]
    require(all(not values[a] or controls[a//2] == a%2 for a in range(2*k)), "visibility")
    require(all(v in (values[a], values[b]) for a, b, v in readings), "source")
    require(not final or not any(controls[i] and controls[j] for i, j in refused), "block")
    require(all(controls[i] == val for i, val in fixed), "fixed control")
    return values, 6*k, arcs


def long_input(d):
    k = 4 + 2*d
    chain = [0, *range(4, k), 2]
    requirements = [(i, j, 1 - t%2)
                    for t, (i, j) in enumerate(zip(chain, chain[1:]))]
    requirements.extend([(0, 3, 1), (1, 2, 1), (1, 3, 1), (2, 3, 0)])
    readings = tuple((2*i+1, 2*j+1, v) for i, j, v in requirements)
    return k, readings


def check_single():
    panels = json.loads(gzip.decompress((RECORDS/"large-panels.json.gz").read_bytes()))
    p = next(row["input"] for row in panels if row["id"] == 73)
    wired = set(map(tuple, p["gates"]))
    denied, n = calibration(p["k"], lambda i, j: (i, j) in wired)
    require(denied == ((7, 16),) and n == 153, "19-reading calibration")
    events = p["events"]
    full = [possible(p["k"], events, denied, v)[0] for v in (0, 1)]
    require(full == [True, False], "both end checks")
    # Discover the nonessential arrival without the examiner's core mask.
    restored = []
    for j in range(len(events)):
        offer = events[:j]+events[j+1:]
        if possible(p["k"], offer, denied, 1)[0]:
            restored.append(j+1)
    require(restored == [x for x in range(1, 21) if x != 12], "essential readings")
    require(p["core"] == sum(1 << (i-1) for i in restored), "core prediction")
    require(possible(p["k"], events[:11]+events[12:], denied, 0)[0], "core feasible")

    k, events = long_input(498)
    denied, tested = calibration(k, lambda i, j: (i, j) == (0, 1))
    require(denied == ((0, 1),), "pair assay")
    zero = possible(k, events, denied, 0)
    one = possible(k, events, denied, 1)
    require(zero == (True, 6000, 6002) and one == (False, 6000, 6004), "full long record")
    again = 0
    for j in range(len(events)):
        other = events[:j]+events[j+1:]
        can, nodes, arcs = possible(k, other, denied, 1)
        require(can and nodes == 6000 and arcs == 6002, f"withdrawal {j+1}")
        again += 1
    return dict(panel_73=dict(necessary_arrivals_counting_from_one=restored,
                              all_active_possible_0_and_1=full),
                chain=dict(controls=k, readings=len(events), pair_contacts=tested,
                           refusals=denied, nodes=one[1], arcs_for_one=one[2],
                           arcs_for_zero=zero[2], final_zero=zero[0], final_one=one[0],
                           single_withdrawals_restoring_one=again,
                           readings_sha256=sha256(json.dumps(events,separators=(",",":")).encode()).hexdigest()))


if __name__ == "__main__":
    print(json.dumps(check_single(), indent=2))
