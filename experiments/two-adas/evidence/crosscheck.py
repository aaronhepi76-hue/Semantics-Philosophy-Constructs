"""Reconcile the host-independent descriptions with the actual stores and reads."""
import json
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import cuts
import limits
import rivals
from receivers import start, state, contact, TABLES
from examine import requirement
from histories import history


def direct(job):
    # Here comparisons that also use unreachable states check the specified
    # rule, not a claim that such states were actually reached from reset.
    count = 0
    seen = set()
    for a,b,x,linked in product((0,1),repeat=4):
        pair = start(job)
        pair[0].level, pair[1].level = a,b
        log = contact(pair, x, wiring="both" if linked else "apart")
        assert log["after"] == cuts.bits(cuts.step(job,(a,b),x,linked))
        if linked:
            seen.update(zip("AB",log["row"]))
        count += 1
    assert len(seen) == 16
    family = limits.one_row(job)
    matches = family['partner_high_solutions']
    assert len(matches) == 1
    assert tuple(family['partner_low']+matches[0][k] for k in "AB") == TABLES[job]
    return count


def references(job):
    q0, advance, read = rivals.LAWS[job]
    want, steps = limits.JOBS[job]
    count = 0
    for n in range(10):
        for marks in product((0,1), repeat=n):
            q = q0
            for x in marks:
                q = advance(q, x)
            word = cuts.bits(marks)
            assert read(q) == want[limits.follow(steps, word)] == requirement(job,word)[1]
            count += 1
    return count


def short_records(job):
    groups = cuts.examine(job)['earliest_equal_length']
    used = []
    for kind in groups['both_required']:
        for row in groups['both_required'][kind]:
            before, links, apart = [], [], []
            suffix = row.get('common_marks', '')
            for word in row['pasts']:
                assert state(history(job,word,'apart')[0]) == row['solo']
                for mode, save in (('both',links), ('apart',apart)):
                    pair,_ = history(job,word)
                    if mode == 'both':
                        before.append(state(pair))
                    for x in suffix:
                        contact(pair,int(x),wiring=mode)
                    save.append(contact(pair,0,wiring='apart')["pulse"][0])
            assert before == row['linked']
            assert len(set(links)) == 2
            if kind == 'needs_links':
                assert len(set(apart)) == 1 and suffix
            else:
                assert links == apart and not suffix
            used.append(dict(words=row['pasts'], after=before, extra=suffix,
                             stayed_linked=links, cut_early=apart))
    return used


def position_delivery():
    observations = []
    for wire in (None,0,1):
        def edit(t, old):
            return None, (wire if t == 2 else None)
        pair, record = history('position','100',change=edit)
        probe = contact(pair, 1, wiring="apart")
        arm = probe["fetched"][0]
        rival = rivals.delivery_trial(rivals.opposite_b,wire)
        assert arm == "L" and (arm != rival['disconnected_A']) == (wire == 0)
        observations.append(dict(edit=wire, contacts=record, read=probe, other=rival))
    return observations


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit("Leave assertions on")
    out = {j:dict(solo_and_linked=direct(j), references=references(j),
                  actual_cuts=short_records(j)) for j in TABLES}
    out["changed_delivery"] = position_delivery()
    print(json.dumps(out, indent=2))
