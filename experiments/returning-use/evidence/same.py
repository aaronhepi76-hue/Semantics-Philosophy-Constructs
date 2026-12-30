"""With a constant incoming cue, distinguish two hidden differences and their use."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from diagnosis import Comparisons, balanced
from activity import d, F, HELD, line, PROBE, read, same_from, totals
from bench import emit


def same():
    c=Comparisons('same')
    base=c.base
    target=PROBE['same']
    later=8,'B'
    partner=HELD['same']
    gone=c.test('remove BC',edits={(1,2):{'BC':-1}})
    missed=c.test('withhold C',cuts={(1,2):('C','B')})
    assert read(gone,1,target)==(F(1,2),1)
    assert read(missed,1,target)==(0,0)
    same_from(gone,missed,(1,3))
    assert read(gone,1,later)==(F(-1,2),0)
    assert line(gone,target)=='110101010101'
    assert line(missed,target)=='010101010101'
    # Re-insert the missing unit just before the next conditional B read.
    restored=c.test('restore BC before g',edits={(1,2):{'BC':-1},(1,7):{'BC':1}})
    same_from(base,restored,(1,7))
    later_gone=c.test('remove BS',edits={(1,8):{'BS':-1}})
    later_missed=c.test('withhold A in round two',cuts={(2,8):('A','B')})
    assert [read(later_gone,t,target)[0] for t in (2,3,4)]==[F(-3,2),F(-1,2),F(1,2)]
    assert [read(later_missed,t,target)[0] for t in (2,3,4)]==[F(-1,2),F(-1,2),F(1,2)]
    same_from(later_gone,later_missed,(2,9))
    assert later_gone[2,8].after.pulses!=later_missed[2,8].after.pulses
    assert line(later_gone,target)=='100101010101'

    altered=c.test('exchange BC AS',edits={(1,4):balanced(('BC AS','BS AC'))})
    ordinary=c.test('alternate first companions',alternate={(1,2):'S?B',(1,4):'C?A'})
    same_from(altered,ordinary,(1,5))
    assert read(altered,1,later)==read(base,1,later)
    assert read(altered,2,target)==(F(5,2),1)
    for k,v in altered.items():
        if k<(2,2):
            assert v.after.pulses==base[k].after.pulses
            assert totals(v.after)==totals(base[k].after)
    # Matched totals and identical current input at the quiet position.
    hidden=c.test('exchange BS AC',edits={(1,10):balanced(('BS AC','AB CS'))})
    alternative=c.test('alternate last companions',alternate={(1,8):'A?B',(1,10):'CS'})
    assert hidden[1,10].after.loads==alternative[1,10].after.loads
    same_from(hidden,alternative,(2,1))
    assert totals(hidden[1,10].after)==totals(base[1,10].after)
    assert read(hidden,2,target)==read(base,2,target)==(F(-1,2),0)
    assert d(hidden[1,10].after,'B','A')==-2
    assert read(hidden,2,later)==(F(-3,2),0)
    assert read(base,2,later)==(F(3,2),1)
    assert line(hidden,target)==line(hidden,later)=='1'+'0'*11
    assert line(hidden,partner)=='1'*12
    assert all(hidden[t,2].arrival['B']=='C' for t in range(1,22))
    return c.exhibit()


if __name__=='__main__':
    emit(same())
