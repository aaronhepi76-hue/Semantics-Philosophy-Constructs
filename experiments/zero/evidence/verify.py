"""Repeat the four retrospective analyses and verify the claims made in the note."""
from pathlib import Path
from itertools import permutations
from collections import Counter
from hashlib import sha256
import json
import subprocess
import sys

D=Path(__file__).resolve().parent
identity='788c3d17810192b2cae25c9deba126a83e8161cf2c4af84ceb8ab58a73231835'

def repeat(script, saved):
    if '--selected' in sys.argv:
        cmd = [str(D/'selected_inputs.py'), script]
    else:
        cmd = [str(D/(script+'.py'))]
    result=subprocess.run([sys.executable,'-ISB', *cmd],cwd=D,
                          check=True,capture_output=True,text=True)
    assert result.stdout==(D/(saved+'.json')).read_text()
    print('Reproduced',saved+'.json')
    return json.loads(result.stdout)


def verify():
    if not __debug__ or ('--selected' not in sys.argv and sha256((D/'Ada-small-replay.zip').read_bytes()).hexdigest()!=identity):
        raise SystemExit('Use the original archive and normal Python checks.')
    a=repeat('check','checks')
    h=repeat('history','history')
    j=repeat('reconstruct','reconstruction')
    z=repeat('replies','replies')
    assert a['archive']==h['archive']==j['archive']==identity
    assert (a['included_entries'],a['distinct_histories'])==(9,8)
    records=a['without_predictions_about_the_selected_requests']
    assert len(records)==8
    assert all(r['same_cells_and_links_at_each_step'] and
               r['same_requests_replies_and_target_forecasts'] for r in records)
    assert [sum(r[k] for r in records) for k in ('decisions','requests',
           'originally_definite_probe_predictions','originally_contradicted')]==[322,258,169,33]
    m=a['case640']
    for name,expected in (
        ('as_recorded',(1,0,0)),('two_grounds_removed_once',(None,0,0)),
        ('omit_Q_in_original_replay',(1,None,2)),('one_term_at_opening_then_free',(1,0,2))):
        row=m[name]
        assert (row['predicted'],row['reply'],row['seventh_requests'][0])==expected
        assert row['requested']==2 and row['seventh_target_forecast']==0
    assert m['identical_after_third_reply']
    t=a['case640_reassignment_in_saved_history']
    for k,terms in {'ordinary':(True,0),'exchange_Q':(False,2),'exchange_P':(False,0),
                    'exchange_whole_rows':(True,0)}.items():
        assert (t[k]['conditional_link'],t[k]['first_request'])==terms
    assert a['case2992']['piece6']['examiner_target']==1
    assert h['counts']['pairs']==64*36
    assert len(h['equal_state_pairs'])==32
    assert not any(row['differing_probes'] for row in h['equal_state_pairs'])
    diff=[row for row in h['equal_state_pairs'] if row['flags']['different_final_forecast_on_different_targets']]
    assert len(diff)==1 and diff[0]['index']==2992 and not diff[0]['flags']['one_question_is_original']
    assert all(x['different_request_orders']==x['different_probe_predictions']==0 for x in j['cases'])
    assert sorted(x['possible_question_lists'] for x in j['cases'])==[1]*6+[2,27]
    assert sorted(len(x['without_repetitions']) for x in j['cases'])==[1]*7+[6]
    c=next(x for x in j['cases'] if x['index']==640)
    schedules={(0,i,k,4,f,3,1,5) for i,k,f in permutations([6,7,8])}
    assert {tuple(i) for i in c['with_same_unordered_set']}==schedules
    assert {tuple(x['questions']) for x in z}==schedules
    assert [r['questions'] for r in z if r['recorded']]==[[0,8,7,4,6,3,1,5]]
    first=Counter()
    for row in z:
        assert row['every_ordinary_end_state_matches']
        q=row['questions'][2]
        r=row['comparisons']['R']
        v=row['comparisons']['Q']
        assert r['before']['predicted_reply']==v['before']['predicted_reply']==1
        assert r['zero']==v['before']
        order=('before','zero','absent','one')
        rf=[r[t]['target_forecast'] for t in order]
        vf=[v[t]['target_forecast'] for t in order]
        assert rf==([1,1,1,1] if q==6 else [1,None,1,1])
        assert vf==([1,None,1,1] if q==6 else [None,None,None,None])
        assert len(r['before']['proposals'])==6
        assert [p[-1] for p in r['zero']['proposals']]==([1,1] if q==6 else [1,0,1])
        assert [p[-1] for p in v['zero']['proposals']]==([1,0,1] if q==6 else [1,0,0,1])
        first['Q' if vf[0]==1 else 'R']+=1
    assert first==Counter(R=4,Q=2)
    print('All reported comparisons agree. Six orders survive. The first conflict is at R in four and Q in two.')


if __name__=='__main__':
    if sys.argv[1:] not in ([], ['--selected']):
        raise SystemExit('Use verify.py --selected or verify.py with the original archive.')
    verify()
