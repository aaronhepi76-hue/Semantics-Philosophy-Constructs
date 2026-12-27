"""Read an unchanged PulseFile. All questions about the records are external."""
from pathlib import Path
from itertools import product
from hashlib import sha256
from collections import defaultdict
import sys,json
here=Path(__file__).resolve().parent
if not __debug__:
    raise SystemExit('Run with assertions on.')
assert sha256((here/'Before-again.txt').read_bytes()).hexdigest()==(
    '35c869ec5066f183390dda995b7e6c5836b7c36276cf7b6fe3ec3b4bc24cf311')
assert sha256((here/'original/sense.py').read_bytes()).hexdigest()==(
    'e3dc102ad23c10add13317c261960c5f9c79ce05c5dbff7b53885a595ebaa287')
sys.path.insert(0,str(here/'original'))
from sense import PulseFile

def old(trace,width):
    p=PulseFile(width)
    for values in trace:
        p.step(*(9*x for x in values))
    return p

def active(p):
    return tuple(p.states),tuple(p.ages),p.since,p.threshold

def compact(trace):
    return ' '.join(''.join(str(x) for x in pair) for pair in trace)

def spells(trace):
    xs=[0]+[val[0] for val in trace]
    return sum(y>x for x,y in zip(xs,xs[1:]))

def inspect(prior,last):
    p=old(prior,len(last))
    live=active(p)
    rows=len(p.rows)
    p.step(*(9*x for x in last))
    return dict(prior=compact(prior),live=live,previous=p.rows[:rows],
                input=compact([last]),written=p.rows[rows:],after=active(p),
                earlier_stretches=spells(prior))
def compare(left,right,last):
    a,b=inspect(left,last),inspect(right,last)
    width=len(last)
    same=a['live']==b['live']
    tails=0
    if same:
        assert a['after']==b['after'] and a['written']==b['written']
        assert a['previous']!=b['previous']
        for n in range(1,5):
            for ext in product(tuple(product((0,1),repeat=width)),repeat=n):
                x=old(left,width)
                y=old(right,width)
                xi,yi=len(x.rows),len(y.rows)
                for point in ext:
                    x.step(*(v*9 for v in point))
                    y.step(*(v*9 for v in point))
                    assert active(x)==active(y)
                    assert x.rows[xi:]==y.rows[yi:]
                tails+=1
    return dict(first=a,other=b,same_active=same,same_entry=a['written']==b['written'],
                identical_extensions_checked=tails)
def single(s):
    return tuple((int(v),) for v in s)
def named():
    out={
     'first_or_return':compare(single('0'),single('10'),(1,)),
     'second_or_third':compare(single('01110'),single('01010'),(1,)),
     'other_contact_changes':compare(((0,1),),((1,0),(0,1)),(1,1)),
     'other_contact_quiet':compare(((0,0),),((1,0),(0,0)),(1,0)),
     'equal_lengths':compare(((0,0),(0,1)),((1,0),(0,1)),(1,1))}
    for k,v in out.items():
        same=k in ('second_or_third','other_contact_changes')
        assert v['same_active']==v['same_entry']==same
    return out

def short(width,limit):
    rows=0
    counts=defaultdict(int)
    known={}
    known_t={}
    words=tuple(product((0,1),repeat=width))
    for n in range(limit+1):
        for seq in product(words,repeat=n):
            rows+=1
            p=old(seq,width)
            if p.states[0]:continue
            live=active(p)
            earlier=spells(seq)>0
            known.setdefault(live,set()).add(earlier)
            known_t.setdefault((n,live),set()).add(earlier)
            assert (p.ages[0]<n)==earlier
            if width==1:
                assert (p.ages[0]>p.since)==earlier
            k=len(p.rows)
            p.step(9,*([0]*(width-1)))
            assert len(p.rows)==k+1
            gap,changes=p.rows[-1]
            i,level,age=changes[0]
            assert (i,level)==(0,1)
            counts[('later' if earlier else 'first')+'_'+(
                'equal' if gap==age else 'plus_one' if gap==age+1 else 'shorter')]+=1
            if width==1:
                assert gap==age+int(not earlier)
    collisions=sum(len(x)>1 for x in known.values())
    assert bool(collisions)==(width>1)
    assert all(len(x)==1 for x in known_t.values())
    return dict(max_prior_length=limit,histories=rows,relations=dict(counts),
          same_active_both_first_and_return=collisions,
          same_length_active_both_first_and_return=0)

def possible_answers():
    # Examiner's grouping by the complete set of replies under short continuations.
    # No classifier is connected to the recorder.
    bits=[x for n in range(6) for x in product((0,1),repeat=n)]
    answers={}
    for i,(q,total) in enumerate([('rise',2),('returned',3),('at_least_two',4),
                                  ('exactly_two',6)]):
        groups={}
        for history in bits:
            replies=[]
            for suffix in bits:
                if i<2 and not suffix:continue
                s='0'+''.join(map(str,history+suffix))
                num=s.count('01')
                replies.append((s.endswith('01'),s.endswith('01') and num>1,
                                num>=2,num==2)[i])
            groups.setdefault(tuple(replies),[]).append(''.join(map(str,history)))
        assert len(groups)==total
        answers[q]=list(groups.values())
    return answers

if __name__=='__main__':
    print(json.dumps(dict(examples=named(),one_input=short(1,10),
                     two_inputs=short(2,7),externally_defined_questions=possible_answers()),
                     sort_keys=True,indent=2))
