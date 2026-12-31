"""Full-size host comparison. Reproduce the archive through CPU arithmetic.
python3 -B replay_pixels.py > pixels.json
Or pass individual tags such as hd-09 uhd-06 for a smaller replay."""
import sys
import json
from host import DetailHost
from run_detail import *


TAGS=[f'hd-{i:02}' for i in range(26)]+['uhd-06']


def pixel_panel(device,key,reference=None):
    size,index=key.split('-')
    h,w={'hd':(1080,1920),'uhd':(2160,3840)}[size]
    cases=detail_cases('First look',w)
    index=int(index)
    d=cases[index]
    run=DetailRun(device,h,w)
    result=detail_piece(run,index,d)
    detail_validate(result,cases,h,w)
    # The local archive retains the original review format (7c98e63).
    # The current Colab parts also keep every other count by row and the
    # same-centre intersections. The row digest covers all 66 columns.
    result.pop('aligned')
    result.pop('rows_by_y')
    result['patterns_by_y']=base64.b64encode(zlib.compress(run.rows[:,28:45].astype('<u4').tobytes(),2)).decode('ascii')
    if reference:
        # Compare with the earlier run made before adding the post-film images.
        with np.load(reference) as earlier:
            detail_match('all row counts',run.rows[:,:46],earlier['rows'])
            y=slice(h//2-72,h//2+72)
            x=slice(w//2-160,w//2+160)
            for k,a in (('weights',run.weights[:4]),('flags',run.flags),('patterns',run.pattern),
                        ('probes',run.probes[:4]),('hist',run.hist)):
                detail_match('selected '+k,a[...,y,x],earlier[k])
    return dict(tag=key,h=h,w=w,rows_sha256=hashlib.sha256(run.rows.tobytes()).hexdigest(),
                result=result)


if __name__=='__main__':
    device=DetailHost()
    records=[]
    for tag in sys.argv[1:] or TAGS:
        print(tag,file=sys.stderr,flush=True)
        records.append(pixel_panel(device,tag))
    print(json.dumps(records,indent=2))
