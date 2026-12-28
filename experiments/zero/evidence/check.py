"""Retrospective checks on the unmodified Ada small replay. CPython 3.12.
Run python3 -ISB check.py > copy.json and compare with checks.json.
Only the exact supplied archive is used. Nothing is fitted or trained.
"""
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import hashlib
import gzip
import json
import sys
from copy import deepcopy

BASE = Path(__file__).resolve().parent
DIGEST = "788c3d17810192b2cae25c9deba126a83e8161cf2c4af84ceb8ab58a73231835"
HTML = "c40a773edb71c44996617be39b75fdcb271434b20d80a539f766b5490ee98724"
if not __debug__:
    raise SystemExit('Use Python without -O.')

def play(C, item, control):
    """The examiner gives only the chosen reading, with no forced later path."""
    w = item['device']
    worker = C.Ada(w['public'], 'derive')
    if control == 'no_probe_forecasts':
        # In consider(), the initial borrow(target), all calculations for
        # the target, the menu and the selected request are preserved.
        # At the later call borrow(key), provide NO proposal about the value
        # of the already selected, non-target setting. This is an examiner
        # intervention in a disposable copy, not an original study variant.
        borrow = worker.borrow
        def only_target(k):
            return borrow(k) if k == worker.target else ([], [])
        worker.borrow = only_target
    pages, arrivals = [], {}
    for j, page in enumerate(w['pages'], 1):
        worker.start(page['focus'], page['bare'])
        row = []
        while True:
            n = len(row) + 1
            assert n <= 7
            arrivals[j,n] = (deepcopy(worker.links),deepcopy(worker.known),deepcopy(worker.light))
            if control == 'two_grounds' and (j,n)==(3,3):
                # Only P and the bare lamp lending to Q, for this step only.
                worker.mute = frozenset([(1,0,2,-1,-1),(1,2,9,-1,-1)])
            if control == 'one_term_at_opening' and (j,n)==(7,1):
                worker.mute = frozenset([(1,1,5,18,1)])
            act = worker.act()
            worker.mute = frozenset()
            row.append([act])
            k = act['ask']
            if k is None:
                break
            assert k != page['focus']
            y = page['wire'][k]
            assert y in (0,1)
            row[-1].append(y)
            worker.hear(y)
        pages.append([[page['focus'],page['bare']],row])
    return json.loads(json.dumps([w['public'], pages])), arrivals

def same_actions(ref, variant):
    ref, variant = deepcopy(ref),deepcopy(variant)
    for record in [ref,variant]:
        for _,steps in record[1]:
            for step in steps:
                del step[0]['premises'],step[0]['predict']
    return ref==variant

def episode_summary(record):
    pages=record[1]
    act,y=pages[2][1][2]
    return dict(question_on_third=pages[2][0][0],requested=act['ask'],
        grounds_for_predicted_reply=act['premises'],predicted=act['predict'],reply=y,
        seventh_requests=[x[0]['ask'] for x in pages[6][1][:-1]],
        seventh_first_reason=pages[6][1][0][0]['why'],
        seventh_target_forecast=pages[6][1][-1][0]['forecast'])

def switch_rows(copy, columns):
    """Reassign earlier entries in both copies of the table held by the worker.
    Rows 10 and 11 are the third and fourth new pieces after 8 familiar ones.
    This is a change to storage on a fixed history, not to physical readings.
    """
    data=deepcopy(copy)
    for name in ['known','light']:
        rows,cols=getattr(data,name)
        for k in columns:
            if ((rows[10]>>k)^(rows[11]>>k))&1:
                rows[10]^=1<<k
                rows[11]^=1<<k
                cols[k]^=(1<<10)|(1<<11)
        assert all((rows[i]>>k)&1==(cols[k]>>i)&1
                   for i in range(len(rows)) for k in range(len(cols)))
    data.build()
    return data

def at_seven(worker):
    v=worker.consider()
    return dict(PQRS_on_pieces_3_and_4=[[worker.read(0,i,k) for k in (0,2,1,5)] for i in (10,11)],
        conditional_link=(18,1) in worker.links.get((1,1,5),()),
        first_request=v['ask'],recorded_grounds=v['why'])

