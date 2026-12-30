"""Reconcile the independently written preparation and eight schedules."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import json
from bench import emit


def read(name):
    return json.loads(Path(__file__).with_name(name+'.json').read_text())


def check():
    actual, expected=map(read,['companion','companion_reference'])
    assert actual['edges']==expected['edges']
    match=actual['cases']
    assert match.keys()==expected['cases'].keys()
    compared={}
    for kind,reference in expected['cases'].items():
        assert reference.keys()==match[kind].keys()
        n=0
        for mode,rep in reference.items():
            record=match[kind][mode]
            assert rep['q']==record['q']
            for current,old in zip([rep['first']]+rep['later'],
                                   [record['first']]+record['later'],strict=True):
                # Conditional positions are unique by step and site.
                assert sorted(current)==sorted(old),(kind,mode,current,old)
                n+=len(old)
        compared[kind]=n
    return dict(tables=sum(map(len,match.values())),compared=compared,
                signed_numbers_and_pulses=sum(compared.values()))


if __name__=='__main__':
    emit(check())
