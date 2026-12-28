"""Which of the original fields is still in use? Follow-up, after first analysis."""
from collections import Counter
import csv
import json
from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from apparatus import histories, trial, ROUNDS
from receiver import Register
from stage import acts, calibrate, refs


def replay():
    if not __debug__:
        raise SystemExit("Keep assertions on.")
    with (ROOT / "records" / "prepared.csv").open(encoding="ascii", newline="") as f:
        recorded = {(row["episode"], row["round"]): row for row in csv.DictReader(f)}
    assert len(recorded) == 5184
    tables = {name: calibrate(name, False, []) for name in ROUNDS}
    counts, examples = Counter(), {}
    for serial, h in enumerate(histories()):
        key = f"{serial:04d}"
        for name, table in tables.items():
            r = Register()
            trial(r, h)
            record = recorded.pop((key, name))
            link = r.attach(table)
            saved = r.contents()
            initial = acts(saved, link)
            assert refs(link) == record["links"] and initial == record["words"]
            counts["episodes"] += 1
            first, second = r.entries
            snapshot = [(x.age, x.value) for x in r.entries], r.late, r.elapsed

            first.age, second.age = second.age, first.age
            other = r.attach(table)
            assert acts(r.contents(), link) == initial
            assert other.records == tuple(sorted(1-i for i in link.records))
            assert other.delayed == link.delayed
            counts["references_changed_on_fresh_attachment"] += other != link
            first.age, second.age = second.age, first.age
            assert r.attach(table) == link

            r.late ^= 1
            fresh = r.attach(table)
            assert fresh.records == link.records and fresh.delayed != link.delayed
            assert acts(r.contents(), link) == initial
            changed = acts(r.contents(), fresh)
            assert (changed != initial) == bool(link.records)
            counts["delayed_edit_changed_words_when_reattached"] += changed != initial
            r.late ^= 1
            assert r.attach(table) == link and acts(r.contents(), link) == initial

            edits = {}
            for i, entry in enumerate(r.entries):
                entry.value ^= 1
                assert r.attach(table) == link
                copied_during = r.contents()
                copied_act = acts(copied_during, link)
                old_act = acts(saved, link)
                assert old_act == initial
                assert (copied_act != initial) == (i in link.records)
                assert copied_act == record["edit_" + "EL"[i]]
                counts["immediate_edits"] += 1
                counts["immediate_changed_in_new_copy"] += copied_act != initial
                counts["immediate_changed_in_old_copy"] += old_act != initial
                entry.value ^= 1
                assert acts(r.contents(), link) == initial
                assert acts(copied_during, link) == copied_act
                assert snapshot == ([(x.age, x.value) for x in r.entries], r.late, r.elapsed)
                edits["EL"[i]] = {"copy_before": old_act,
                                  "copy_during": copied_act, "copy_after": acts(r.contents(), link)}
            if key in {"0589", "0697", "0378", "0699", "0700"}:
                examples[key + "_" + name] = dict(initial=initial, selected=refs(link),
                    with_ages_exchanged_if_reattached=refs(other),
                    with_late_changed_if_reattached=changed, immediate_edits=edits)
    assert not recorded
    assert dict(counts) == dict(episodes=5184, references_changed_on_fresh_attachment=2688,
        delayed_edit_changed_words_when_reattached=3264, immediate_edits=10368,
        immediate_changed_in_new_copy=3840, immediate_changed_in_old_copy=0)
    return dict(counts=counts, examples=examples)


if __name__ == "__main__":
    print(json.dumps(replay(), sort_keys=True, indent=2))
