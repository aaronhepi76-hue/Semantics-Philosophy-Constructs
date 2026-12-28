"""Check all nonempty words independently of the automatic recipient."""
from collections import Counter, deque
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cases import deposit
from refine import Refinement, fold, output


def external(colours, transitions, letters):
    """Reachable distinguishable states, then distinct transformations
    of those states by nonempty words. Examiner only.
    """
    reached = [0]
    for t in reached:
        for q in transitions[t]:
            if q not in reached:
                reached.append(q)
    block = dict(enumerate(colours))
    while True:
        names, updated = {}, {}
        for q in reached:
            values = (colours[q],tuple(block[i] for i in transitions[q]))
            updated[q] = names.setdefault(values, len(names))
        if block == updated:
            break
        block = updated
    representatives = [next(q for q in reached if block[q]==j) for j in range(len(names))]
    actions = [tuple(block[transitions[q][j]] for q in representatives) for j in range(len(letters))]
    powers = list(dict.fromkeys(actions))
    for s in powers:
        for a in actions:
            t = tuple(a[i] for i in s)
            if t not in powers:
                powers.append(t)
    return len(powers)


def difference(table, colours, transitions, alphabet):
    """Return a shortest wrong nonempty word, or None by closure."""
    seen = set()
    stack = deque([('',0,None)])
    while stack:
        prefix, true, made = stack.popleft()
        for j,t in enumerate(alphabet):
            next_true = transitions[true][j]
            ref = table['input'][t]
            next_made = ref if made is None else table['join'][made][ref]
            if colours[next_true] != table['out'][next_made]:
                return prefix+t
            pair = next_true, next_made
            if pair not in seen:
                seen.add(pair)
                stack.append((prefix+t,*pair))
    return None


def check(colours, transitions, reverse):
    alphabet = "ab"
    def contact(s):
        q = 0
        for t in s:
            q = transitions[q][int(t=='b')]
        return colours[q]

    model = Refinement(alphabet, reverse)
    model.settle(contact)
    m = external(colours,transitions,alphabet)
    first = len(model.ready['out'])
    assert first <= m
    active = []
    visited = 0

    def stream():
        for n in range(1, 2*m+2):
            for w in product(model.letters,repeat=n):
                yield ''.join(w)
    offers = stream()
    while difference(model.ready, colours, transitions,alphabet) is not None:
        # The oracle's witness is never sent to the receiver. On
        # continuation supply *all* the next scheduled words in order.
        previous = len(model.ready['out'])
        assert previous < m
        for s in offers:
            visited += 1
            obs = contact(s)
            model.later(s,obs)
            if model.ready is None:
                active.append(s)
                model.settle(contact)
                after = len(model.ready['out'])
                assert previous < after <= m
                break
        else:
            raise AssertionError(('schedule exhausted',colours,transitions))
    assert len(model.ready['out']) == m
    assert all(output(model.ready,s)==v for s,v in model.log.items())
    stages = Counter(e['event'] for e in model.events)
    return dict(rows=m, first=first, opened=active, visited=visited,
                attempts=len(model.log), events=dict(stages),
                longest=max(map(len,model.log)))


def main():
    all_cases, summary = [], []
    for n in (1,2,3):
        totals = Counter()
        for colours in product((0,1),repeat=n):
            for jumps in product(range(n), repeat=n*2):
                transitions = [jumps[2*i:2*i+2] for i in range(n)]
                both = [check(colours,transitions,r) for r in (False, True)]
                assert both[0]['rows'] == both[1]['rows']
                all_cases.append((colours,transitions,both))
                totals['cases'] += 1
                for j,r in enumerate(both):
                    if r['opened']:
                        totals['needed_more_order_'+str(j)] += 1
                    totals['largest_class_count'] = max(totals['largest_class_count'], r['rows'])
                    totals['largest_opening_length'] = max(totals['largest_opening_length'],
                                            max(map(len,r['opened']),default=0))
        print(n, dict(totals), flush=True)
        summary.append((n,dict(totals)))
    assert len(all_cases)==5898
    deposit("12-census.jsonl.gz",all_cases)
    deposit("12-summary.json",summary)


if __name__ == '__main__':
    main()
