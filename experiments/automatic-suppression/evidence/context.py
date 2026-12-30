"""Two positive routes, a signal of context and a change at reception."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))

from itertools import product
from field import State
from named import F, Named
from bench import emit

MODES = ('','U','V','UV')
ABLATIONS = ('normal','block first A at R','no echo A','no R','omit AR','omit prior UA')
SMALL = Named('UVABR')
LARGE = Named('123456AaBbCRD')


def small(x,y):
    counts = {'UA':3*(1-x),'UB':2,'UR':5,'VA':3,'VB':2*(1-y),
              'VR':7,'AB':3,'AR':2,'BR':1}
    return SMALL.pairs(counts,28)


def large(x,y):
    counts = {'Aa':5,'Bb':4, 'CA':4,'Ca':2,'CB':5,'Cb':2}
    for i,j in product('Aa','Bb'):
        counts[i+j] = 3
    for other, v in zip('14AaBbCD', (3,4,1,3,0,3,4,19)):
        counts['R'+other] = v
    for a, left, right in [('A',14-4*x,13), ('a',10+4*x,13),
                           ('B',13,14-4*y), ('b',13,10+4*y), ('C',13,10)]:
        for b,v in zip('123456',(4,3,left-7,4,3,right-7)):
            counts[a+b] = v
        counts[a+'D'] = 48-sum(v for pair,v in counts.items() if a in pair)
    s = LARGE.pairs(counts,260)
    assert all(sum(s.loads[LARGE.names.index(a)]) == 48*LARGE.u for a in 'AaBbC')
    assert sum(s.loads[LARGE.names.index('R')])==37*LARGE.u
    return s


def passage(f, s, mode='UV', control='normal'):
    """A single three-contact use on this state. Only stage 1 changes by mode."""
    assert control in ABLATIONS and mode in MODES
    many = f is LARGE
    first = f.send(s, mode.replace('U','123').replace('V','456') if many else mode)
    pair = f.send(first,'14','AaBbC') if many else f.send(first,'','UAB')
    if control == 'omit prior UA':
        assert not many
        pair = f.put(pair,'UA',f.q(first,'UA'))
    votes = f.emit_to(pair,'A',0) if control == 'block first A at R' else pair
    ordinary = f.send(pair,'','ABR')
    seen = f.send(votes,'','R')
    fires = f.has(seen,'R') if control!='no R' else 0
    if votes == pair and control not in ('no R','no echo A'):
        last = ordinary
    else:
        # Preserve the intermediate judgements at A and B using their true inputs.
        h = (('A' if f.has(ordinary,'A') and control!='no echo A' else '')+
             ('B' if f.has(ordinary,'B') else '')+('R' if fires else ''))
        last = f.send(pair,h)
    assert f.has(last,'R') == fires
    if control == 'omit AR':
        last = f.put(last,'AR',f.q(pair,'AR'))
    return first,pair,last


def readings(f,s):
    return [f.read(passage(f,s,m)[1],'R') for m in MODES]


def as_units(values, d):
    assert all(int(v*d)==v*d for v in values)
    return [int(v*d) for v in values]


def measure(f, x, y, s):
    many = f is LARGE
    goal = x or y
    h = 2*x+y
    multiplier = 12 if many else 4
    block = [s]
    out = {}
    for t in range(41 if many else 3):
        f1, f2, after = passage(f,s)
        seen = readings(f,s)
        expect = y if t else goal
        if many or t<2:
            assert [int(v>0) for v in seen]==[0,x,y,expect], (h,t,seen)
            assert f.has(f2,'A')==x and f.has(f2,'B')==y
            assert f.has(after,'R')==expect
            if t:
                assert (f.read(f.emit_to(f2,'B',0),'R') <= 0)
                assert (f.read(f.emit_to(f2,'B',1),'R') > 0)
            if many:
                for m in MODES:
                    p,q,_ = passage(f,s,m)
                    assert f.has(q,'A') == (x and 'U' in m)
                    assert f.has(q,'B') == (y and 'V' in m)
                    assert f.has(q,'C') == ('V' in m)
                    reduced=f.emit_to(f.emit_to(q,'a',0),'b',0)
                    assert (f.read(reduced,'R')>0) == (f.read(q,'R')>0)
                assert f.has(f2,'a')==1-x and f.has(f2,'b')==1-y
                assert f.read(f2,'A') == x*F(3-2*(t+1)+int(t>0),3)
                assert f.read(f2,'B') == -y*F(2*(t+1),3)
                assert f.q(after,'AR')==1+x
                assert f.read(f2,'R')*12==([-19,17,-2,34] if t else [-19,17,5,41])[h]
                if t:
                    assert [12*v for v in seen[1:3]] == [
                        [-9,-9,6,6][h],[-20,16,-16,20][h]]
            else:
                assert f.pulses(f2)==['U','UB','UA','UAB'][h]
                assert 4*f.read(f2,'R')==([-5,6,0,12] if t else [-5,6,2,13])[h]
                if t:
                    assert [4*v for v in seen[1:3]]==[
                        [0,0,4,4][h],[-5,6,-4,8][h]]
            if t and x and not y:
                temp = f.emit_to(f2,'C' if many else 'U',0)
                assert f.read(temp,'R') > 0
                assert f.read(f2,'R')+f.w(block[0],'R','A')-f.w(f2,'R','A') > 0
        elif h==2:
            assert not f.has(f2,'U') and f.has(f2,'A') and f.has(after,'R')
        if t in (0,1,2,3,20,40):
            out[t+1] = {'sets':[f.pulses(u) for u in (f1,f2,after)],
                        'four_drives':as_units(seen,multiplier),
                        'without_B':int(f.read(f.emit_to(f2,'B',0),'R')*multiplier),
                        'A_and_B_last_drives':list(map(str,(f.read(f2,'A'),f.read(f2,'B')))),
                        'after_AR':str(f.q(after,'AR'))}
        s = after
        block.append(s)
    return out,block


def omissions(f,x,y,states):
    base, next_s = states[:2]
    n = 12 if f is LARGE else 4
    records = {}
    for control in ABLATIONS:
        if f is LARGE and control=='omit prior UA':
            continue
        _, a, b = passage(f,base,control=control)
        first = f.read(f.emit_to(a,'A',0) if control=='block first A at R' else a,'R')
        second = readings(f,b)
        records[control] = {'first_drive':int(n*first),'last_pulses':f.pulses(b),
                            'AR':str(f.q(b,'AR')),'next_drives':as_units(second,n)}
        if control=='omit AR':
            assert f.put(b,'AR',f.q(next_s,'AR')) == next_s
        if x and not y:
            must = control not in ('normal','omit prior UA')
            assert bool(second[-1]>0)==must, (n,control,second)
        if f is LARGE and x and control=='block first A at R':
            assert n*first==(16 if y else -20)
            assert (b==next_s)==bool(y)
    return records


def changes(f,t,x,y):
    ordinary = readings(f,t)
    data = []
    for m in ('U','V'):
        _,_,after = passage(f,t,m)
        subsequent = readings(f,after)
        delta = {i+j:str(f.q(after,i+j)-f.q(t,i+j))
                 for i in f.names for j in f.names if i<j and f.q(after,i+j)!=f.q(t,i+j)}
        data.append({'isolated':m,'changed':delta,
                     'next_drives':as_units(subsequent,12 if f is LARGE else 4)})
        if f is LARGE and x and y and m=='V':
            assert subsequent[1]==-F(1,4)
            assert f.q(after,'AR')==f.q(t,'AR')+1
            assert readings(f,f.put(after,'AR',f.q(t,'AR')))[1]==ordinary[1]
        if f is LARGE and x and not y and m=='U':
            assert 12*subsequent[-1]==3
            assert f.q(after,'BR')==f.q(t,'BR')+1
            assert readings(f,f.put(after,'BR',f.q(t,'BR')))[-1]==ordinary[-1]
    return data


def run():
    data = {}
    for name,f,make,d in [('five',SMALL,small,4),('thirteen',LARGE,large,12)]:
        trials={}
        for x,y in product((0,1),repeat=2):
            rows,states = measure(f,x,y,make(x,y))
            trials[str(x)+str(y)]={'joint_history':rows,'early_omissions':omissions(f,x,y,states),
                                   'use_for_real_after_one':changes(f,states[1],x,y)}
        data[name] = {'drives_multiplied_by':d,'last_joint_checked':len(states)-1,
                      'probe_order':['neither','U','V','UV'],'histories':trials}
    emit(data)


if __name__=='__main__':
    run()
