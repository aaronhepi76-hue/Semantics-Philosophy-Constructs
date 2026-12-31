"""One writer. Timings are for arranging the examiner's GPU work only."""
from check_device import *  # standalone
from summaries import *  # standalone
from journal import DetailStore, read_detail_snapshot  # standalone


def detail_describe(w,h,level,info,code,cases):
    return dict(version=code,source='clip' if info else 'controlled',width=w,height=h,
                level=level,decoded=info,sequence=detail_digest(cases),panels=len(cases),
                brightness='Low below 128-half. High from 128+half. At half=0 film binary. '
                           'After darkness the optical probe always permits intermediate.',
                coordinate='Origin upper left. N E S W. No wrapping of optical or wire contacts.')


def detail_show(report):
    s=report['progress']
    print(f"{report['status']}   {s['completed']:,} / {s['total']:,} panels   "
          f"{s['viewing_updates']:,} viewing updates   {s['individual_named_tests']:,} probe readings",
          flush=True)
    if report['latest']:
        q=report['latest']
        name=('reverse' if report['settings']['source']=='clip' else 'far_with_direct_history_fixed')
        v=q['contrasts']['connected'][name]
        print(f"  {q['film']['kind']}   {name}   firing changed at {v['firing']:,} centres, "
              f"last pulses at {v['last']:,}, later N response at {v['S_then_N']:,}",flush=True)
        original=q['contrasts']['connected']
        remote=original.get('remote_arrivals_plus_minus')
        if remote is None:
            groups=[('Same direct categories',original['same_direct_categories']['reverse']['partition'])]
        else:
            groups=zip(['Outside direct reach from ++','Outside direct reach from --'],remote)
        for label,item in groups:
            print(f"  {label}   changed incoming histories {item['different_deliveries']:,}   "
                  f"forced only {item['only_forced']:,}   intermediate but same firing "
                  f"{item['intermediate_same_firing']:,}   firing changed {item['changed_firing']:,}",flush=True)
        if 'far_from_minus_direct_fixed' in original:
            minus=original['far_from_minus_direct_fixed']
            print(f"  Other direction held fixed   firing changed at {minus['firing']:,}, "
                  f"later N response at {minus['S_then_N']:,}",flush=True)
        else:
            print(f"  Same last pulses and changed N at {original['equal_last_changed_N']['reverse']:,}",
                  flush=True)
    if report['latest_example_ids']:
        print('  New examples, by panel ID',report['latest_example_ids'],flush=True)
    if report['status']=='complete':
        print('Complete. The counts compare supplied films. They are not judgements of movement.')


def detail_prepare(device,w,h,clip,first):
    device.release()
    print("Comparing the GPU with the independent CPU calculation, including displayed probes.",
          flush=True)
    calibration=detail_calibration(device)
    detail_require(calibration['digest']==DETAIL_CPU_REFERENCE,'Calibration digest changed')
    device.release()
    run=DetailRun(device,h,w,clip)
    print(f"Buffers {run.needed/2**30:.2f} GiB   "
          f"{w*h:,} Adas in each of {run.lanes} separate fields",flush=True)
    # Equal material under two layouts on the actual raster. Tuning runs do not count.
    d=dict(first)
    if not run.clip:
        d=detail_case('continuous',1,24,16)
    timing={128:[],256:[]}
    reference=None
    for threads in [128,256,256,128]:
        run.threads=threads
        device.sync()
        begin=time.perf_counter()
        result=detail_piece(run,0,d)
        device.sync()
        timing[threads].append(time.perf_counter()-begin)
        if reference is not None:
            detail_require(result==reference,'Full-size layout comparison failed')
        reference=result
    run.threads=min(timing,key=lambda k:min(timing[k]))
    calibration.update(layout_seconds={str(k):v for k,v in timing.items()},
                       threads=run.threads,full_size_repeat=detail_digest(reference))
    print(f"Reference checks passed. Using {run.threads} threads. "
          "The four full-size repeats are excluded.",flush=True)
    return run,calibration


