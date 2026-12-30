"""Six reads on the same number. Distinguish a lost use from a delayed one."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from activity import d,F,HELD,line,PROBE,read,same_from,totals,trace
from diagnosis import Comparisons
from bench import emit


def number():
    c=Comparisons('number')
    base=c.base
    first=PROBE['number']
    last=HELD['number']
    stop=c.test('remove second AS at first read',edits={(2,2):{'AS':-1}})
    assert read(stop,2,(8,'A'))==(F(-1,2),0)
    assert read(stop,3,first)==(F(1,2),1)
    late=c.test('remove third round AS at fourth read',edits={(3,13):{'AS':-1}})
    assert read(late,3,(21,'A'))==(0,0)
    assert read(late,4,first)==(0,0) and read(late,5,first)==(F(1,2),1)
    forever=c.test('remove first AS',edits={(1,2):{'AS':-1}})
    assert line(forever,first)=='1'+'0'*11
    assert read(forever,1,(5,'A'))==(0,0) and read(forever,1,(8,'A'))==(-2,0)
    assert read(forever,2,first)==(F(-1,2),0)
    restored=c.test('restore AS before second read',edits={(1,2):{'AS':-1},(1,4):{'AS':1}})
    same_from(base,restored,(1,4))
    third=F(1,3)
    shift={(2,2):{'AS':-third,'BC':-third,'AC':third,'BS':third}}
    swap=c.test('exchange thirds',edits=shift)
    early=(2,2)
    missed=trace('number','A',edits=shift)
    assert read(missed,2,last)==(F(1,2),1)
    assert totals(swap[early].after)==totals(base[early].after)
    assert all(v.reply('A')==stop[k].reply('A') for k,v in swap.items())
    assert line(swap,last)=='1'*12
    assert line(missed,last)=='0'+'1'*11

    actual=c.test('ordinary C at B',alternate={(1,21):'S?A',(1,23):'CS?B'})
    assert all(v.values.keys()==base[k].values.keys() and all(v.reply(i)==base[k].reply(i) for i in v.values)
               for k,v in actual.items() if k[0]<=1)
    assert totals(actual[1,23].after)==totals(base[1,23].after)
    assert [d(actual[1,23].after,i,'C') for i in 'AB']==[F(5,2),0]
    assert read(actual,2,(21,'A'))==(F(3,2),1)
    assert read(actual,3,first)==(1,1)
    return dict(B_missed_with_exchange=line(missed,last),**c.exhibit())


if __name__=='__main__':
    emit(number())
