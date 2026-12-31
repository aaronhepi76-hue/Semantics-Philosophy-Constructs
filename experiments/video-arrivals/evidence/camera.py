"""Native video replay, no online access. Supply the recorded file stated in camera.md."""
from host import DetailHost
from run_detail import *


SOURCE_SHA='c08ce210793f6b3d9b3706abc2ad1b9fbb59df1ca0a69738955a3edb177459fa'
CASES=((0,1,24),(135,1,24),(0,4,24),(0,1,0),(240,1,24),(240,4,24),(240,1,0))


def camera_case(path,case):
    first,s,half=CASES[case]
    path=Path(path).resolve()
    detail_require(hashlib.sha256(path.read_bytes()).hexdigest()==SOURCE_SHA,'Unexpected video version')
    movie,info=detail_decode(str(path),first,96)
    assert movie.shape==(96,1080,1920)
    d=next(item for item in detail_cases('First look',1920,96)
           if item['s']==s and item['half']==half)
    device=DetailHost()
    run=DetailRun(device,1080,1920,movie)
    data=detail_piece(run,0,d)
    detail_validate(data,[d],1080,1920)
    aligned={}
    for i,key in enumerate(detail_keys(True)):
        for j,label in enumerate(DETAIL_NAMES):
            a,b=(((run.flags if i<4 else run.extra)>>(7*(i%4)+j))&1)
            aligned[key+'_'+label]=[int(n) for n in np.bincount(
                (a+2*b).ravel(),minlength=4)]
            assert aligned[key+'_'+label][3]==data['aligned'][0]['both'][i][j]
            if j==0: assert not np.any(a!=b)
            if not half: assert not np.any(a!=b)
    return dict(case=case,file=SOURCE_SHA,decoded=info,spec=d,readings=data['readings'],
                rows_by_y=data['rows_by_y'], rows_sha256=hashlib.sha256(run.rows.tobytes()).hexdigest(),
                aligned=data['aligned'],post_tests=data['probed'],one_example=data['example'],
                frame_sequences=dict(recorded=[first,first+95], reversed_interior=[first+94,first+1],
                                     shuffled=[first+k for k in data['shuffle_indices']]),
                occurrence_order='neither, connected only, isolated only, both',
                changed_in=aligned)


if __name__=='__main__':
    if len(sys.argv)==2:
        doc=[camera_case(sys.argv[1],j) for j in range(len(CASES))]
    else:
        doc=camera_case(sys.argv[1],int(sys.argv[2]))
    print(json.dumps(doc,indent=2))
