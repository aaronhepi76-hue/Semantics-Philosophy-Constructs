"""Replay all CPU records through the actual notebook journal and reporting code.

This does not need Drive or a GPU. It tests resumption, not device execution.
"""
from pathlib import Path
import io, json, ast, contextlib, runpy, tempfile, sys, warnings
ROOT = Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
from build import notebook
from host_records import from_host
from read_video import read


def main(folder):
    source, cells = notebook()
    assert len(cells['cells']) == 1 and cells == json.loads((ROOT/"Ada-video.ipynb").read_text())
    assert source == (ROOT/"Ada-video.py").read_text() == ''.join(cells["cells"][0]["source"])
    assert cells['cells'][0]['outputs']==[]
    ast.parse(source, feature_version=(3,10))
    api = runpy.run_path(str(ROOT/"Ada-video.py"))
    fixture, identity = api["VIDEO_CPU"], api["VIDEO_ID"]
    with (folder/'grid.bin').open('rb') as grid, (folder/'full.txt').open() as rows:
        records = list(from_host(grid,rows))
    assert len(records)==len(fixture['pieces'])==256
    for piece in records:
        api['accept_movie'](piece, fixture)
    assert api['account'](records)==fixture['total']

    class Engine:
        device=dict(name='CPU input for storage test')
        def __init__(self):
            self.break_at = None
            self.calls = []
        def test(self):
            return len(api["ref_samples"]())
        def piece(self, pid, *layout):
            self.calls.append(pid)
            if pid==self.break_at:
                raise KeyboardInterrupt()
            return records[pid]

    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        # Interruption after the journal commit and before the live snapshot.
        other = tmp/"interrupt"
        store = api["VideoStore"](other,identity,lambda p: api['accept_movie'](p,fixture),{})
        store.commit(records[:1])
        with warnings.catch_warnings(record=True) as notices:
            warnings.simplefilter('always')
            assert read(other)['journal']['pieces']==1 and len(notices)==1
            one = store.snapshot(api["video_live"](store.pieces,"running",{}))
            store.commit(records[1:2])
            assert read(other)['journal']['pieces']==2 and len(notices)==2
            for key in ('legend','count','image','piece','meaning'):
                doc = json.loads(json.dumps(one))
                if key=='legend':
                    doc['direction_ids'][2]='down'
                if key=='count':
                    doc['covered']['events']['joint_only']=-1
                if key=='image':
                    doc['covered']['first']['joint_only'][2]+=65536
                    doc['earliest']['joint_only']['Y']='1208f'
                if key=='piece':
                    doc['final_piece_of_this_snapshot']=api['account']([])
                if key=='meaning':
                    doc['meanings']['opposite']='anything goes'
                live = other/'Ada-video-live.json'
                live.write_text(json.dumps(doc))
                try:
                    read(live)
                except ValueError:
                    pass
                else:
                    raise AssertionError("Accepted damaged "+key)
                assert read(other)['covered']==api["account"](records[:2])
            assert len(notices)==7
        job = Engine()
        journal = tmp/"one"
        def run(target=journal):
            return api["run_video"](job,target,identity,fixture,30,8)
        with contextlib.redirect_stdout(io.StringIO()):
            job.break_at = 12
            first = run()
            assert first["status"] == "paused" and first["journal"]["pieces"] == 12
            assert first["covered"] == api["account"](records[:12])
            assert read(journal)==first
            job.break_at = None
            job.calls.clear()
            (journal/"Ada-video-live.json").write_text("stale")
            end = run()
            assert job.calls == [3]*3+list(range(12,256))
            assert end == json.loads((journal/"Ada-video-live.json").read_text())
            job.calls.clear()
            replayed = run()
            assert job.calls == [] and end["journal"]["head"]==replayed["journal"]["head"]
            assert end["status"]=="complete" and end["covered"]==fixture["total"]
            assert end["earliest"]==replayed["earliest"]
            assert read(journal)==read(journal/"Ada-video-live.json")==replayed
            clean = run(tmp/"two")
            assert end['covered']==clean['covered'] and end['earliest']==clean['earliest']
            old = records[7]
            records[7] = dict(old, membership='invalid')
            try:
                run(tmp/"bad")
            except ValueError as e:
                assert 'CPU comparison failed' in str(e)
            else:
                raise AssertionError('Accepted damaged calculation')
            records[7] = old
            live = json.loads((tmp/"bad"/"Ada-video-live.json").read_text())
            assert live['journal']['pieces']==1
            assert run(tmp/"bad")['covered']==clean['covered']
        api["show_video"](end)
    print("Restart at 12, stale live file, clean run, completed reopen, damage at 7, retry passed.")


if __name__ == '__main__':
    main(Path(sys.argv[1]))
