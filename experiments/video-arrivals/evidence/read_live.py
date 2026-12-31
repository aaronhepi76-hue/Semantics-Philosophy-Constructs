"""Read a local copy of the Ada video checkpoints. No network, GPU or writes.

python3 -B read_live.py /path/to/Ada-arrivals-live.json
python3 -B read_live.py /path/to/dedicated-folder [--panel 9] [--row 538]
"""
import argparse
from build import notebook
from run_detail import *


def recording_patterns(pieces):
    """Count the two four-playback patterns under two explicit scopes."""
    def counts(items):
        return dict(panels=len(items),
            bin_6=sum(p['readings'][0]['patterns'][6] for p in items),
            bin_9=sum(p['readings'][0]['patterns'][9] for p in items))
    first=[p for p in pieces if p['film']['seed']==0]
    return dict(meaning='Connected. Bin 6 fires on reversal and shuffle only. '
                        'Bin 9 fires on recorded and still only. Other responses stay quiet.',
                seed_zero=counts(first),all_saved_shuffles=counts(pieces),
                note='All-shuffle totals reuse the other three playbacks. '
                     'These are centre-panel counts, not independent observations.')


def inspect_result(source,panel=None,row=None):
    directory=source.is_dir()
    path=source/'Ada-arrivals-live.json' if directory else source
    provisional=json.loads(path.read_bytes())
    s=provisional['settings']
    h,w,level=s['height'],s['width'],s['level']
    clip=s['source']=='clip'
    ticks=s['decoded']['frames'] if clip else None
    version=notebook()[0].split('\nDETAIL_VERSION = ')[1].split("'")[1]
    cases=detail_cases(level,w,ticks)
    expected=detail_describe(w,h,level,s['decoded'],version,cases)
    detail_require(s==expected,'Different settings, program version or movie list')
    j=detail_digest(s)
    total=len(cases)
    doc=read_detail_snapshot(path,j,total)
    detail_require(doc==provisional,'Summary changed while reading, try again')
    def validate(p):
        detail_validate(p,cases,h,w)
    meta=doc['journal']
    n=meta['pieces']
    latest=doc['latest']
    detail_require(0<=n<=total and (latest is not None)==(n>0),'Invalid summary extent')
    lanes=8 if clip else 12
    detail_require(doc['progress']==dict(completed=n,total=total,Adas_in_one_field=h*w,
        fields_per_panel=lanes,viewing_updates=h*w*lanes*sum(c['ticks'] for c in cases[:n]),
        individual_named_tests=w*lanes*sum(max(0,h-2*c['s']) for c in cases[:n])),
        'Incorrect summary progress')
    item=None
    if n:
        item=latest['raw']
        detail_require(item['id']==n-1,'Mismatched latest panel')
        validate(item)
        check=DetailProgress(s)
        check.add([item])
        detail_require(latest==check.report('checking',{},{},total)['latest'],
                       'Latest conclusion changed')
    result=dict(scope='Live file only. Earlier records and chain not checked.',
                stated_status=doc['status'],snapshot=doc['progress'],
                study_id=j,version=version,latest_utc=meta['utc'],
                latest_head=meta['head'])
    if clip:
        result['live_pattern_scope']='pattern_* covers seed zero. all_pattern_* includes every saved shuffle.'
    if directory:
        # This directory already exists. Opening the journal validates it.
        # No calls to commit, snapshot or the runner here.
        log=DetailStore(source,j,total,validate,{})
        progress=DetailProgress(s)
        progress.add(log.pieces[:n])
        rebuilt=progress.report('checking',{},{},total)
        for key in ['progress','latest','panels_to_replay','totals_by_movie','guide','totals_scope']:
            detail_require(rebuilt[key]==doc[key],'Snapshot differs from saved prefix at '+key)
        if n<len(log.pieces):
            progress.add(log.pieces[n:])
        current=progress.report('checked',{},{},total)
        result.update(scope='All local parts and visible summary prefix checked.',
                      checked=current['progress'],head=log.head,
                      panels_to_replay=current['panels_to_replay'],
                      totals_scope=current['totals_scope'],totals_by_movie=current['totals_by_movie'])
        if clip:
            counted=recording_patterns(log.pieces)
            if log.pieces:
                for num in (6,9):
                    detail_require(counted['all_saved_shuffles']['bin_'+str(num)]==
                        current['totals_by_movie']['clip']['all_pattern_'+str(num)],
                        'All-shuffle totals differ')
                    detail_require(counted['seed_zero']['bin_'+str(num)]==
                        current['totals_by_movie']['clip']['pattern_'+str(num)],
                        'Recording pattern scope differs from the saved calculation')
            result['recorded_patterns']=counted
        if log.pieces:
            if panel is None:
                panel=len(log.pieces)-1
            detail_require(0<=panel<len(log.pieces),'Panel not saved')
            item=log.pieces[panel]
        else:
            detail_require(panel is None,'No panel saved')
    else:
        detail_require(panel is None or (n and panel==n-1),'Request earlier panels from the folder')
    if item is None:
        return result
    r=DetailProgress(s)
    r.add([item])
    details=r.report('checking',{},{},total)['latest']
    details.pop('raw')
    details['both_wirings']=item['aligned']
    details['control_order']=['isolated'] if clip else ['separated','isolated']
    details['contrast_order']=detail_keys(clip)
    details['column_order']=list(DETAIL_NAMES)
    if not clip:
        details['minus_example']=item['minus_example']
        details['profile']=item['profile']
        details['minus_profile']=item['minus_profile']
    if row is not None:
        detail_require(0<=row<h,'Row outside frame')
        a=detail_rows(item,h)
        details['row']=row
        details['counts_in_row']=a[:,:,row].tolist()
        details['row_legend']=detail_legend(clip)['rows_by_y']
    result['panel']=details
    return result


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('path',type=Path)
    p.add_argument('--panel',type=int)
    p.add_argument('--row',type=int)
    a=p.parse_args()
    print(json.dumps(inspect_result(a.path,a.panel,a.row),indent=2))
