"""Read a saved, a stale and a complete local summary and a damaged copy."""
from read_live import inspect_result
from exercise import isolated
from host import DetailHost
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import contextlib
import io


def check():
    ns=isolated()
    dev=DetailHost()
    outcomes=[]
    for clip in (None,ns['detail_random'](445).integers(0,256,(13,17,23),dtype='uint8')):
        h,w=(24,51) if clip is None else clip.shape[1:]
        desc=None if clip is None else {'frames':len(clip)}
        cases=ns['detail_cases']('First look',w,None if clip is None else len(clip))
        settings=ns['detail_describe'](w,h,'First look',desc,ns['DETAIL_VERSION'],cases)
        with TemporaryDirectory() as d:
            folder=Path(d)
            live=folder/'Ada-detail-live.json'
            def run(limit=None):
                with contextlib.redirect_stdout(io.StringIO()):
                    ns['detail_execute'](folder,dev,settings,cases,clip,limit=limit)
            run(2)
            original=live.read_bytes()
            assert inspect_result(live)['panel']['id']==1
            assert inspect_result(folder,0)['panel']['id']==0
            run()
            complete=live.read_bytes()
            live.write_bytes(original)
            partial=inspect_result(folder,None,11)
            assert partial['snapshot']['completed']==2 and partial['checked']['completed']==len(cases)
            assert live.read_bytes()==original
            live.write_bytes(complete)
            before={p.name:p.read_bytes() for p in folder.iterdir()}
            done=inspect_result(folder,1,11)
            assert done['snapshot']==done['checked'] and done['head']==partial['head']
            assert before=={p.name:p.read_bytes() for p in folder.iterdir()}
            other=folder/'part-00000000-v1.json'
            other.write_bytes(other.read_bytes()[:-1])
            try:
                inspect_result(folder)
            except ValueError:
                pass
            else:
                raise RuntimeError('Damaged part not detected')
            outcomes.append([len(cases),len(done['panel']['counts_in_row']),len(done['panel']['counts_in_row'][0])])
    return dict(panel_wiring_columns=outcomes, stale_prefix='verified',
                full_folder='unchanged', truncated_part='rejected')


if __name__=='__main__':
    print(json.dumps(check(),indent=2))
