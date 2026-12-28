"""A test for a specified use after an actual disagreement.

One new contact may be made. A fresh reply restricts earlier possibilities
only if the display is stipulated to persist. No clue about that persistence
is supplied by the receiver itself.
"""
import sys
from collections import defaultdict
from copy import deepcopy
from itertools import product
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from dependence import acquisition, BITS, D, Preparation, counter, labels, named, written
from relevance import advance
from trials import output

SITES = tuple(range(6))


class Follow:
    def __init__(self, prior, job, hearing):
        self.before = Preparation(prior,job,hearing,8)
        self.unread = tuple(i for i in SITES if i!=job and i not in hearing)
        self.options = []
        for bits in product(BITS,repeat=len(self.unread)):
            remaining = dict(zip(self.unread,bits,strict=True))
            changes = set(self.before.changed)
            for entry in self.before.unknown:
                alternative = counter(prior,job,hearing | remaining,entry)
                assert alternative.answer!='missing'
                if alternative.answer!=self.before.actual.answer:
                    changes.add(entry)
            self.options.append((remaining,tuple(sorted(changes))))

    def alternatives(self,site=None,reply=None,*,stable=True):
        return {keys for missing,keys in self.options if site is None or reply is None
                or not stable or missing[site]==reply}

    def request(self,late):
        current = self.before.actual.answer
        if late is None or current in ('open',str(late)) or len(self.alternatives()) < 2:
            return None
        decisive = [i for i in self.unread if all(
            len(self.alternatives(i,b))==1 for b in BITS)]
        return decisive[0] if len(decisive)==1 else None


def initiate(saved,target,face):
    worker,bank = deepcopy(saved)
    prior = tuple(worker.rows)
    hearing = {}
    for step in range(57,64):
        actual,event,_,value = advance(worker,bank,step,target if step==57 else None,face)
        worker.register(actual,value)
        if event['request'] is None:
            return worker,bank,prior,hearing,actual['forecast'],step
        hearing[event['request']] = value
    raise AssertionError('No closure')


def look(bank,t,j,mark):
    """The added operation grants one movement when the ordinary job has ended."""
    extra = deepcopy(bank)
    event,_ = extra.prepare(t,None,forced=[j])
    assert event['strokes']==[j]
    extra.receive(t,event,{j:mark} if mark is not None else {})
    return dict(event['sampled']).get(j)


def tests():
    for d,b,r in product(BITS,repeat=3):
        taps,saved = acquisition(d,b,r,None)
        for goal in SITES:
            others = [i for i in SITES if i!=goal]
            groups = defaultdict(list)
            for input_bits in product(BITS,repeat=len(others)):
                face = dict(zip(others,input_bits,strict=True))
                w,bank,prior,hearing,conclusion,t = initiate(saved,goal,face)
                # Only jobs with a definite forecast can receive the opposed mark.
                if conclusion is None:
                    continue
                review = Follow(prior,goal,hearing)
                assert review.before.actual.answer == str(conclusion)
                assert review.request(None) is None and review.request(conclusion) is None
                sought = review.request(1-conclusion)
                before = review.alternatives()
                answer = later = None
                after = before
                wrong = before
                if sought is not None:
                    # Properties of each reply are calculated before either is released.
                    zero,one = [review.alternatives(sought,i) for i in BITS]
                    assert len(zero)==len(one)==1 and zero!=one
                    answer = look(bank,t+1,sought,face[sought])
                    after = review.alternatives(sought,answer)
                    assert len(after) == 1
                    blocked = look(bank,t+1,sought,None)
                    assert review.alternatives(sought,blocked)==before
                    later = look(bank,t+1,sought,1-face[sought])
                    wrong = review.alternatives(sought,later)
                    assert wrong!=after and review.alternatives(sought,later,stable=False)==before
                # An outside check using the original stationary panel.
                right = tuple(k for k in review.before.trials
                              if counter(prior,goal,face,k).answer != str(conclusion))
                assert right in after
                if sought is not None:
                    assert right not in wrong
                actual = tuple(k for k in right if not taps.taken[k])
                groups[tuple(hearing.items())].append((face,right,sought,before))
                yield dict(early=d,old=b,R=r,target=goal,panel=written(face.get(i) for i in SITES),
                           asked=written(hearing),heard=written(hearing.values()),forecast=conclusion,
                           missing=written(review.unread),alternatives=len(before),sought=sought,
                           received=answer,remaining=len(after),jointly_fixed=labels(right) if len(after)==1 else '-',
                           from_storage=labels(actual) if len(after)==1 else '-',
                           if_changed=labels(next(iter(wrong))) if sought is not None else '-',
                           without_stability=len(before))
            for group in groups.values():
                finals = {right for _,right,_,_ in group}
                assert all(before==finals for _,_,_,before in group)
                sufficient = [i for i in others if len(finals)>1 and all(
                    len({v for face,v,_,_ in group if face[i]==b})==1 for b in BITS)]
                assert all(sought==(sufficient[0] if len(sufficient)==1 else None)
                           for _,_,sought,_ in group)


if __name__ == '__main__':
    if not __debug__:
        sys.exit('Keep assertions enabled.')
    output(tests())
