"""Compare the two independent reconstructions, keyed by the original panel."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import json
from bench import emit


def read(stem):
    return json.loads(Path(__file__).with_name(stem+'.json').read_text())


def rows(input_record):
    rows={}
    for a in input_record['panel']:
        key=(a['m'],a['x'],a['P'])
        assert key not in rows
        rows[key]=a
    return rows


def compare():
    a0,b0=read('consequence'),read('independent')
    a,b=rows(a0),rows(b0)
    assert set(a)==set(b) and len(a)==12
    table=[]
    for key in sorted(a):
        l,r=a[key],b[key]
        for name in ['contacts','core']:
            assert l[name]==r[name]
        assert l['gain']==r['M'] and l['cut']==r['position']
        assert set(l['pair'])==set(r['pair'])
        for i,(left,right) in enumerate([('original','intact'),('altered','omission')]):
            u,v=l[left],r[right]
            assert (u['S'],u['J'])==(v['S'],v['J'])
            assert u['input']==v['J_inputs'][0] and u['cue']==v['previous'][0]
            assert set(l['last_repair_pulses'][i])==set(v['last_after_J'])
            if 'before_J_pair_values' in l:
                for edge,strength in l['before_J_pair_values'].items():
                    assert strength[i]==v['before_J']['Q'][''.join(sorted(edge))]
        table.append([*key,r['position'],r['intact']['S'],r['omission']['S'],
                      r['intact']['J'],r['omission']['J'],r['M']])

    c,f=a0['controls'],b0['limits']
    assert c['early_inputs']==f['first_J']
    assert c['extra_prior_use']['input']==f['one_left_at_J']
    assert c['no_completion_change_K']==f['unfinished_K_gain']
    assert c['no_completion_next_K'][-1]['sender_input']==f['unfinished_sender']
    assert c['no_last_repair_next_J'][-1]['sender_input']==f['next_sender_full_then_short'][-1]
    def replies(row):
        return ''.join(map(str,row['reply']))
    assert list(map(replies,c['no_last_repair_next_J'][1:]))==f['next_J_full_then_short']
    assert replies(c['no_completion_next_K'][-1])==f['unfinished_next_K']
    return dict(columns=['m','x','P','missed','S before','S after','J before','J after','gain'],
                agreed=table, shorter_repairs=[f['next_sender_full_then_short'][-1],
                                             f['unfinished_sender']])


if __name__=='__main__':
    emit(compare())