def inspect(root):
    sys.path[:0]=[str(root/'composite'),str(root/'tests'),str(root)]
    import demo, candidate as C, alternative
    with gzip.open(root/'results/cross-replay.jsonl.gz','rt') as f:
        rows=list(map(json.loads,f))
    later=json.loads((root/'validation/opportunity.json').read_text())
    all_rows=rows+later
    samples={(r['family'],r['index']):r for r in all_rows}
    assert len(samples)==8 and len(all_rows)==9
    assert all(samples[r['family'],r['index']]['record']==r['record'] for r in all_rows)
    report={'archive':DIGEST,'distinct_histories':len(samples),'included_entries':len(all_rows)}
    observed=[]
    for (family,index),item in samples.items():
        ref, before=play(C,item,'ordinary')
        assert ref==item['record']
        count=alternative.inspect(ref,'derive')
        trial, other=play(C,item,'no_probe_forecasts')
        assert before==other and same_actions(ref,trial)
        assert all(s[0]['predict'] is None for op,steps in trial[1] for s in steps)
        proposed=[s for _,steps in ref[1] for s in steps[:-1] if s[0]['predict'] is not None]
        observed.append(dict(family=family,index=index,decisions=count,
                     requests=sum(len(ss)-1 for _,ss in ref[1]),
                     originally_definite_probe_predictions=len(proposed),
                     originally_contradicted=sum(s[0]['predict']!=s[1] for s in proposed),
                     same_cells_and_links_at_each_step=True,
                     same_requests_replies_and_target_forecasts=True))
    report['without_predictions_about_the_selected_requests']=observed
    item=samples['common',640]
    ref, first=play(C,item,'ordinary')
    second, other=play(C,item,'two_grounds')
    assert first==other and same_actions(ref,second)
    fixed=deepcopy(second)
    fixed[1][2][1][2]=ref[1][2][1][2]
    assert fixed==ref
    assert (18,1) in first[7,1][0][1,1,5]
    assert (18,1) in first[3,7][0][1,1,5]
    assert (18,1) not in first[3,6][0].get((1,1,5),())
    report['case640']={'as_recorded':episode_summary(ref),
                       'two_grounds_removed_once':episode_summary(second),
                       'identical_after_third_reply':True,
                       'omit_Q_in_original_replay':episode_summary(demo.replay(item,'no-reply')),
                       'earlier_reliance_removed_in_original_replay':episode_summary(demo.replay(item,'no-earlier-link'))}
    at7=demo.fixed(item,(6,0))
    cases={'ordinary':[], 'exchange_Q':[2], 'exchange_P':[0], 'exchange_whole_rows':list(range(10))}
    pairing={k:at_seven(switch_rows(at7,v)) for k,v in cases.items()}
    assert [x['first_request'] for x in pairing.values()]==[0,2,0,0]
    assert [x['conditional_link'] for x in pairing.values()]==[True,False,False,True]
    report['case640_reassignment_in_saved_history']=pairing
    blocked=deepcopy(at7)
    blocked.mute=frozenset([(1,1,5,18,1)])
    assert blocked.consider()['ask']==2
    report['case640']['block_only_the_one_conditional_term_first_request']=blocked.consider()['ask']
    third,_=play(C,item,'one_term_at_opening')
    report['case640']['one_term_at_opening_then_free']=episode_summary(third)
    return report

def late(root,report):
    import demo, candidate as C
    case=json.loads((root/'validation/opportunity.json').read_text())[-1]
    assert case['index']==2992
    six=demo.fixed(case,(5,6))
    v=six.consider()
    dis=(1,2,4,19,0)
    assert len(v['grounds'])==28
    assert sum(g[-1] for g in v['grounds'])==1
    assert v['forecast'] is None and demo.cut(six,[dis])==[None,0]
    eight=demo.fixed(case,(7,6))
    def inspect_state(st):
        return dict(readings_0_3_2_4=[st.read(0,15,k) for k in [0,3,2,4]],
               conditional_link=dis in C.names(st.links))
    cases={'missing':inspect_state(eight)}
    for value in (0,1):
        temp=deepcopy(eight)
        # Analyst completion of the saved table. A normally withheld
        # answer is never returned to a live worker.
        temp.target=None
        temp.put(0,value)
        cases['examiner_fills_'+str(value)]=inspect_state(temp)
    assert [x['conditional_link'] for x in cases.values()]==[False,False,True]
    report['case2992']={'piece6':dict(proposals_for_zero=27,proposals_for_one=1,forecast=None,
                        after_removing_one_term=0,examiner_target=case['device']['pages'][5]['truth']),
                        'piece8':cases,'withheld_at_8':case['device']['pages'][7]['truth']}
    assert report['case2992']['withheld_at_8']==1

if __name__=='__main__':
    archive=BASE/'Ada-small-replay.zip'
    assert hashlib.sha256(archive.read_bytes()).hexdigest()==DIGEST
    with TemporaryDirectory() as d, ZipFile(archive) as z:
        assert z.testzip() is None
        assert all(not Path(n).is_absolute() and '..' not in Path(n).parts for n in z.namelist())
        z.extractall(d)
        root=Path(d)/'Ada-small-replay'
        assert hashlib.sha256((root/'Ada-after-a-failed-comparison.html').read_bytes()).hexdigest()==HTML
        report=inspect(root)
        late(root,report)
        print(json.dumps(report,indent=2,sort_keys=True))
