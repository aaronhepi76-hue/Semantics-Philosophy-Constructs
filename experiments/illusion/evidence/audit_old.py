"""Independently check the table and acts in Series 24. No modules from that study imported."""
import argparse
from collections import Counter
import gzip
from hashlib import sha256
from itertools import product
import json
from pathlib import Path

INPUTS = {
    "24-after.jsonl.gz": "a70ee707dfa916c5cb2135f4a24f305a5765311b3c348f689a12c59fb4ac3909",
    "24-conditions.jsonl.gz": "a2f63032f088e3d816a235b79d2a62d0a62996ba55525719c0803be0dd654e0c",
    "24-formed.jsonl.gz": "cd88b3b18da03d7da94a0df21e215e4076710aa9f0b2f0d140fc4aa659d54df2",
    "24-supply.json": "abb132363a86d97b20f195dbc0741d25a1b7b2f498725f42a00da5d5d0e618e8"
}


def audit(folder):
    for name, digest in INPUTS.items():
        if sha256((folder / name).read_bytes()).hexdigest() != digest:
            raise ValueError(f"Input edition mismatch for {name}")

    def read(key):
        with gzip.open(folder / f"24-{key}.jsonl.gz", "rt", encoding="utf8") as f:
            return [json.loads(r) for r in f]

    outer, formed, after = map(read, ("conditions", "formed", "after"))
    spec = json.loads((folder / "24-supply.json").read_text())
    kinds = ["aaB", "abA", "baB", "bbA"]
    assert spec["stock"] == ["aA", "bB"]
    assert [s.replace("aA", "").replace("bB", "") for s in spec["raw"]] == kinds
    settings = list(product([0, 1], repeat=4))
    assert len(spec["later"]) == len(settings) == 16
    assert len(outer) == len(formed) == len(after) == 768
    states, counts, checked = {}, Counter(), 0
    for number, ((table, a, b), record, result) in enumerate(zip(outer, formed, after)):
        assert number == result["index"]
        assert sorted(table) == [[0, 0], [0, 1], [1, 0], [1, 1]]
        order = [spec["raw"].index(t) for t in record["known"]]
        assert order in ([0, 1, 2, 3], [3, 2, 1, 0])
        assert record["calibration"] == [table[p] for p in order]
        readings = [table[a][0], table[b][1]]
        assert record["report"] == readings
        item = table.index(readings)
        assert result["selected"] == item
        label = "unchanged" if a == b else "old" if item == a else "current" if item == b else "neither"
        assert label == result["status"]
        counts[label] += 1
        key = (tuple(map(tuple, table)), tuple(order), a, b)
        assert key not in states
        states[key] = number
        shifted = order[(order.index(item) + 1) % 4]
        predictions = {
            "fixed": [item], "restored": [item], "switch": [shifted], "early_switch": [shifted],
            "first": [t for t in order if table[t][0] == readings[0]],
            "second": [t for t in order if table[t][1] == readings[1]], "none": order,
        }
        assert record["members"].keys() == record["acts"].keys() == predictions.keys() == result["outlets"].keys()
        for route, selection in predictions.items():
            members = [kinds[i] for i in selection]
            assert record["members"][route] == members
            assert len(record["acts"][route]) == len(result["outlets"][route]) == 16
            for h, ((left, right), bits) in enumerate(zip(spec["later"], settings)):
                assert record["acts"][route][h] == [left + k + right for k in members]
                answers = {bits[i] for i in selection}
                got = result["outlets"][route][h]
                assert got == (answers.pop() if len(answers) == 1 else "?")
                checked += 1
        assert result["expected"] == [bits[a] for bits in settings]
        impact = [h for h in range(16) if result["expected"][h] != result["outlets"]["fixed"][h]]
        assert len(impact) == (0 if item == a else 8)
    assert counts == dict(unchanged=192, old=192, current=192, neither=192)
    other = {}
    for (law, order, a, b), n in states.items():
        # BA in the reduced model vs the old AB table after transposition.
        m = states[(tuple((y, x) for x, y in law), order, a, b)]
        selected = law.index((law[b][0], law[a][1]))
        assert formed[m]["report"] == [law[a][1], law[b][0]]
        assert formed[m]["members"]["fixed"] == [kinds[selected]]
        assert after[m]["outlets"]["fixed"] == [bits[selected] for bits in settings]
        other[n] = m
    assert other[3] == 67
    assert formed[0] == formed[2] == formed[4] == formed[6]
    assert formed[0]["report"] == formed[197]["report"] and after[197]["selected"] == 1
    assert after[6]["expected"][4] == 1 and after[6]["outlets"]["fixed"][4] == 0
    examples = []
    for n in (0, 2, 3, 4, 6, 67, 197):
        rec, result = formed[n], after[n]
        table, a, b = outer[n]
        examples.append(dict(row=n, first=kinds[a], last=kinds[b], report=rec["report"],
                             table=table, selected=rec["members"]["fixed"][0],
                             frames_prepared=len(rec["acts"]["fixed"]),
                             placed_in_frame_4=rec["acts"]["fixed"][4][0],
                             machine_frame_4={k: v[4] for k, v in result["outlets"].items()},
                             examiner_earlier_frame_4=result["expected"][4],
                             remapped_row=other[n]))
    return dict(records=len(formed), counts=counts, checked_route_frame_pairs=checked,
                equal_formed_rows=[0, 2, 4, 6], transposed_tables=len(other), samples=examples)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Leave assertions enabled.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("records", nargs="?", type=Path,
                        default=Path(__file__).resolve().parents[2] / "connected/evidence/records")
    print(json.dumps(audit(parser.parse_args().records), sort_keys=True, indent=2))
