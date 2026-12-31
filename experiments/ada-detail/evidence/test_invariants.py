"""Regression checks following the first implementation review."""
from exercise import *
from run_detail import *


def controls():
    backend=DetailHost()
    h,w=24,51
    seed=detail_cases('First look',w)
    cfg=detail_describe(w,h,'First look',None,'temporary',seed)
    sample=DetailProgress(cfg)
    run=DetailRun(backend,h,w)
    first=detail_piece(run,0,seed[0])
    sample.add([first])
    assert 'future_difference_missing_from_all_immediate_tests' in sample.events
    assert all('example' not in event for event in sample.events.values())
    digest=detail_unpack(first,h)
    assert np.all(digest.sum(1)==w)
    assert np.array_equal(run.rows,detail_rows(first,h))
    # Same-centre conjunction even when the difference of totals is negative.
    q=detail_piece(run,2,seed[2])
    lst=q['readings'][0]
    assert lst['exterior'][6]<=lst['exterior'][2] and lst['same_last_outside'][0]>0
    example=detail_random(26).integers(0,256,(6,4,5),dtype=np.uint8)
    clip_run=DetailRun(backend,4,5,example)
    d=detail_cases('First look',5,6)[0]
    p=detail_piece(clip_run,0,d)
    assert p['readings'][0]['same_last_changed_test'][0]>0
    order_check=detail_random(18).integers(0,256,(6,3,2),dtype=np.uint8)
    two=detail_piece(DetailRun(backend,3,2,order_check),0,d)
    detail_validate(two,[d],3,2)
    assert [item['totals'][0][6] for item in two['readings']]==[1,1]
    assert two['aligned'][0]['both'][0][6]==0
    full=detail_rows(q,h)
    assert full[0,1,h//2-2]==5 and full[0,1,h//2+1]==15
    assert full[0,47,h//2-2]==14 and full[0,47,h//2+1]==3
    orders=detail_cases('Extended',5,6)
    unique={tuple(detail_plan(k)[:,2,0,3].tolist()) for k in orders if k['s']==1 and k['half']==24}
    assert len(unique)==sum(k['s']==1 and k['half']==24 for k in orders)
    # Keep all six orientation contrasts; sign reversal maps the positive
    # comparison in a second display onto the negative one in the first.
    d=seed[3]
    m=DetailRun(backend,41,79)
    orig=m.run(d)
    class Mirror(DetailHost):
        def dispatch(self,k,lanes,n,args,threads):
            if k=='render':
                args=(args[0],args[1][:,::-1].copy(),*args[2:])
            super().dispatch(k,lanes,n,args,threads)
    rev=DetailRun(Mirror(),41,79).run(d)
    assert np.array_equal(orig[:,46:60],rev[:,:14])
    assert np.array_equal(orig[:,60:62],rev[:,64:66])
    # Force a wrong final optical display when all tables are zero. A pulse
    # check by itself would not distinguish this substitution from grey.
    class BadTest(DetailHost):
        def dispatch(self,k,lanes,n,args,threads):
            if k=='field' and args[-1] and np.any(args[0]==128):
                args[0].fill(0)
            super().dispatch(k,lanes,n,args,threads)
    wrong=DetailRun(BadTest(),5,5,np.zeros((6,5,5),np.uint8))
    wrong.run(detail_cases('First look',5,6)[0])
    try:
        wrong.actual_probe(d)
    except ValueError as e:
        assert 'Physical probe mismatch' in str(e)
    else:
        raise AssertionError('Dark substitution went undetected')
    # A validly sealed summary with wrong counts is a software error.
    cases=seed[:1]
    settings=detail_describe(w,h,'First look',None,'temporary',cases)
    with tempfile.TemporaryDirectory() as tmp:
        with contextlib.redirect_stdout(io.StringIO()):
            store=DetailStore(tmp,detail_digest(settings),1,
                              lambda p:detail_validate(p,cases,h,w),backend.device)
            store.commit([first])
            store.snapshot(dict(status='complete',progress={'completed':888}))
            restored=detail_execute(tmp,backend,settings,cases,None)
            assert restored['progress']['completed']==1
    return dict(aligned_reversals=[1,1,0],retained_original_rows=[5,15,14,3],
                exterior_last_changes=lst['exterior'][2],exterior_later_changes=lst['exterior'][6],
                same_final_changed_test=lst['same_last_outside'][0],
                six_frame_unique_scrambles=len(unique),second_baseline='matches reversed lanes',
                zero_strength_dark_replacement='rejected',sealed_wrong_coverage='reconstructed',
                row_patterns='checked',panel_event_address='omitted')


if __name__=='__main__':
    print(json.dumps(controls(),indent=2))
