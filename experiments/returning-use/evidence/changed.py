"""Test changes to the incoming set, including equally numerous arrivals."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from diagnosis import Comparisons, balanced
from activity import d, F, HELD, line, PROBE, read, same_from, totals, trace
from bench import actors, emit, q


def changed():
    c=Comparisons('change')
    base=c.base
    gate=7,'C'
    target=PROBE['change']
    last=9,'S'
    misses=trace('change','A')
    assert [read(base,t,last)[0] for t in (1,2,3)]==[2,0,10]
    assert read(misses,2,target)[1]==0 and read(misses,2,last)==(1,1)
    assert read(base,2,last)==(0,0)
    i=actors(base[2,8].before).index('B')
    assert base[2,8].before.loads[i]==base[3,8].before.loads[i]
    # Cross the incoming sets with the rows of the first four blocks.
    matrix={}
    for t in (1,2,3,4):
        s=base[t,8].before
        ins={k:d(s,'B',k) for k in ('DS','DSC','SC','DC')}
        matrix[t]=ins
        assert ins['DS']>0 and ins['DSC']<0
        assert base[t,8].arrival['B']==('SD' if t%2 else 'SDC')
    assert matrix[2]==matrix[3]==dict(DS=4,DSC=-2,SC=-2,DC=-6)
    first=c.test('remove BC',edits={(1,8):{'BC':-1}})
    assert line(first,target)=='110101010101'
    assert read(first,1,last)==read(base,1,last)
    restored=c.test('restore BC before C reads D',edits={(1,8):{'BC':-1},(2,6):{'BC':1}})
    same_from(base,restored,(2,6))
    tests={}
    for i in 'CDS':
        z=c.test('withhold '+i,cuts={(2,8):(i,'B')})
        tests[i]=z
        assert read(z,2,target)==(matrix[2]['DSC'.replace(i,'')],int(i=='C'))
    hold=c.test('B low',alternate={(2,8):'C'})
    same_from(base,hold,(2,8))
    hit=tests['C']
    assert read(hit,2,last)==(6,1)
    assert read(hold,2,last)==(0,0)
    assert read(hit,3,gate)[1]==1 and read(hit,3,target)[1]==0
    for z,jump in [(base,0),(hit,1)]:
        before=z[2,9].before
        assert q(z[2,9].after,'S','D')-q(before,'S','D')==jump
    cancel=c.test('withhold C then remove BC',cuts={(2,8):('C','B')},edits={(2,8):{'BC':-1}})
    assert read(cancel,2,last)==(6,1)
    assert read(cancel,3,target)[1]==1 and read(cancel,3,gate)[1]==0
    no_cd=c.test('remove CD half',edits={(2,7):{'CD':F(-1,2)}})
    no_sc=c.test('remove SC half',edits={(2,7):{'SC':F(-1,2)}})
    assert read(no_cd,2,target)==read(no_sc,2,target)==read(base,2,target)
    assert [read(no_cd,t,gate)[0] for t in (3,4,5)]==[F(3,2),F(1,2),F(-1,2)]
    assert line(no_cd,target).startswith('10001')
    assert read(no_sc,3,gate)[0]==F(-1,2) and line(no_sc,target).startswith('101')
    assert read(no_sc,2,last)==(F(3,2),1)
    rest=c.test('restore CD after second block',edits={(2,7):{'CD':F(-1,2)},(2,9):{'CD':F(1,2)}})
    same_from(rest,base,(2,9))

    move=c.test('move BC SD',edits={(3,9):balanced(('BC SD','BS CD'))})
    other=c.test('actual BS CD',alternate={(3,8):'S?B',(3,9):'CD'})
    assert move[3,9].after.loads==other[3,9].after.loads
    same_from(move,other,(4,1))
    assert totals(base[3,9].after)==totals(move[3,9].after)
    assert all(base[k].after.pulses==v.after.pulses for k,v in move.items() if k<=(3,9))
    assert [d(move[3,9].after,'B',p) for p in ('DS','DSC')]==[2,-3]
    assert read(move,4,gate)[0]==-3
    assert line(move,target).startswith('101111101')
    assert line(move,HELD['change'])=='1'*12
    return dict(cue_numerators=matrix,**c.exhibit())


if __name__=='__main__':
    emit(changed())
