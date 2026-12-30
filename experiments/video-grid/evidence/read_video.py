"""Read a downloaded snapshot or verify an entire local return, without a GPU."""
import argparse, sys, json, re
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from account import account, movie_digest, FIELDS, ensure, END, STEP
from ledger import VideoStore
from coord import ref_events, ref_prefix, ref_ordered
from build import HERE
import ast
data = ast.parse((HERE/'Ada-video.py').read_text())
study, = [ast.literal_eval(n.value) for n in data.body if isinstance(n,ast.Assign)
          and getattr(n.targets[0],"id",None)=="VIDEO_ID"]
fixture = json.loads((HERE/'fixture.json').read_text())


def check(p):
    ensure(movie_digest(p) == fixture['pieces'][p['id']], 'CPU record mismatch')


def read(path):
    path = Path(path)
    folder = path.is_dir()
    live = path/"Ada-video-live.json" if folder else path
    info = json.loads(live.read_text())
    count = info['journal']['pieces']
    ensure(info['journal']['study_id']==study and 0<=count<=END, 'Not this video study')
    s = info['covered']
    ensure(s['middle_images']==count*STEP, 'Range mismatch')
    ensure((info['status']=='complete')==(count==END), 'Completion mismatch')
    if count==END:
        ensure(s==fixture['total'], 'Full result mismatch')
    if folder:
        # On a local copy containing all parts, verify up to the snapshot.
        journal = VideoStore(path,study,check,{})
        ensure(count <= len(journal.pieces), 'Snapshot ahead of downloaded parts')
        ensure(account(journal.pieces[:count])==s, 'Incorrect cumulative counts')
        ensure(info['final_piece_of_this_snapshot']==account(journal.pieces[max(0,count-1):count]),
               'Incorrect latest piece')
        head = info['journal']['head']
        if count:
            matched = False
            for part in journal._parts:
                if part.stem.rsplit('-',1)[1].startswith(head):
                    end = json.loads(part.read_text())['pieces'][-1]['id']+1
                    matched |= end==count
            ensure(matched and re.fullmatch('[0-9a-f]{16}',head), 'Snapshot head absent')
        else:
            ensure(head is None,'Unexpected first head')
    ensure(info['earliest'].keys()==s['first'].keys(),'Missing examples')
    for event, (idx, group, y, xs) in s['first'].items():
        m = (idx<<2)|3
        ensure(idx < s['middle_images'] and xs==sorted(set(xs)) and len(xs)>=2, 'Invalid class')
        ensure(len({ref_prefix(x,m) for x in xs})==1,'Unequal prefixes')
        ensure((ref_events(xs,m,y)>>FIELDS.index(event))&1,'Event not present')
        example = dict(middle_index=idx, class_in_middle=group, M=f'{m:04x}', Y=f'{y:04x}',
                       earlier=[dict(X=f'{x:04x}',pairs=[list(t) for t in ref_ordered(x,m,y)]) for x in xs])
        ensure(example==info['earliest'][event], 'Incorrect example')
    return info


if __name__=="__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('path')
    a = p.parse_args()
    record = read(a.path)
    print('All committed parts checked' if Path(a.path).is_dir() else
          'Snapshot only. No part chain checked.')
    print(record['status'],record['journal'])
    print(json.dumps(record['covered'],indent=2))
