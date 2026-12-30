"""Distinguish continuing pulse activity from preserved dependence."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from activity import d, ends, F, label, line, read, trace
from bench import emit, q, total
from period import certify

TYPES = {
    'same': ('same', {}),
    'late': ('same', {8:'A?B',10:'CS'}),
    'six': ('number', {}),
    'six_swap': ('number', {21:'S?A',23:'CS?B'}),
    'omit_s': ('same', {9:'AB'}),
    'extra_c': ('same', {5:'ABC',6:'BCS',9:'ACS',10:'AB'}),
    'gates': ('same', {6:'AC?S',8:'A?BS',10:'BS'}),
    'reorder': ('same', {4:'BS?A',5:'SAB',6:'SAB',8:'?B',9:'BC',10:'AC?S'}),
}
CASES = ('AB','A','B','')
PAIRS = ['AB','AC','AS','BC','BS','CS']
HALF = F(1,2)


def describe(log,t):
    return [[j,i,f.values[i],f.reply(i)] for (u,j),f in log.items() if t==u
            for i in f.action.partition('?')[2]]


def row(s):
    return [d(s,'B','C'),d(s,'B','A'),d(s,'A','C')]


def gains(s,y):
    return [q(y,*pair)-q(s,*pair) for pair in PAIRS]


def run(name,case):
    shape,alt=TYPES[name]
    alt={(1,k):v for k,v in alt.items()}
    f=trace(shape,case,alternate=alt)
    w=trace(shape,case,method='low',alternate=alt)
    assert all(x.after==w[key].after for key,x in f.items())
    y=ends(f,1,shape)
    original=trace(shape,case)
    s=ends(original,1,shape)
    rect=certify(shape,f,2,maxlen=12)
    before=[q(y,*j) for j in PAIRS]
    differences=gains(s,y)
    totals=[total(y,i)-total(s,i) for i in 'ABCS']
    prev=row(s)
    start=row(y)
    if shape=='same':
        x,z,a=start
        for r in range(2,22):
            b,u=x>0,a>0
            v=z+int(b)+HALF
            assert [read(f,r,key)[0] for key in ((2,'B'),(4,'A'),(8,'B'))]==[x,a,v]
            x,z,a=x-2*b+(v>0),z+b+(v>0),a+u
            assert row(ends(f,r,shape))==[x,z,a]
        if name in ('gates','reorder','late') and 'B' in case:
            t=F(1) if name=='late' else HALF*int('A' in case)
            assert totals==[0]*4 and differences==[t,-t,0,0,-t,t]
            if name=='late':
                assert start[2]==(9 if case=='AB' else 5)*HALF
            if name=='gates':
                assert [f[1,j].values['S'] for j in (6,8)]==(
                    [3*HALF,-2] if case=='AB' else [-2,2])
            if name=='reorder':
                assert f[1,10].values['S']==(1 if case=='AB' else -2)
        if name=='late' and 'B' not in case:
            assert totals==[-1,0,0,1]
        if name in ('omit_s','extra_c'):
            c=int(name=='extra_c')
            assert totals==[0,0,c,c-1]
            assert differences==[HALF,0,-HALF,0,-HALF,c]
            assert start==[prev[0],prev[1]-3*HALF,prev[2]]
            assert all(read(f,r,(4,'A'))==read(original,r,(4,'A')) for r in range(1,22))
            assert line(f,(8,'B'),21)[1:]==str(int(case=='B'))*20
            assert line(f,(2,'B'),21)[1:]==('01'*10 if case=='B' else '0'*20)
            assert f[2,8].values['B']==(0 if case=='AB' else 3*HALF if case=='B' else -3*HALF)
    elif name=='six_swap':
        assert read(f,2,(23,'B'))[0]==(0 if 'B' in case else -HALF)
        assert line(f,(23,'B'),21)[1:]=='0'*20
        if case=='AB':
            assert totals==[0]*4
        if case=='A':
            assert totals==[0,0,0,1]
    later=[describe(f,t) for t in range(2,13)]
    effects={}
    if shape=='same':
        # One local cut at A's first read, or only in the repeated rounds.
        for origin,rounds in [('first',[1]),('later',range(2,22))]:
            cuts={(r,4):('C','A') for r in rounds}
            silence=trace(shape,case,cuts=cuts,alternate=alt)
            changed=[(r,key[0]) for r in range(1,22) for key in ((2,'B'),(8,'B'))
                     if read(silence,r,key)!=read(f,r,key)]
            if name in ('omit_s','extra_c','same') or origin=='later':
                assert not changed
            if origin=='first' and name in ('gates','reorder') and case=='AB':
                assert read(silence,2,(8,'B'))==(3*HALF,1)
                assert read(silence,3,(2,'B'))==(HALF,1)
            effects[origin]=dict(first_changed=changed[0] if changed else None,
                                 first_s=describe(silence,1),
                                 third_step2=read(silence,3,(2,'B')),
                                 second_step8=read(silence,2,(8,'B')))
    return dict(q=before,delta=differences,totals=totals,block_A4=effects,
                last=label(y),first=describe(f,1),later=later,
                second_entry=start,certificate=[rect['starts'],rect['period']])


def verify():
    values={k:{case or 'none':run(k,case) for case in CASES} for k in TYPES}
    for i in values['same']:
        a,b=values['gates'][i],values['reorder'][i]
        assert a['q']==b['q'] and a['later']==b['later']
        assert values['omit_s'][i]['later']==values['extra_c'][i]['later']
    return dict(edges=PAIRS,rows='ABCS',cases=values,
                certificate='first certified round at or after round 2, length',
                second_entry='x,z,a at round two. For six reads only the x and a entries are used.',
                numbers='step, site, signed numerator, pulse',
                block_A4='one delivery of C to A at first step 4 withheld, or withheld at 4 each round 2 to 21')


if __name__=='__main__':
    emit(verify())
