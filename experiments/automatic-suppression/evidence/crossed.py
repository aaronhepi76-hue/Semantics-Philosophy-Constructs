"""Two roles of a site prior to the sole receipt from X and Y."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from itertools import product
from named import Named, F
from bench import emit

A = Named('XYRCD')
TAIL = ('RC',)+('XRC','YRC','XRD','YRD','XCD','YCD')*3 + ('XRD','YRD')
CHOICES = ('','X','Y','XY')


def prepare(x,y):
    return A.pairs({'XR':26,'YR':26,'RC':29,'RD':25,'XC':21-2*x,
                    'XD':33+2*x,'YC':21-2*y,'YD':33+2*y},216)


def passage(s, gates='XY', early='', final='', drop=''):
    a = A.send(s,'C')
    b = A.send(a,'D',gates)
    c = A.send(b,'','RXY')
    for pair in {'':(), 'R':('RX','RY'), 'XY':('XY',), 'all':('RX','RY','XY')}[early]:
        c = A.put(c,pair,A.q(b,pair))
    d = A.send(c,'','XY')
    v = d
    for x in drop:
        v = A.emit_to(v,x,0)
    e = A.send(v,'XY','R')
    if final == 'R':
        for pair in ('RX','RY'):
            e = A.put(e,pair,A.q(d,pair))
    return (a,b,c,d,e), A.read(v,'R')


def cycle(s, *args, **kwargs):
    positions, r = passage(s,*args,**kwargs)
    path = list(positions)
    for frame in TAIL:
        path.append(A.send(path[-1],frame))
    return tuple(path), r


def drives(s):
    return tuple(passage(s,g)[1] for g in CHOICES)


def expression(v):
    assert all((r*4).denominator==1 for r in v)
    return [int(r*4) for r in v]


def weights(s, name='R', other='XY'):
    return tuple(A.w(s,name,b) for b in other)


def pulse(s):
    return int(A.has(s,'R'))


def table_at(s,x,y,dual):
    vals, sets = [], []
    for high in CHOICES:
        pos,r = passage(s,high)
        arc = ''.join(a for a,on in zip('XY',(x,y)) if on and a in high)
        rev = arc.translate(str.maketrans('XY','YX'))[::-1]
        names = [A.pulses(w).replace('R','').replace('D','').replace('-','')
                 for w in pos[1:4]]
        assert names==[arc,rev,arc], (x,y,high,arc,names)
        if arc:
            assert pulse(pos[2])
        assert pulse(pos[-1])==int(r>0)
        vals.append(r)
        sets.append([A.pulses(v) for v in pos])
    assert [int(r>0) for r in vals] == [0,x,y,dual], (x,y,dual,vals)
    return {'four_drives_x4': expression(vals),'joint_sets':sets[-1],
            'weights_at_R_x4':expression(weights(s))}


def delta(a,b):
    vals = ('X','Y')
    return [expression(tuple(n-m for m,n in zip(weights(a,p,'CDR'+q),
                                                  weights(b,p,'CDR'+q))))
            for p,q in (vals,vals[::-1])]


def run_one(x,y,k=40):
    s = prepare(x,y)
    snapshots = {}
    early_off, minimum = None, None
    steps = 0
    for i in range(k):
        out = table_at(s,x,y,(x or y) if i==0 else x!=y)
        path, signed = cycle(s)
        if (x,y)==(1,1):
            assert signed==(F(1,2) if i==0 else 0)
        if not x and not y and not pulse(path[2]) and early_off is None:
            early_off = i+1
        end = path[-1]
        ds = delta(s,end)
        slopes = [[-1,-3,-3,7], [0,-2,-8,10], [0,-6,-4,10],
                  [2,-2,-4,4] if i==0 else [2,-2,-2,2]]
        assert ds == [slopes[2*x+y],slopes[2*y+x]], (ds,x,y,i)
        if i in (0,1,2,6,24,k-1):
            out['row_increment_x4'] = ds
            snapshots[i] = out
        for z, inter in enumerate(path,1):
            if i or z>=5:
                data = table_at(inter,x,y,x!=y)
                steps += 1
                if x and y:
                    a,b = weights(inter)
                    assert min(a,b)>=0 and a+b<=F(1,2)
                    tail = min(data['four_drives_x4'][1:3])
                    minimum = min(minimum,tail) if minimum is not None else tail
        s = end
    return {'samples_at_boundary':snapshots,'intermediate_checks':steps,
            'first_R_absence_on_third_frame':early_off,
            'smallest_actual_single_in_11_x4':minimum}


def controls():
    s = prepare(1,1)
    path, _ = cycle(s)
    t = path[-1]
    effects = {}
    for w in ('','all','R','XY'):
        pos,r = passage(t,early=w)
        assert r == (F(1,2) if w in ('all','R') else 0)
        assert pos[3].pulses == A.bits('XY')
        effects[w or 'intact'] = {'drive_x4':int(4*r),'weights_x4':expression(weights(pos[3]))}
    for q in ('X','Y','XY'):
        assert passage(t,drop=q)[1] == 0
    state = cycle(s,final='R')[0][-1]
    assert weights(state)==(F(1,2),F(1,2))
    assert passage(state)[1]==F(1,2)
    other = cycle(t,'X')[0][-1]
    assert passage(other,'Y')[1]==-F(1,4)
    lone = cycle(s,'Y')[0][-1]
    assert weights(lone)==(-F(1,4),F(3,4))
    assert passage(lone,'X')[1]==passage(lone)[1]==0
    skip = {}
    for x,y in product((0,1),repeat=2):
        a = prepare(x,y)
        history, r = cycle(a,drop='X')
        normal = cycle(a)[0][-1]
        if x and y:
            assert history[-1]==normal and r==F(1,4)
        else:
            assert (history[-1]==normal) == (not x)
        assert (r>0) == bool(y)
        rest = table_at(history[-1],x,y,x!=y)
        skip[f'{x}{y}'] = {'first_drive_x4':int(4*r),'same_state':normal==history[-1],
                         'next':rest}
    return {'early_omission_on_second_11':effects,
            'read_after_first_final_R_change_omitted':expression(drives(state)),
            'after_joint_then_X_on_11':expression(drives(other)),
            'after_only_Y_on_11':expression(drives(lone)),
            'without_X_only_at_first_final_receipt':skip}


if __name__=='__main__':
    emit({'boundary_is_prior_count':True,'trials_per_state':['neither','X','Y','both'],
          'contact_steps_per_block':len(TAIL)+5,
          'drift_order':['C','D','R','other sender'],
          'earlier_histories':{str(i)+str(j):run_one(i,j) for i,j in product((0,1),repeat=2)},
          'controls':controls()})
