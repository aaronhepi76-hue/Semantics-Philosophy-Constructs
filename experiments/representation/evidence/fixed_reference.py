"""Replay fixed contacts from the exposures. Compare whole words before hashing."""

import json
import sys
from collections import defaultdict
from hashlib import sha256
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from identity_reference import COLUMNS, O, UNIT, VISUAL, prepare, present, write


def copy_table(table):
    return [row[:] for row in table]


def remove(table, group):
    for i, j in combinations(group, 2):
        share = UNIT // (len(group) - 1)
        table[i][j] -= share
        table[j][i] -= share


def read(table, masks, *, omit_replies=False):
    word = bytearray()
    for mask in masks:
        response = present(table, mask)
        word.append(O in response)
        if omit_replies:
            # Undo only this simultaneous increment before the next forced frame.
            remove(table, response)
    return bytes(word)


def unchanged(row, masks):
    # With no writes, each forced frame replaces all pulses. Only o needs reading.
    total = sum(row)
    return bytes(mask.bit_count() * total > 12 * sum(
        row[i] for i in VISUAL if mask & (1 << i)) for mask in masks)


def classes(keys):
    groups = defaultdict(list)
    for first, key in enumerate(keys):
        groups[key].append(first)
    return list(groups.values())


def summary(words):
    # Each bit is a byte 0 or 1. Concatenate in ascending first-mask order.
    return dict(length=len(words[0]), words=len(set(words)),
                sha256=sha256(b"".join(words)).hexdigest())


def replay(schedules):
    for name, masks in schedules.items():
        if not isinstance(masks, list) or any(
                type(m) is not int or not 0 <= m < 512 for m in masks):
            raise ValueError(f"Invalid schedule {name}")
    fixed = schedules["fixed"]
    base = prepare()
    states = []
    ordinary = {name: [] for name in schedules}
    frozen, off, late = [], [], []
    pair = (0b11, 0b10001)  # 12 and 15
    probes = (1, (1 << 1) | (1 << 2) | (1 << 7))  # 1 then 238
    contrast, deleted = [], []
    for first in range(512):
        table = copy_table(base)
        response = present(table, first)
        states.append((response, tuple(map(tuple, table))))

        off.append(unchanged(base[O], [first, *fixed])[1:])
        frozen.append(read(copy_table(table), fixed, omit_replies=True))
        assert frozen[-1] == unchanged(table[O], fixed)

        # Subtract the first direct write only after the response has written.
        lit = [i for i in VISUAL if first & (1 << i)]
        remove(table, lit)
        late.append(read(copy_table(table), fixed))
        if first in pair:
            deleted.append(read(copy_table(table), probes))
        write(table, lit)
        assert tuple(map(tuple, table)) == states[-1][1]
        if first in pair:
            contrast.append(read(copy_table(table), probes))

        for name, masks in schedules.items():
            ordinary[name].append(read(copy_table(table), masks))

    groups = classes(states)
    merged = [group for group in groups if len(group) > 1]
    assert merged == [[1 << i for i in column] for column in COLUMNS]
    assert len(groups) == 506 and classes(ordinary["fixed"]) == groups
    assert set(off) == {bytes(mask != 0 for mask in fixed)}
    assert {1 << i for i in VISUAL} <= set(fixed) and len(set(frozen)) == 43
    assert frozen[0] == frozen[7] and states[0][0] != states[7][0]
    assert late[pair[0]] == late[pair[1]] and deleted[0] == deleted[1]
    assert contrast == [bytes([1, 1]), bytes([1, 0])]
    return dict(
        pictures=len(states), states=len(groups), merged=merged,
        ordinary={name: summary(words) for name, words in ordinary.items()},
        fixed_controls=dict(frozen_row=summary(frozen), all_off=summary(off),
                            late_direct_removal=summary(late)),
    )


if __name__ == "__main__":
    schedules = json.loads((HERE / "sequence.json").read_text())
    print(json.dumps(replay(schedules), separators=(",", ":")))
