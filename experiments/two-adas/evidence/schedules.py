"""Every order of successful steps and legal offers on eight fixed words.

Merge only identical future configurations. Each node represents some number
of reaching prefixes, not a sample. Progress and path counts stay outside.
"""
from copy import deepcopy
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from programs import BLANK, NAMES, OTHER, TABLE_PROGRAMS, finished, fresh, take
from histories import HISTORIES, record


def inc(xs, i):
    return tuple(x+int(i == j) for j, x in enumerate(xs))


def snapshot(engine, offers, steps, expected, word):
    """The complete future-relevant key and checks on all queued letters."""
    views = [engine.view(w) for w in NAMES]
    sent, peer, outside, boxes = [], [], [], []
    for i,(state, tape, inbox) in enumerate(views):
        n, part = divmod(steps[i], 4)
        phase = state[0]
        assert phase in ("R","ED","WT","C")[part] and not tape
        assert state[1] == (expected[n]["old"] if n < len(word) else expected[-1]["after"])[i]
        sent.append(n + int(phase in "WC"))
        peer.append(n + int(phase in "DTC"))
        outside.append(n + int(phase in "EWTC"))
        assert n <= offers[i] <= min(len(word), n+1)
        assert outside[i] <= offers[i]
        boxes.append((state, tuple(sorted(tape.items())), inbox))
    for i,(_,_,inbox) in enumerate(views):
        assert peer[i] <= sent[1-i]
        assert all(pin in ("out", "peer") for pin, _ in inbox)
        assert [v for pin,v in inbox if pin=="peer"] == [
            expected[j]["old"][1-i] for j in range(peer[i], sent[1-i])]
        assert [v for pin,v in inbox if pin=="out"] == [
            word[j]+"01" for j in range(outside[i], offers[i])]
    return offers, steps, tuple(boxes)


def check_event(event, i, k, expected):
    """Check pulse, send and commit on every outgoing edge before any merging."""
    assert event.before[1] == expected["old"][i]
    assert event.symbol == BLANK
    pin = event.incoming[0] if event.incoming else None
    if pin == "out":
        assert event.incoming[1] == str(expected["x"])+"01"
        assert event.send == ("pulse", expected["pulse"][i]) and event.to is None
    elif pin == "peer":
        assert event.incoming[1] == expected["old"][1-i] and event.send is None
    elif k == 3:
        assert event.send is None and event.after == "R"+expected["after"][i]
    else:
        assert event.send == ("share", expected["old"][i])
        assert event.to == (OTHER[NAMES[i]], "peer")


def schedules(job, word):
    initial = fresh(job)
    ref = record(job, word)
    expected = ref["steps"]
    size = len(word)
    initial_key = snapshot(initial, (0,0), (0,0), expected, word)
    layer = {initial_key: [initial, 1]}
    programs = {id(p): p for p in TABLE_PROGRAMS[job].values()}
    states, transitions, widest, max_peer, max_inbox = 1, 0, 1, 0, 0
    started_early, peer_first, outside_first = set(), set(), set()
    for depth in range(10*size):
        following = {}
        for (offers,steps,views), (engine,mult) in layer.items():
            assert depth == sum(offers)+sum(steps)
            choices = []
            for i, who in enumerate(NAMES):
                n = steps[i] // 4
                if offers[i] == n and n < size:
                    choices.append(("offer", i))
                if engine.enabled(who):
                    assert n < size
                    choices.append(("step", i))
                if (n and steps[i] > 4*n and steps[1-i] < 4*n
                        and views[i][0][0] in "EWTC"):
                    started_early.add(who)
                inbox = views[i][2]
                max_inbox = max(max_inbox, len(inbox))
                max_peer = max(max_peer, sum(pin=="peer" for pin,_ in inbox))
            assert choices, (job, word, offers, steps, views)
            for action, i in choices:
                nxt = deepcopy(engine, memo=programs.copy())
                new_offers, new_steps = offers, steps
                who = NAMES[i]
                if action == "offer":
                    nxt.offer(who, "out", word[offers[i]]+"01")
                    new_offers = inc(offers, i)
                else:
                    n,k = divmod(steps[i], 4)
                    event = take(nxt, who)
                    check_event(event, i, k, expected[n])
                    if k == 0:
                        (peer_first if event.incoming[0]=="peer" else outside_first).add(who)
                    new_steps = inc(steps, i)
                dest = snapshot(nxt, new_offers, new_steps, expected, word)
                following.setdefault(dest, [nxt,0])[1] += mult
                transitions += 1
        layer = following
        states += len(layer)
        widest = max(widest, len(layer))
    assert len(layer) == 1
    ((offers, steps, _), (last, paths)), = layer.items()
    assert offers == (size,size) and steps == (4*size,4*size)
    assert finished(last) == ref["cut"]
    assert not any(last.enabled(who) for who in NAMES)
    assert started_early == peer_first == outside_first == set(NAMES)
    assert max_peer == 2
    return dict(job=job, word=word, paths=str(paths), configurations=states,
                transitions=transitions, largest_layer=widest, cut=finished(last),
                max_queued_peer=max_peer, max_inbox=max_inbox,
                possible_early_next_outside_read=sorted(started_early),
                possible_peer_first=sorted(peer_first),
                possible_outside_first=sorted(outside_first))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Leave assertions on")
    rows = [schedules(j, w) for j in HISTORIES for w in HISTORIES[j]]
    for a in rows:
        for b in rows:
            if len(a["word"]) == len(b["word"]):
                assert a["paths"] == b["paths"]
    print(json.dumps(dict(rows=rows, total_paths=str(sum(int(r["paths"]) for r in rows)),
                          total_configurations=sum(r["configurations"] for r in rows),
                          total_transitions=sum(r["transitions"] for r in rows)), indent=2))
