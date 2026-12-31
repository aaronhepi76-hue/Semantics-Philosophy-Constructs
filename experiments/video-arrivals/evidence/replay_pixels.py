"""Full-size host comparison. Reproduce the archive through CPU arithmetic.
python3 -B replay_pixels.py > pixels.json
Or pass individual tags such as hd-09 uhd-06 for a smaller replay."""
import sys
import json
from host import DetailHost
from run_detail import *


TAGS=[f'hd-{i:02}' for i in range(26)]+['uhd-06']


def pixel_panel(device,key):
    size,index=key.split('-')
    h,w={'hd':(1080,1920),'uhd':(2160,3840)}[size]
    cases=detail_cases('First look',w)
    index=int(index)
    d=cases[index]
    run=DetailRun(device,h,w)
    result=detail_piece(run,index,d)
    detail_validate(result,cases,h,w)
    return dict(tag=key,h=h,w=w,rows_sha256=hashlib.sha256(run.rows.tobytes()).hexdigest(),
                result=result)


if __name__=='__main__':
    device=DetailHost()
    records=[]
    for tag in sys.argv[1:] or TAGS:
        print(tag,file=sys.stderr,flush=True)
        records.append(pixel_panel(device,tag))
    print(json.dumps(records,indent=2))
