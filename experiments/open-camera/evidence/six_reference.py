"""Replay with python3 -ISB six_reference.py. No input files or receiver code.

For each velocity pair construct the actual paths at times -1 and 0. Enumerate
every possible subset of those paths consistent with the earlier picture.
Combine equal projections only after choosing a complete history. Every such
projection supplies exactly 64 partial observations of the second exposure.
"""
from collections import Counter
from itertools import combinations, product
import json

WIDTH, HEIGHT = 2, 3
FIELD = tuple((x, y) for y in range(HEIGHT) for x in range(WIDTH))
PIXEL = {p: 1 << j for j, p in enumerate(FIELD)}
Q = FIELD[1]
NAME = ("UL", "U", "UR", "L", "S", "R", "K", "D", "J")
VECTORS = tuple((x, y) for y in (-1, 0, 1) for x in (-1, 0, 1))
VEL = dict(zip(NAME, VECTORS))
BIT = {v: 1 << i for i, v in enumerate(NAME)}
OLD = {"A": "110101", "B": "110111"}
ALL_PAIRS = tuple(combinations(NAME, 2))
GRANTS = {
    "4": tuple(p for p in ALL_PAIRS
               if set(p) in ({"S", "R"}, {"S", "J"}, {"K", "R"}, {"K", "J"})),
    "6": tuple(p for p in ALL_PAIRS if set(p) <= {"S", "R", "K", "J"}),
    "36": ALL_PAIRS,
}
TRITS = tuple(tuple(i // 3**j % 3 for j in range(6)) for i in range(729))
DARK_TEST = sum(3**j for j in [0, 3, 4, 5])


def move(p, v, sign=1):
    dx, dy = VEL[v]
    return p[0] + sign * dx, p[1] + sign * dy


VISIBLE = sum(BIT[v] for v in NAME if move(Q, v) in PIXEL)
OUTSIDE = sum(BIT.values()) ^ VISIBLE


def paths(v):
    # Each velocity and starting coordinate identify a unique complete ray.
    starts = set(FIELD) | {move(p, v, -1) for p in FIELD}
    return tuple((p, move(p, v), BIT[v]) for p in sorted(starts))


RAYS = {v: paths(v) for v in NAME}


def project(chosen):
    image = marks = used = 0
    for source, dest, bit in chosen:
        image |= PIXEL.get(dest, 0)
        if source == Q:
            marks |= bit
        used |= bit
    return image, marks, used


def histories(pair, old):
    """One product choice per physical history. No mark is required to be unique."""
    rays = RAYS[pair[0]] + RAYS[pair[1]]
    groups = []
    for source, value in zip(FIELD, old):
        if value == "0":
            continue  # No ray starting here may occur.
        outgoing = [r for r in rays if r[0] == source]
        assert len(outgoing) == 2
        groups.append(tuple(project(chosen) for n in [1, 2]
                            for chosen in combinations(outgoing, n)))
    incoming = [r for r in rays if r[0] not in PIXEL]
    groups.extend((project(()), project((r,))) for r in incoming)
    counts = Counter()
    for history in product(*groups):
        image = marks = used = 0
        for light, routes, motions in history:
            image |= light
            marks |= routes
            used |= motions
        counts[image, marks, used] += 1
    assert sum(counts.values()) == 3**old.count("1") * 2**len(incoming)
    assert all(m and not (m & ~u) for _, m, u in counts)
    return counts


def observations(image):
    choices = [(0, 2 if image & PIXEL[p] else 1) for p in FIELD]
    return tuple(sum(t * 3**j for j, t in enumerate(ts))
                 for ts in product(*choices))


MATCHES = tuple(observations(i) for i in range(64))
assert all(len(set(indices)) == 64 for indices in MATCHES)


def responses(counts):
    full = [0] * 64
    frequencies = [0] * 64
    for (image, marks, _), n in counts.items():
        full[image] |= marks
        frequencies[image] += n
    masks = [0] * 729
    totals = [0] * 729
    for image, indices in enumerate(MATCHES):
        for i in indices:
            masks[i] |= full[image]
            totals[i] += frequencies[image]
    assert sum(totals) == totals[0] * 64
    assert all(bool(a) == bool(b) for a, b in zip(totals, masks))
    return masks, totals


def combine(records, pairs):
    # Only histories using a single velocity can occur under different pairs.
    # Each pair containing it gives the same singleton history projections.
    combined, singles = Counter(), {}
    for pair in pairs:
        entries = records[pair]
        for v in pair:
            only = Counter({key: n for key, n in entries.items() if key[2] == BIT[v]})
            assert sum(only.values()) == 2**(len(RAYS[v]) - len(FIELD))
            if v in singles:
                assert only == singles[v]
            else:
                singles[v] = only
                combined.update(only)
        mixed = BIT[pair[0]] | BIT[pair[1]]
        combined.update({key: n for key, n in entries.items() if key[2] == mixed})
    return combined


def key(pair):
    return "+".join(pair)


def labels(mask):
    return [v for v in NAME if BIT[v] & mask]


def summary(masks, totals):
    return {
        "prior_histories": totals[0],
        "history_contact_matches": sum(totals),
        "viable_contacts": sum(map(bool, totals)),
        "viable_complete_images": sum(bool(totals[i]) for i, ts in enumerate(TRITS)
                                      if 0 not in ts),
        "route_contacts": {v: sum(bool(m & BIT[v]) for m in masks)
                           for v in labels(masks[0])},
    }


def status(i, masks, totals, pairs, per_pair):
    return {
        "viable": bool(totals[i]),
        "histories": totals[i],
        "visible": labels(masks[i] & VISIBLE),
        "outside": labels(masks[i] & OUTSIDE),
        "cases_allowing_routes": {
            v: [key(p) for p in pairs if BIT[v] & per_pair[p][0][i]]
            for v in labels(masks[0])
        },
    }


def difference(indices):
    return {
        "count": len(indices),
        "by_number_of_contacts": [sum(6 - TRITS[i].count(0) == k for i in indices)
                                  for k in range(7)],
        "by_number_of_dark": [sum(TRITS[i].count(1) == k for i in indices)
                              for k in range(7)],
    }


def compare(pairs, maps, totals, per_pair):
    a, b = maps["A"], maps["B"]
    changed = [i for i in range(729) if a[i] != b[i]]
    differing = {
        "any": difference(changed),
        "viability": difference([i for i in range(729)
                                 if bool(totals["A"][i]) != bool(totals["B"][i])]),
        "visible": difference([i for i in changed if (a[i] ^ b[i]) & VISIBLE]),
        "outside": difference([i for i in changed if (a[i] ^ b[i]) & OUTSIDE]),
        "by_velocity": {v: difference([i for i in changed if (a[i] ^ b[i]) & BIT[v]])
                        for v in labels(a[0] | b[0])},
    }
    differing["examples"] = [
        {"index": i, "contact": "".join(".01"[t] for t in TRITS[i]),
         **{s: status(i, maps[s], totals[s], pairs, per_pair[s]) for s in OLD}}
        for i in changed
    ]
    return differing


def predicted(pairs, old, ts):
    # Isolated forecast check. Never used to construct a response.
    moves = {v for p in pairs for v in p}
    dark = {p for p, t in zip(FIELD, ts) if t == 1}
    if old == "B" and all(ts[j] == 1 for j in (0, 3, 4, 5)):
        moves.discard("S")
    return sum(BIT[v] for v in moves if move(Q, v) not in dark)


def main():
    records = {s: {p: histories(p, old) for p in ALL_PAIRS} for s, old in OLD.items()}
    per_pair = {s: {p: responses(records[s][p]) for p in ALL_PAIRS} for s in OLD}
    result = {
        "revision": "ed5689cad9ffb1dd063f4e20f373bf42037fc17c",
        "order": "ab/cd/ef, b marked. Contact index sum trit[j]*3**j, .01 = 0,1,2.",
        "earlier": OLD,
        "velocity_bits_low_to_high": NAME,
        "velocity_xy": VEL,
        "destinations_xy": {v: move(Q, v) for v in NAME},
        "rays": {v: {"touching": len(rs), "entries": sum(p not in PIXEL for p, _, _ in rs),
                     "exits": sum(q not in PIXEL for _, q, _ in rs)}
                 for v, rs in RAYS.items()},
        "counting": ("Each history is a set of paths. All paths through b are mark options. "
                     "Grant counts deduplicate single-velocity histories across cases. "
                     "Membership counts include each case separately."),
        "case_summaries": {
            key(p): {s: summary(*per_pair[s][p]) for s in OLD} for p in ALL_PAIRS
        },
        "grants": {}, "maps": {},
    }
    for grant, pairs in GRANTS.items():
        assert len(pairs) == int(grant)
        group = {"pairs": list(map(key, pairs))}
        maps, totals = {}, {}
        for s in OLD:
            maps[s], totals[s] = responses(combine(records[s], pairs))
            result["maps"][grant + "-" + s] = maps[s]
            member = [sum(per_pair[s][p][1][i] for p in pairs) for i in range(729)]
            assert all(n <= m for n, m in zip(totals[s], member))
            for i, mask in enumerate(maps[s]):
                union = 0
                for p in pairs:
                    union |= per_pair[s][p][0][i]
                assert mask == union
            group[s] = {
                **summary(maps[s], totals[s]),
                "prior_case_memberships": member[0],
                "case_membership_contact_matches": sum(member),
                "forecast_failures": [i for i, ts in enumerate(TRITS)
                                      if maps[s][i] != predicted(pairs, s, ts)],
                "four_dark": status(DARK_TEST, maps[s], totals[s], pairs, per_pair[s]),
            }
        group["differences"] = compare(pairs, maps, totals, per_pair)
        result["grants"][grant] = group
    print(json.dumps(result, sort_keys=True, separators=(",", ":")))


if __name__ == "__main__":
    main()