def detail_execute(folder,device,settings,cases,clip,interval=30,cap=32,limit=None,
                   prepare=detail_prepare,show=detail_show):
    w,h=settings['width'],settings['height']
    detail_require(type(cap) is int and 1<=cap<=64 and type(interval) in (int,float)
                   and 1<=interval<=600,'Use a checkpoint target of 1 to 600 seconds')
    total=len(cases)
    def validate(p):
        detail_validate(p,cases,h,w)
    log=DetailStore(folder,detail_digest(settings),total,validate,device.device)
    start=len(log.pieces)
    print('Live results',Path(folder)/'Ada-arrivals-live.json')
    print(f'Recovered {start:,} / {total:,} checked panels', flush=True)
    progress=DetailProgress(settings)
    progress.add(log.pieces)
    progress.since_last={}
    pace=dict(resumed_at=start,interval_target_seconds=interval,
              max_panels_between_saves=cap,writer='one runtime per folder')
    if start==total:
        live=Path(folder)/'Ada-arrivals-live.json'
        if live.is_file():
            from_snapshot=read_detail_snapshot(live,detail_digest(settings),total)
            if (from_snapshot.get('status')=='complete' and
                from_snapshot['journal']['pieces']==total):
                rebuilt=progress.report('complete',calibration={},pace=pace,total=total)
                if all(from_snapshot.get(k)==rebuilt[k] for k in rebuilt if k not in
                       ('latest_example_ids','pace','verified_before_survey')):
                    show(from_snapshot)
                    return from_snapshot
        report=log.snapshot(progress.report('complete',{'note':'Rebuilt from all parts.'},pace,total))
        show(report)
        return report
    run,calibration=prepare(device,w,h,clip,cases[start])
    pending=[]
    t0=last=time.perf_counter()
    base=progress.ticks

    def publish(status):
        nonlocal last
        if pending:
            log.commit(pending)
            progress.add(pending)
            pending.clear()
        elapsed=time.perf_counter()-t0
        pace.update(session_seconds=round(elapsed,3),
                    saved_updates_per_second=int((progress.ticks-base)*run.n*run.lanes/max(.001,elapsed)),
                    checkpoint_target_is_soft=True)
        report=log.snapshot(progress.report(status,calibration,pace,total))
        show(report)
        last=time.perf_counter()
        return report

    for i in range(start,total):
        try:
            result=detail_piece(run,i,cases[i])
            validate(result)
            pending.append(result)
        except KeyboardInterrupt:
            print('Interrupted. Saving only complete panels. Rerun this cell to resume.',flush=True)
            return publish('complete' if len(log.pieces)+len(pending)==total else 'paused')
        if i+1==total:
            return publish('complete')
        if limit is not None and i-start+1>=limit:
            return publish('paused')
        if i==start or len(pending)>=cap or time.perf_counter()-last>=interval:
            publish('running')


DETAIL_CPU_REFERENCE='50418873f6d5d0f75ea42d38cb51093730b1948608ce859363507652b6b6d242'


def detail_colab(source,code,label,resolution,level,video,first,count,interval):
    detail_require(isinstance(label,str) and re.fullmatch(r'[A-Za-z0-9_-]{1,40}',label),
                   'Use a short run name with letters, digits, - and _')
    cp=detail_cupy()
    device=DetailGPU(cp,source)
    print('GPU',device.device,flush=True)
    from google.colab import drive
    drive.mount('/content/drive')
    clip=info=None
    if video.strip():
        clip,info=detail_decode(video.strip(),first,count)
        t,h,w=clip.shape
        print(f"Using {t} decoded frames at native {w} by {h}. "
              "No source frames or file name in checkpoints.",flush=True)
    else:
        w,h={'HD':(1920,1080),'4K':(3840,2160),'Small':(960,540)}[resolution]
    cases=detail_cases(level,w,None if clip is None else len(clip))
    settings=detail_describe(w,h,level,info,code,cases)
    print(f"{len(cases):,} comparisons   {sum(c['ticks'] for c in cases)*w*h*(12 if clip is None else 8):,} "
          "viewing updates planned. One writer per folder.",flush=True)
    path=Path('/content/drive/MyDrive/Fable-Ada-Arrivals')/(label+'-'+detail_digest(settings)[:12])
    saved=detail_execute(path,device,settings,cases,clip,interval)
    if saved['status']=='complete':
        print('All panels committed on the mount. Allow Drive to finish syncing before disconnecting.',flush=True)
    return saved
