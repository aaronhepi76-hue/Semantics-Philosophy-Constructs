"""Replay one fixed picture tree on each copy, using only the reported bit at o."""

import json
from collections import Counter, defaultdict
from itertools import combinations, product
from math import lcm
from pathlib import Path


VISUAL = range(9)
COLUMNS = [range(i, 9, 3) for i in range(3)]
O = 9
HELPERS = (10, 11, 12)
UNIT = lcm(*range(1, 13))


def write(loads, group):
    if len(group) > 1:
        share = UNIT // (len(group) - 1)
        for i, j in combinations(group, 2):
            loads[i][j] += share
            loads[j][i] += share


def prepare():
    loads = [[0] * 13 for _ in range(13)]
    choices = [[(), *combinations(column, 2)] for column in COLUMNS]
    for left, middle, right in product(*choices):
        write(loads, left + middle + right)
    for h, i in product(HELPERS, VISUAL):
        for _ in range(5):
            write(loads, (h, i))
    write(loads, (O, HELPERS[0]))
    return loads  # Clearing writes nothing.


def present(loads, picture):
    # The forced frame replaces the last pulses before the intermediate frame.
    lit = [i for i in VISUAL if picture & (1 << i)]
    write(loads, lit)
    response = tuple(
        i for i, row in enumerate(loads)
        if (len(lit) - (i in lit)) * sum(row) > 12 * sum(row[j] for j in lit)
    )
    write(loads, response)
    return response


def identify(node, probe):
    depth = 0
    while isinstance(node, list):
        picture, quiet, pulse = node
        node = pulse if probe(picture) else quiet
        depth += 1
    return node, depth


def labels(node):
    if type(node) is int and -1 <= node < 512:
        if node != -1:
            yield node
        return
    if not isinstance(node, list) or len(node) != 3:
        raise ValueError("Invalid node")
    picture, quiet, pulse = node
    if type(picture) is not int or not 0 <= picture < 512 or quiet == pulse == -1:
        raise ValueError("Invalid probe or two empty branches")
    yield from labels(quiet)
    yield from labels(pulse)


def summarize(depths):
    counts = Counter(depths)
    return dict(min=min(counts), max=max(counts), histogram=dict(sorted(counts.items())))


def replay(tree):
    terminals = sorted(labels(tree))
    base = prepare()
    groups = defaultdict(list)
    depths = []
    for first in range(512):
        loads = [row[:] for row in base]
        pulses = present(loads, first)
        # The examiner's key includes every load and the last pulses.
        group = groups[pulses, tuple(map(tuple, loads))]
        group.append(first)
        answer, depth = identify(tree, lambda picture: O in present(loads, picture))
        if answer != group[0]:
            raise ValueError(f"First picture {first} reached {answer}, expected {group[0]}")
        depths.append(depth)

    merged = sorted(group for group in groups.values() if len(group) > 1)
    if merged != [[1 << i for i in column] for column in COLUMNS]:
        raise ValueError("Unexpected first-state mergers")
    representatives = sorted(group[0] for group in groups.values())
    # Each expected label was reached. Requiring one of each also rules out
    # extra leaves. The only permitted unused branches are single -1 markers.
    if terminals != representatives:
        raise ValueError("Tree leaves do not name each first state exactly once")
    return dict(
        pictures=len(depths), states=len(groups), merged=merged,
        probes_per_state=summarize(depths[i] for i in representatives),
        probes_per_picture=summarize(depths),
    )


if __name__ == "__main__":
    protocol = json.loads(Path(__file__).with_name("protocol.json").read_text())
    print(json.dumps(replay(protocol["tree"]), separators=(",", ":")))
