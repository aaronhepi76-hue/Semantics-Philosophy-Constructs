"""Local one-cell playback with serial host arithmetic. No GPU or Drive."""
from host import DetailHost
from build import notebook
import tempfile
from pathlib import Path
import json
import contextlib
import io
import sys


def isolated():
    src,nb=notebook()
    cell=nb['cells'][0]
    assert len(nb['cells'])==1 and cell['cell_type']=='code'
    assert cell['source']==src.splitlines(True)
    assert Path('Ada-arrivals.py').read_text()==src
    assert json.loads(Path('Ada-arrivals.ipynb').read_text())==nb
    ns={'__name__':'standalone_check'}
    exec(compile(src,'Ada-arrivals.py','exec'),ns)
    return ns


def verify(ns,backend,clip=None,info=None,folder=None):
    level='First look'
    h,w=(24,51) if clip is None else clip.shape[1:]
    cases=ns['detail_cases'](level,w,len(clip) if clip is not None else None)
    if clip is not None:
        cases=cases[:5]
    settings=ns['detail_describe'](w,h,level,info,ns['DETAIL_VERSION'],cases)
    study=ns['detail_digest'](settings)
    with tempfile.TemporaryDirectory() as tmp:
        folder=Path(folder or tmp)
        which=folder/'Ada-arrivals-live.json'
        def go(limit=None):
            return ns['detail_execute'](folder,backend,settings,cases,clip,cap=6,limit=limit)
        def checked():
            return ns['read_detail_snapshot'](which,study,len(cases))
        def restore():
            return ns['DetailStore'](folder,study,len(cases),
                lambda p:ns['detail_validate'](p,cases,h,w),backend.device)
        p=go(3)
        assert p['status']=='paused' and checked()==p
        head=restore()
        assert [r['id'] for r in head.pieces]==[0,1,2]
        assert head.head==p['journal']['head']
        a=go()
        assert a['status']=='complete' and a['pace']['resumed_at']==3
        assert checked()==a and len(restore().pieces)==len(cases)
        assert go()==a
        # Rebuild a missing live snapshot entirely from immutable parts.
        if str(folder)==tmp:
            which.unlink()
            revised=go()
            assert checked()==revised and revised['journal']['head']==a['journal']['head']
            for key in ('latest','totals_by_movie','progress','panels_to_replay','guide'):
                assert a[key]==revised[key]
        clean=ns['DetailRun'](backend,h,w,clip,256)
        parts=restore()
        direct=[]
        for i,d in enumerate(cases):
            r=ns['detail_piece'](clean,i,d)
            assert r==parts.pieces[i]
            direct.append(r)
        return dict(coverage=a['progress'],piece_digest=ns['detail_digest'](direct))


def check():
    ns=isolated()
    device=DetailHost()
    sink=io.StringIO()
    with contextlib.redirect_stdout(sink):
        controlled=verify(ns,device)
        clip=ns['detail_random'](773).integers(0,256,(13,17,23),dtype='uint8')
        regular=verify(ns,device,clip,dict(frames=13,first=0,last=12))
    return dict(calibration=ns['detail_calibration'](device),controlled=controlled,decoded_array=regular)


if __name__=='__main__':
    if len(sys.argv)==1:
        print(json.dumps(check(),indent=2))
    else:
        ns=isolated()
        clip,info=ns['detail_decode'](str(Path(sys.argv[1]).resolve()),3,14)
        print(info)
        print(verify(ns,DetailHost(),clip,info))
