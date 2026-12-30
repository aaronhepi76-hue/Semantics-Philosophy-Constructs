"""Compare the direct field and the independent rational calculations."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from activity import READS, F, label, trace
from bench import emit, q
from period import NAMES
import json


def load(n):
    return json.loads(Path(__file__).with_name(n+'.json').read_text())


def numbers(row):
    return [None if x is None else F(x) for x in row]


def input_rows(shape,name):
    return load('period')['cases'][shape][NAMES[name]]['numerators']


def test_rows(match,table):
    assert len(match)==len(table)==12
    for t,(u,v) in enumerate(zip(match,table),1):
        assert numbers(u)==numbers(v),(t,u,v)
    return 12*len(table[0])


def same():
    other=load('same_reference')['rounds 1 through 12']
    cases=load('same')['cases']
    numbers_checked=0
    lookup={'cancel BC':'remove BC','cancel BS':'remove BS',
            'exchange at 4':'exchange BC AS','exchange at 10':'exchange BS AC',
            'withhold C':'withhold C','withhold A':'withhold A in round two'}
    for name,r in other.items():
        if name in lookup:
            table=cases[lookup[name]]['samples']
        else:
            table=input_rows('same',{'neither':'','no SC':'absent'}.get(name,name))
        columns=[site+str(j) for j,site in READS['same']]
        expected=list(zip(*(r[k+' input'].split() for k in columns),strict=True))
        numbers_checked+=test_rows(expected,table)
        for j,k in enumerate(columns):
            assert r[k+' pulses']==''.join(str(int(F(row[j])>0)) for row in table)
    return dict(histories=len(other),numerators_and_pulses=numbers_checked)


def number():
    other=load('number_reference')['histories']
    cases=load('number')['cases']
    names=dict(intact='AB',miss_A='B',miss_B='A',miss_AB='',no_SC='absent')
    lookup={'cancel_1':'remove first AS','cancel_2':'remove second AS at first read',
            'cancel_3':'remove third round AS at fourth read','exchange':'exchange thirds',
            'changed_contacts':'ordinary C at B'}
    nr=0
    for name,r in other.items():
        if name=='exchange_miss_B':
            assert r['B_pulses']==load('number')['B_missed_with_exchange']
            continue
        table=input_rows('number',names[name]) if name in names else cases[lookup[name]]['samples']
        expected=[x.split()+[y] for x,y in zip(r['A'],r['B'].split(),strict=True)]
        nr+=test_rows(expected,table)
        assert r['B_pulses']==''.join(str(int(F(row[-1])>0)) for row in table)
        assert r['A_pulses'].split()==[''.join(str(int(F(w)>0)) for w in row[:-1]) for row in table]
    return dict(histories=len(other)-1,numerators_and_pulses=nr,extra_B_pulses=12)


def changed():
    o=load('changed_reference')
    source=load('changed')
    hist=source['cases']
    names={'AB':'AB','A':'A','B':'B','neither':'','absent':'absent'}
    edits={'cancel_BC':'remove BC','omit_C':'withhold C',
           'omit_C_cancel_BC':'withhold C then remove BC','cancel_CD':'remove CD half',
           'cancel_SC':'remove SC half','exchange':'move BC SD'}
    nr=0
    for name,ref in {**o['receipt'],**o['edited_courses']}.items():
        table=input_rows('change',names[name]) if name in names else hist[edits[name]]['samples']
        nr+=test_rows([row[1:-1] for row in ref],table)
        for j,row in enumerate(ref):
            signs=row[-1].split()
            for ix,(s,i) in enumerate(READS['change']):
                assert (F(table[j][ix])>0)==(i in signs[s-1])
        if name in names:
            log=trace('change',names[name])
            for t,*_,txt in ref:
                assert [''.join(sorted(label(log[t,j].actual))) or '-' for j in range(1,10)]==txt.split()
    for t,*row,mask in o['ordinary_substitution']:
        assert numbers(row)==numbers(hist['actual BS CD']['samples'][t-1])
    branch_names={'AB':'ordinary','omit_D':'withhold D','omit_S':'withhold S',
                  'low_B':'B low',**edits}
    branch=0
    for name,row in o['round_2_branches'].items():
        if name not in branch_names:
            continue
        test=hist[branch_names[name]]
        t2,t3=test['samples'][1:3]
        assert numbers([row[1],row[4],row[6],row[7]])==numbers([t2[-2],t2[-1],t3[4],t3[5]])
        assert ('B' in row[2])==bool(int(test['pulses']['8B'][1]))
        assert F(row[5])==int(test['pulses']['9S'][1])
        branch+=1
    return dict(histories=len(names)+len(edits),numerators_and_pulses=nr,
                branches=branch,ordinary_substitution_rows=len(o['ordinary_substitution']))


if __name__=='__main__':
    emit(dict(same=same(),changed=changed(),number=number()))
