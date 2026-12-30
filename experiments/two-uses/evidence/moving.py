"""Change the timing of compensating contacts. Keep every procedure."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from bench import d, emit, F
from four import prepare, EFFECT, U, apply, application, mixed


def soon(case,n,how='actual'):
    first=prepare(case)[0]
    # Actual exercise of both prior to the new order.
    trial,previous=mixed(first,True,'AB',EFFECT[case])
    s,reads=apply(trial,('RA',)+('KB',)*n)
    t,peak=application(s,'B',how=how)
    z,_=apply(t,('KB',)*(2-n)+('KA','KA'))
    values=[d(z,i,'S') for i in 'AB']
    track=[]
    a=z
    for i in range(40):
        a,history=apply(a,U['A']+U['B'])
        if i in (0,39):
            track.append(history)
        if how=='actual':
            assert history[0][2]==int('A' in EFFECT[case])
            assert history[1][2]==peak[1]
    return z,[previous,reads[0][1:],peak,values,track]


def together():
    out={}
    for case,h in EFFECT.items():
        items=[]
        full=[]
        for n in (2,1,0):
            z,row=soon(case,n)
            items.append(row)
            full.append(z)
            assert row[2][1]==int(row[2][0]>0)
        if 'B' in h:
            assert full[0]==full[1]==full[2]
        else:
            assert full[0]!=full[2]
            assert (full[0]==full[1])==(not case.startswith('drop'))
        out[case]=items
    first=lambda c:[item[2][1] for item in out[c]]
    assert first('both')==[1,1,1]
    assert first('no-B')==[0,0,1]
    assert first('drop-B')==[0,1,1]
    return out


def surgery():
    out={}
    for case,n in [('drop-B',1),('drop-B',0),('no-B',0)]:
        samples={}
        ref=soon(case,2)[0]
        for what in ('actual','one','erase','replace','low','block'):
            s,row=soon(case,n,what)
            assert (s==ref)==(what in ('low','block','replace'))
            samples[what]=[row[2],row[3],row[4][0]]
        out[case+' with '+str(n)]=samples
        assert samples['block'][0]==(0,0)
        assert samples['block'][1:]==samples['low'][1:]
    test=out['drop-B with 1']
    assert test['one'][1][1]==F(1,2) and test['replace'][1][1]==0
    assert test['one'][2][1][2]==1 and test['replace'][2][1][2]==0
    assert test['replace'][1][0]-test['erase'][1][0]==1
    assert out['no-B with 0']['one'][1][1]==0
    return out


def returns():
    # Exchange three K_B with later positions. All four K_B are present.
    first=('KB',)*3+U['B']+('RA','RA','KB')
    usual=U['A']+U['A']+U['B']
    assert sorted(first)==sorted(usual)
    rows={}
    for case,expected in EFFECT.items():
        base,h=mixed(prepare(case)[0],True,'AB',expected)
        control,b=apply(base,usual)
        trial,a=apply(base,first)
        assert not a[0][2] and b[-1][2]==('B' in expected)
        assert a[1][2]==a[2][2]==('A' in expected)
        alive,u=mixed(trial,True,'BA'*20,expected)
        normal,v=mixed(control,True,'BA'*20,expected)
        rows[case]=[a,b,u[:2],v[:2]]
    assert rows['both'][0][0][1]==0
    return rows


if __name__=='__main__':
    emit(dict(early_K_B=[2,1,0],read='effective numerator then pulse, zero input when S is withheld',
              columns=['prior AB','next A','next B','ending A and B numerators',
                       'further AB numbers 1 and 40'],
              timing=together(),
              intervention_columns=['B at change','ending A and B numerators','next AB'],
              intervention=surgery(),
              return_columns=['3 K before B, then A twice','ordinary AAB',
                              'next BA in altered order','next BA in ordinary order'],
              temporary=returns()))
