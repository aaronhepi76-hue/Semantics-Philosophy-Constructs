"""Compare the actual receiver with the job as read from the outside history."""
from collections import deque
from itertools import product
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from receivers import contact, digits, start, state, TABLES

OFFERS = list(product((0, 1), repeat=2))


def requirement(job, past):
    # Class of the outside history, needed private bit now.
    if job == 'adjacent':
        if "11" in past:
            return "double", 1
        return ("single", 1) if past.endswith("1") else ("clear", 0)
    if job == 'position':
        if "1" not in past:
            return "before a mark", None
        distance = len(past)-past.rindex("1")
        return "distance %s" % (distance % 3), int(distance % 3 != 0)
    if job != 'runs':
        raise ValueError(job)
    if "1" not in past:
        return "before a high", 0
    if past[past.index("1"):].count("0") % 2 == 0:
        return "even lows", 1
    if len(past.rsplit('0', 1)[-1]) % 2:
        return "odd lows odd tail", 0
    return "odd lows even tail", 1


def prepare(job, word):
    pair = start(job)
    for x in word:
        contact(pair, int(x))
    return pair


def step(job, past, x, offer):
    pair = prepare(job, past)
    old = state(pair)
    label, wanted = requirement(job, past)
    log = contact(pair, x, offer)
    assert log == contact(prepare(job, past), x, offer, reverse=True)
    if wanted is not None:
        assert log["fetched"][0] == "LR"[wanted], (job, past, log)
        assert int(log["pulse"][0]) == offer[wanted]
    for i, v in enumerate(old):
        assert log["fetched"][i] == "LR"[int(v)]
        assert int(log["pulse"][i]) == offer[int(v)]
        assert log["incoming"][i] == old[1-i]
        assert log["row"][i] == int(old[1-i]+v+str(x), 2)
    return log["after"]


def closure(job):
    # Each reference class is closed under each next mark by the definitions.
    todo, seen = deque([""]), {}
    while todo:
        w = todo.popleft()
        pair = prepare(job, w)
        label, wanted = requirement(job, w)
        key = (state(pair), label)
        if key in seen:
            continue
        observed = []
        for x in (0, 1):
            targets = {step(job, w, x, offer) for offer in OFFERS}
            assert len(targets) == 1
            ext = w+str(x)
            observed.append([targets.pop(), requirement(job, ext)[0]])
            todo.append(ext)
        seen[key] = dict(first=w, condition=label, stores=key[0],
                         required=wanted, after_0_1=observed)
    return list(seen.values())


def all_words(job, stop=9):
    # All complete words, with the first raw reading as well as each later use.
    total = constrained = 0
    for n in range(stop+1):
        for bits in product("01", repeat=n):
            pair = start(job)
            past = ""
            total += 1
            for x in bits:
                _, want = requirement(job, past)
                log = contact(pair, int(x))
                if want is not None:
                    assert int(log["pulse"][0]) == want, (job, past, log)
                past += x
            _, want = requirement(job, past)
            if want is not None:
                constrained += 1
                assert pair[0].level == want, (job, past)
    return dict(max_length=stop, words_including_empty=total,
                constrained_at_the_end=constrained, unspecified=total-constrained)


def broken(job, reverse):
    # Allow second updater to see a new bit. Look at the first changed A route.
    for n in range(1, 10):
        for bits in product("01", repeat=n):
            w = "".join(bits)
            want = requirement(job, w)[1]
            pair = start(job)
            for x in bits:
                contact(pair, int(x), reverse=reverse, sequential=True)
            if want is not None and pair[0].level != want:
                return dict(word=w, earlier_rule=state(prepare(job, w)),
                            wrong_rule=state(pair), required=want)
    return None


def check(job):
    a, b = TABLES[job]
    rows = [i for i in range(8) if a[i] != b[i]]
    assert len(rows) == 1 and rows[0] >= 4 and a[:4] == b[:4]
    graph = closure(job)
    return dict(tables=[a,b], different_row=rows[0], reachable=graph,
                contacts_by_priority=len(graph)*2*len(OFFERS),
                direct=all_words(job), sequential_A_first=broken(job,False),
                sequential_B_first=broken(job,True))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Leave assertions on")
    print(json.dumps({job: check(job) for job in TABLES}, indent=2))
