"""Read an Ada-return.json or a local demonstration. No Drive calls or file modifications."""
import argparse
import gzip
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import ada_colab as ac
import after_refusal as ar
from after_sweep import large_truth

records=Path(__file__).resolve().parents[1]/'records'


def review(data, pilot=False):
    identity=data['header']['identity']
    ac.insist(identity['version']==ac.VERSION, "Use the notebook version that created this file")
    seed=identity['seed']
    progress=data['progress']
    ac.insist(progress['counts']['panels']==progress['next_id'], "summary cursor")
    ac.insist(not progress['counts']['pair_disagreements'], "In-scope failure. Review that case first.")
    examples=progress['examples']
    result=dict(panels=progress['next_id'], seed=seed, last_committed_measurement=data.get('last_session'),
                scope='Selected cases only. This does not verify the full batch chain.', examples={})
    for name in ('two_distinct_failed','withdrawal_from_consistent','withdrawal_exposes','unplanted_gap'):
        if name not in examples:
            continue
        r=examples[name]
        i=r['id']
        ac.insist(isinstance(i,int) and 0<=i<progress['next_id'], 'example not in run')
        p=ac.make_panel(i,seed,(7,10),cycle=64) if pilot else ac.make_panel(i,seed)
        ac.insist(ac.serialize(p)==ac.serialize(r['input']),'input mismatch')
        pre=ac.prepare_panel(p)
        ac.insist(pre[6]==r['joint_commitment'],'proposal mismatch')
        pair=p['gates']
        wire=pair+(p['hidden'],)
        attempts=[]
        if name=='two_distinct_failed':
            masks=[r['route']['distinct_fail']]
        elif name.startswith('withdrawal'):
            mask,j=r['consistent_withdrawal' if name=='withdrawal_from_consistent' else 'withdrawal']
            ac.insist(mask & (1<<j),'nothing to withdraw')
            masks=[mask,mask^(1<<j)]
        else:
            masks=[r['least_hidden']]
        for mask in masks:
            ac.insist(0<=mask<1<<p['m'],'mask outside panel')
            ev=tuple(e for j,e in enumerate(p['events']) if mask&(1<<j))
            fixed=None
            if name=='two_distinct_failed':
                proposals=[tuple(i for i,b in enumerate(plan) if ac.flag(b,mask)) for plan in pre[4]]
                ac.insist(proposals[0]!=proposals[1] and all(ar.device(wire)(s) for s in proposals),'two failed proposals')
                fixed=proposals[0]
            follow=ar.checked(p['k'],ev,wire,force_first=fixed,trace=True)
            expected=large_truth(p['k'],ev,wire)
            ordinary=large_truth(p['k'],ev,pair)
            ac.insist(ordinary==tuple(ac.flag(b,mask) for b in pre[1]),'pair calculation')
            ac.insist(expected==(follow['zero'],follow['one']),'changed result')
            attempts.append(dict(mask=mask,readings=ac.describe(r,mask),pair=ordinary,
                                 with_extra_group=expected,follow_up=follow))
        if name=='two_distinct_failed':
            ac.insist(attempts[0]['with_extra_group'][1],'no alternative')
        else:
            ac.insist(attempts[-1]['pair'][1] and not attempts[-1]['with_extra_group'][1], 'missed difference')
            if len(attempts)>1:
                ac.insist(attempts[0]['pair']==attempts[0]['with_extra_group'], 'already different')
                if name=='withdrawal_from_consistent':
                    ac.insist(attempts[0]['pair'][0],'expected a consistent list before removal')
        result['examples'][name]=dict(panel=i,records=attempts)
    return result


def demo(big=False):
    if not big:
        return review(dict(header=dict(identity=dict(seed=2801,version=ac.VERSION)),
                           progress=json.loads((records/'seven-controls-summary.json').read_text())),True)
    panels=json.loads(gzip.decompress((records/'large-panels.json.gz').read_bytes()))
    with TemporaryDirectory() as d:
        book=ac.RecordBook(d,ac.VERSION,2801)
        book.commit(panels[:8],{'source':'local CPU demonstration'})
        return review(json.loads(book.return_path.read_text()))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    source=parser.add_mutually_exclusive_group(required=True)
    source.add_argument('--file',type=Path,help='path to a saved Ada-return.json')
    source.add_argument('--demo',choices=('small','large'), help='replay already known records')
    args=parser.parse_args()
    out=review(json.loads(args.file.read_text())) if args.file else demo(args.demo=='large')
    print(json.dumps(out,indent=2))
