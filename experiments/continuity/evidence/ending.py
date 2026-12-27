"""Examiner only. No alteration to either recipient."""
from itertools import permutations
from collections import Counter
from pathlib import Path
import json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from first import digest
plan=digest('Before-an-ending.txt')
assert plan=='5b799cb7c7b1cdc87d8e89d3afc224ee0927625c77d3689ee692bde308315906'
assert digest('turning.py')=='486735028a973a183c4a066d7e315af8a4c242f0f5b7dcb493b6ff0d34b5cfd4'
from turn import A,B,record
from turning import arrive,indications
from receiving import step,blank
L,H,N,M=(0,0),(3,0),(1,4),(2,4)
words={L:'lowest ends',H:'highest ends',N:'lower middle begins'}
pitch_names={1:'first',2:'second'}


def example(order):
    def play(start,extra=()):
        seq=((0,start),(0,3),(3,1))+order[:2]+extra+order[2:]+(M,)
        if not extra:
            assert [[x for j,x in seq if j==i] for i in range(4)]==[[start,3,0],[4],[4],[1,0]]
        rows=record(seq)
        for row in rows:
            for k,fn in (('A',A),('B',B)):
                state=row[k]
                for i,active in enumerate(state[0]):
                    if active is None:
                        assert arrive(state,(i,0),fn)==state
        return rows
    main=play(5)
    altered=play(1)
    left,right=main[-2],altered[-2]
    locations=[i for i,(a,b) in enumerate(zip(main[-1]['now'],altered[-1]['now'])) if a!=b]
    assert len(locations)<=1
    reached='lost' if not locations else pitch_names[locations[0]]
    if locations:
        where=locations[0]
        assert main[-1]['now'][where]==('rise',True)
        assert altered[-1]['now'][where]==('rise',False)
    assert (left['now']!=right['now'])==(reached=='first')
    for key in ('A','B'):
        assert (left[key]==right[key])==(reached=='lost')
    if order[0]==N:
        assert left['now'][1]==right['now'][1]==('first',False)
        assert reached==('second' if order[1]==H else 'lost')
    quiet=[]
    if order[2]==N:
        pause=tuple((j,0) for j in range(4))*2
        for x,original in ((5,main),(1,altered)):
            extended=play(x,pause)
            assert extended[4]['A'][0]==(None,)*4
            for row in extended[5:13]:
                assert row['now']==(None,)*4
                for key in ('A','B'):assert row[key]==original[4][key]
            assert extended[-2:]==original[-2:]
            quiet.append(dict(start=x,prior=original[4],after_quiet=extended[12],later=extended[-2:]))
    return dict(order=[words[x] for x in order],where=reached,
                ordinary=main,initial_one=altered,eight_quiet=quiet)


def simultaneous():
    tests=[]
    for x in (1,3):
        course=[(x,0),(2,0),(0,0),(0,2)]
        state=blank(2)
        history=[]
        for row in course:
            report,state=step(state,row)
            history.append(dict(delivery=row,report=report,after=state))
        assert history[-2]['after']==blank(2)
        assert history[-1]['report'][1]=='first'
        tests.append(history)
    assert tests[0][-2:]==tests[1][-2:]
    return tests


def main():
    cases=[example(o) for o in permutations((L,H,N))]
    counts=Counter(c['where'] for c in cases)
    assert counts=={'first':2,'second':2,'lost':2}
    print(json.dumps(dict(plan=plan,outcomes=counts,schedules=cases,
                     simultaneous=simultaneous()),indent=1,sort_keys=True))


if __name__=='__main__':
    main()
