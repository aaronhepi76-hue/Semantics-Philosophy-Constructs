"""Examine transmissions, recipient reads and shortcuts at distinct times."""
from itertools import product
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from histories import history, HISTORIES
from receivers import contact, state
from examine import OFFERS, requirement


def changed(level, override):
    return 1-int(level) if override == "invert" else override


def travel(job, word, at, d=None, r=None):
    def edit(i, old):
        if i == at:
            return None, changed(old[0], d)
        if i == at+1:
            return changed(old[1], r), None
        return None, None
    pair, steps = history(job, word, change=edit)
    out, back = steps[at-1:at+1]
    cut = state(pair)
    first = contact(pair, 0, wiring="apart")
    assert first["pulse"] == cut
    return dict(start=out["old"], out=int(out["incoming"][1]),
                via=out["after"], back=int(back["incoming"][0]),
                then=back["after"], cut=cut,
                on_return=back["fetched"], after_cut=first["fetched"])


def mediation(job, word, at):
    normal = travel(job, word, at)
    results = []
    for d,r in product((None, 0, 1, "invert"), repeat=2):
        rec = travel(job, word, at, d, r)
        transmitted, returned = rec["out"], rec["back"]
        if r is None:
            assert returned == 1-transmitted
        assert rec["via"] == "1"+str(1-transmitted)
        if job == "adjacent":
            assert rec["cut"] == str(1-returned)+"0"
        elif job == "runs":
            assert rec["cut"] == str(returned)+"1"
        assert rec["cut"] == rec["then"]
        if d == "invert" and r == "invert":
            assert rec["cut"] == normal["cut"]
        if (d,r) in (("invert",None),(None,"invert")):
            assert rec["cut"][0] != normal["cut"][0]
        results.append(dict(put_out=d, put_back=r, observed=rec))
    repair = travel(job, word, at, 1-normal["out"], normal["back"])
    assert repair["via"] != normal["via"] and repair["cut"] == normal["cut"]
    assert travel(job, word, at) == normal
    return dict(word=word, outward_at=at, baseline=normal, conditions=results,
                restore_return_alone=repair)


def position():
    cases = []
    for i, w in enumerate(HISTORIES["position"]):
        for d,r in product((None,0,1),repeat=2):
            rec = travel("position", w, 7, d, r)
            assert rec["via"] == ["10","11"][i]
            assert rec["then"] == str(rec["back"])+"0"
            assert int(rec["cut"][0]) == 1-rec["back"]
            cases.append(dict(word=w, put_out=d, put_back=r, observed=rec))
    return cases


def transfers():
    base = [travel("runs", w, 6) for w in HISTORIES["runs"]]
    assert tuple(x['start'] for x in base) == ('11','01','11','10')
    assert tuple(x['cut'] for x in base) == ('01','11','01','11')
    x, y = base[0], base[3]
    assert x["out"] == y["out"] == 1 and x["back"] != y["back"]
    assert x["cut"][0] != y["cut"][0]
    return base


def use(job, word):
    base, _ = history(job, word)
    a, b = (u.level for u in base)
    examples, counts = [], {"trials": 0, "different_pulse": 0,
                            "different_branch_same_pulse": 0}
    assert a == requirement(job, word)[1]
    for x, fresh, flip_a, flip_b in product((0, 1), OFFERS, (0, 1), (0, 1)):
        pair, log = history(job, word)
        log.clear()
        pair[0].level ^= flip_a
        pair[1].level ^= flip_b
        sample = contact(pair, x, fresh, wiring="apart")
        i, j = a ^ flip_a, b ^ flip_b
        assert sample["fetched"] == "LR"[i]+"LR"[j]
        assert sample["pulse"] == str(fresh[i])+str(fresh[j])
        # The rival alone reads the whole word again.
        recomputed = requirement(job, word)[1]
        assert recomputed == a
        counts["trials"] += 1
        counts["different_pulse"] += fresh[recomputed] != fresh[i]
        counts["different_branch_same_pulse"] += (i != recomputed and
                                                  fresh[i] == fresh[recomputed])
        if not x and not flip_b:
            examples.append(dict(after_flip=flip_a, evidence=sample,
                                 with_raw_log=fresh[recomputed]))
        restore, _ = history(job, word)
        assert contact(restore, x, fresh, wiring="apart")["pulse"] == str(fresh[a])+str(fresh[b])
    for person, level in enumerate((a,b)):
        for which in (0,1):
            pair, _ = history(job, word)
            fresh = (int(which == 0), int(which == 1))
            response = contact(pair, 1, fresh, wiring="apart")
            assert int(response["pulse"][person]) == int(which == level)
    return dict(job=job, word=word, cut=state(base), counts=counts, comparisons=examples)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Leave assertions on")
    result = {job: [mediation(job,w,t) for w in HISTORIES[job][:2]]
              for job,t in (("adjacent",5),("runs",6))}
    result.update(position=position(), previous_B=transfers(),
                  private_read=[use(job,w) for job in HISTORIES for w in HISTORIES[job]])
    print(json.dumps(result, indent=2))
