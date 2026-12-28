"""One-band light comparison. Print the record, without reading any saved results."""
from collections import defaultdict
from itertools import product
import json

LEVELS = (1, 2, 4)


def incoming(surface, local, reference):
    return surface * local, reference


def register(delivery, rule):
    """This operation only sees two readings and its supplied rule."""
    x, y = delivery
    if rule == "independent":
        possible = [s for s in LEVELS if any(s * light == x for light in LEVELS)]
    else:
        possible = [s for s in LEVELS if s * y == x]
        if rule == "endpoint" and not possible:
            if x < y * min(LEVELS):
                possible = [min(LEVELS)]
            elif x > y * max(LEVELS):
                possible = [max(LEVELS)]
        elif rule not in ("equal", "endpoint"):
            raise ValueError(rule)
    # Each trial starts with three empty class records. Only a singleton is used.
    marks = [0] * len(LEVELS)
    if len(possible) == 1:
        marks[LEVELS.index(possible[0])] += 1
    return {"candidates": possible, "marks": marks}


def used(record):
    return LEVELS[record["marks"].index(1)] if 1 in record["marks"] else None


def examiner(n):
    # Deduce constraints directly from indistinguishable deliveries.
    levels = [2 ** j for j in range(n)]
    targets = defaultdict(list)
    calibrated = {}
    for scene in product(levels, repeat=3):
        s, light, ref = scene
        pair = incoming(*scene)
        targets[pair].append(scene)
        if light == ref:
            assert pair not in calibrated
            calibrated[pair] = s
    assert len(calibrated) == n * n
    assert len(targets) == n * (2 * n - 1)
    assert all(len({s for s, _, _ in scenes}) == len(scenes) for scenes in targets.values())
    forced = {}
    for pair, scenes in targets.items():
        for scene in scenes:
            if pair in calibrated and calibrated[pair] != scene[0]:
                assert scene[1] != scene[2]
                forced[scene] = calibrated[pair]
    up = sum(s < f for (s, _, _), f in forced.items())
    down = len(forced) - up
    assert up == down == sum(j*j for j in range(1, n))
    lower = n**3 - len(targets)
    return (dict(levels=n, triples=n**3, equal=n**2, unique_pairs=len(targets),
                 forced_higher=up, forced_lower=down, free_split=n**3-n*n-up-down,
                 minimum_wrong_if_always_definite=lower),
            targets, calibrated, forced)


def complete_rules(groups, calibrated):
    """Exploratory follow-up. Enumerate rules, do not fit one to the cases."""
    keys = sorted(groups)
    options = [[calibrated[p]] if p in calibrated else sorted(s for s, _, _ in groups[p])
               for p in keys]
    free = [p for p, opts in zip(keys, options) if len(opts) > 1]
    policies = []
    for answers in product(*options):
        table = dict(zip(keys, answers))
        wrong = sorted(scene for pair in keys for scene in groups[pair] if table[pair] != scene[0])
        policies.append(dict(free_answers=[table[p] for p in free], wrong_triples=wrong))
    assert free == [(2, 4), (8, 1)]
    assert len(policies) == 4 and all(len(p["wrong_triples"]) == 12 for p in policies)
    endpoint = [used(register(p, "endpoint")) for p in free]
    assert endpoint == [1, 4]
    signatures = {tuple(p["free_answers"]): set(p["wrong_triples"]) for p in policies}
    difference = signatures[tuple(endpoint)] ^ signatures[(2, 2)]
    assert len(difference) == 4
    return dict(free_pairs=free, policies=policies, opposite_disagreements=sorted(difference))


def experiment():
    staged = []
    for scene in product(LEVELS, repeat=3):
        pair = incoming(*scene)
        # The examiner retains the actual scene. No target is passed into register.
        acts = {r: register(pair, r) for r in ("equal", "endpoint", "independent")}
        staged.append((scene, pair, acts))

    profile, groups, calibrated, forced = examiner(3)
    rows = []
    for scene, pair, acts in staged:
        s, local, ref = scene
        equal, endpoint, independent = [used(acts[k]) for k in ("equal", "endpoint", "independent")]
        assert equal == calibrated.get(pair)
        assert set(acts["independent"]["candidates"]) == {a for a, _, _ in groups[pair]}
        assert independent is None or independent == s
        assert endpoint in acts["independent"]["candidates"]
        if local == ref:
            assert equal == endpoint == s
        if scene in forced:
            assert equal == endpoint == forced[scene] != s
        assert (equal is not None and equal != s) == (scene in forced)
        rows.append(dict(triple=scene, readings=pair, acts=acts, compelled_error=scene in forced))
    counts = {}
    for key in ("equal", "endpoint", "independent"):
        outcomes = {"correct": 0, "higher": 0, "lower": 0, "empty": 0, "multiple": 0}
        for (s, _, _), pair, acts in staged:
            value = used(acts[key])
            if value is None:
                group = "multiple" if acts[key]["candidates"] else "empty"
            else:
                group = "correct" if value == s else ("higher" if value > s else "lower")
            outcomes[group] += 1
        counts[key] = outcomes
    assert counts["equal"] == dict(correct=9, higher=5, lower=5, empty=8, multiple=0)
    assert counts["independent"]["multiple"] > 0 and counts["independent"]["correct"] > 0
    assert [used(register((1, 2), k)) for k in counts] == [None, 1, 1]
    assert [used(register((2, 1), k)) for k in counts] == [2, 2, None]
    return dict(columns="triple = surface, local light, reference light. Marks in order 1, 2, 4.",
                predictions=profile, counts=counts, trials=rows,
                family=[examiner(n)[0] for n in range(1, 9)],
                follow_up=complete_rules(groups, calibrated))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Leave assertions enabled.")
    print(json.dumps(experiment(), sort_keys=True, indent=2))
