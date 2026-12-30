"""Failed fixed orders and one offline reconstruction of the frozen witnesses.
Only unresolved groups need further comparisons during a search.
"""
import json
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

from bench import State, frame, all_middle, emit
from protocol import MASKS, initial, profile


def advance(groups, q):
    pending = []
    for g in groups:
        replies = ([], [])
        for key, loads in g:
            out = all_middle(frame(State(0, loads), q))
            replies[out.pulses >> 9 & 1].append((key, out.loads))
        for reply in replies:
            if len(reply) > 1:
                pending.append(reply)
    return pending


def trace(sequence):
    groups = [list(initial().items())]
    leftover = []
    for m in sequence:
        groups = advance(groups, m)
        leftover.append(sum(len(g)-1 for g in groups))
        if not groups:
            break
    return leftover, groups


def guide(groups, order):
    # An examiner can construct a sequence from all candidates offline.
    # Count how many unresolved pairs each mask would immediately separate.
    tallies = [0]*512
    for g in groups:
        rows = [profile(q[9]) for _, q in g]
        if len(set(rows)) == 1:
            continue
        for m, n in enumerate(map(sum, zip(*rows))):
            tallies[m] += n * (len(rows) - n)
    return max(order, key=tallies.__getitem__) if max(tallies) else None


def compose(order, head=()):
    groups = [list(initial().items())]
    plan = []
    for q in head:
        groups = advance(groups, q)
        plan.append(q)
    for _ in range(500):
        if not groups:
            break
        top = guide(groups, order)
        if top is None:
            for m in order:
                new = advance(groups, m)
                if guide(new, order):
                    groups, top = new, m
                    plan.append(m)
                    break
            if top is None:
                break
        else:
            groups = advance(groups, top)
            plan.append(top)
    return plan, groups


if __name__ == '__main__':
    from fixed import designs
    held, stuck = trace(MASKS * 3)
    missing = [held[i*len(MASKS)-1] for i in (1, 2, 3)]
    assert missing == [4, 4, 4]
    attempts = []
    for head in ((), MASKS[:9]):
        plan, remaining = compose(MASKS, head)
        attempts.append({'length': len(plan), 'initial': list(head),
                         'left_unresolved_beyond_representatives': sum(len(g)-1 for g in remaining)})
    assert [r['left_unresolved_beyond_representatives'] for r in attempts] == [22, 2]
    emit({'repeating_ascending_words': [506 - i for i in missing],
          'attempts': attempts, 'reconstructed': designs() == json.loads(
              Path(__file__).with_name('sequence.json').read_text())})
