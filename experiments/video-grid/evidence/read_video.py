"""Read a copied snapshot or all committed parts. No GPU required."""
import argparse, sys, json, re, ast, warnings
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from account import account, movie_digest, FIELDS, ensure, END, STEP
from ledger import VideoStore
from meaning import video_live, describe_video, accept_movie
from build import HERE
data = ast.parse((HERE/'Ada-video.py').read_text())
study, = [ast.literal_eval(n.value) for n in data.body if isinstance(n,ast.Assign)
          and getattr(n.targets[0],"id",None)=="VIDEO_ID"]
fixture = json.loads((HERE/'fixture.json').read_text())
checks = json.loads((HERE/'snapshot_checks.json').read_text())


def check(p):
    accept_movie(p,fixture)


def snapshot(path):
    doc = json.loads(path.read_text())
    meta = doc['journal']
    count = meta['pieces']
    ensure(meta['study_id']==study and type(count) is int and 0<=count<=END,'Wrong study or range')
    ensure((count==0 and meta['head'] is None) or
           (count>0 and re.fullmatch('[0-9a-f]{16}',meta['head'])), 'Bad snapshot head')
    status = doc['status']
    ensure((count==END and status=='complete') or
           (count<END and status in ('running','paused')), 'Completion mismatch')
    total, recent = doc['covered'], doc['final_piece_of_this_snapshot']
    ensure(movie_digest([total,recent])==checks[count], 'Coverage or witness mismatch')
    rebuilt = describe_video(total, recent, status, doc['checked'])
    rebuilt['journal'] = meta
    ensure(movie_digest(doc)==movie_digest(rebuilt), 'Wrong legend, meanings or examples')
    return doc


def read(path):
    path = Path(path)
    if not path.is_dir():
        return snapshot(path)
    # Recover the full chain even between a commit and publishing a new snapshot.
    journal = VideoStore(path,study,check,{})
    count = len(journal.pieces)
    try:
        doc = snapshot(path/'Ada-video-live.json')
        ensure(doc['journal']['pieces']==count and doc['journal']['head']==journal.head,
               'Live file is stale or refers to a different history')
        ensure(account(journal.pieces)==doc['covered'],'Snapshot and parts disagree')
        return doc
    except (OSError, ValueError, KeyError, TypeError, IndexError) as e:
        warnings.warn("Using the parts instead of the live file. "+str(e))
        status = 'complete' if count==END else 'recovered'
        doc = video_live(journal.pieces,status,{'rebuilt_from_parts':True})
        doc['journal'] = dict(study_id=study,pieces=count,head=journal.head)
        return doc


if __name__=="__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('path')
    a = p.parse_args()
    record = read(a.path)
    print('All committed parts checked' if Path(a.path).is_dir() else
          'Snapshot totals and examples checked. No part chain checked.')
    print(record['status'],record['journal'])
    print(json.dumps(record['covered'],indent=2))
