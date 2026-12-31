"""Check the saved rows and accounting, without importing any video libraries.

This neither regenerates a picture nor replays the large arrays. See the
separate full replay instructions in the study README.
"""
import base64
import hashlib
import json
import sys
import zlib
from array import array
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
from build import notebook


def load(name):
    return json.loads((HERE/(name+'.json')).read_text())


def unpack(r,p,h,w,clip):
    groups=2 if clip else 3
    raw=zlib.decompress(base64.b64decode(p['rows_by_y'],validate=True))
    size=h*66*groups
    assert len(raw)==4*size
    memory=bytearray(len(raw))
    for k in range(4):
        memory[k::4]=raw[k*size:(k+1)*size]
    assert hashlib.sha256(memory).hexdigest()==r['rows_sha256']
    words=array('I')
    words.frombytes(memory)
    if sys.byteorder=='big':
        words.byteswap()
    assert len(words)==size and max(words)<=w
    return [[words[(i*66+j)*h:(i*66+j+1)*h] for j in range(66)] for i in range(groups)]


def inspect(r,clip):
    if clip:
        k=r['case']
        h,w=r['decoded']['height'],r['decoded']['width']
        p,d=r,r['spec']
        assert r['file']=='c08ce210793f6b3d9b3706abc2ad1b9fbb59df1ca0a69738955a3edb177459fa'
        start=r['decoded']['first']
        order=r['frame_sequences']
        assert sorted(order['shuffled'])==list(range(start,start+96))
        assert order['shuffled'][::95]==order['recorded']==[start,start+95]
        assert order['reversed_interior']==[start+94,start+1]
        assert (h,w)==(1080,1920) and r['decoded']['frames']==d['ticks']==96
        count=r['post_tests']
    else:
        h,w=r['h'],r['w']
        p=r['result']
        d=p['film']
        count=p['probed']
        assert r['tag']==('hd-' if w==1920 else 'uhd-')+str(p['id']).zfill(2)
        assert (h,w) in ((1080,1920),(2160,3840))
    s=d['s']
    data=unpack(r,p,h,w,clip)
    lanes=len(data)*4
    assert count==(h-2*s)*w*lanes and len(p['readings'])==len(data)
    at=range(h//2-s,h//2+s)
    outside=tuple(y for y in range(h) if y not in at)
    for g,(rows,item) in enumerate(zip(data,p['readings'])):
        assert sum(rows[45])==0
        bins=rows[28:45]
        assert [sum(b) for b in bins]==item['patterns']
        for y in range(h):
            assert sum(b[y] for b in bins)==w
            assert bins[16][y]==(w if y<s or y>=h-s else 0)
        for j,k in enumerate((0,7,14,21,46,53)):
            required=item['totals'][j]
            assert [sum(col) for col in rows[k:k+7]]==required
            assert sum(rows[60+j])==item['same_last_changed_test'][j]
            if g:
                assert rows[k]==data[0][k]
            for y in range(h):
                light,fired,last,weight,later,probe,n=(rows[k+i][y] for i in range(7))
                assert last<=fired and n<=probe<=later<=weight<=fired
                assert max(0,n-last)<=rows[60+j][y]<=min(n,fired-last)
                rem=1 if clip or y<h//2 else 2
                a,b=((0,rem),(0,3-rem),(0,3),(1,2),(3,3-rem),(3,rem))[j]
                assert n==sum(col[y] for m,col in enumerate(bins[:16]) if (m>>a ^ m>>b)&1)
                if not d['half'] and j in ((0,1,3) if clip else (2,3)):
                    assert not weight
                if not clip and d['kind'] in ('still','alias'):
                    assert not (light or fired)
        if not clip:
            assert item['at_join']==[sum(col[y] for y in at) for col in bins]
            for j,(z,prefix) in enumerate([(0,''),(46,'minus_')]):
                vec=rows[z:z+7]
                ex=[sum(col[y] for y in outside) for col in vec]
                assert item[prefix+'exterior']==ex and ex[0]==0
                if g:
                    assert not any(ex)
                assert item['same_last_outside'][j]==sum(rows[60+4*j][y] for y in outside)
                if not g:
                    profile=[]
                    for dist in range(1,h//2+1):
                        which=[col[h//2-dist]+col[h//2+dist-1] for col in vec]
                        if any(which):
                            assert dist<=s+(d['ticks']-2)//2
                            profile.append([dist,*which])
                    assert profile==p[prefix+'profile']
    if clip:
        fields=('light','firing','last','strength','usable','next','S_then_N')
        keys=('reverse','reorder','still','reverse_vs_reorder','still_vs_reorder','still_vs_reverse')
        for j,key in enumerate(keys):
            for col,name in enumerate(fields):
                a,b,c,e=r['changed_in'][key+'_'+name]
                assert min(a,b,c,e)>=0 and a+b+c+e==h*w
                assert [b+e,c+e]==[u['totals'][j][col] for u in p['readings']]
                if name=='light' or d['half']==0:
                    assert b==c==0
    else:
        for g,aligned in enumerate(p['aligned'],1):
            for j in range(6):
                both=aligned['both'][j]+[aligned['both_same_last_changed'][j]]
                a,b=[u['totals'][j]+[u['same_last_changed_test'][j]]
                     for u in (p['readings'][0],p['readings'][g])]
                for v,x,y in zip(both,a,b):
                    assert max(0,x+y-h*w)<=v<=min(x,y)
    return data,[lanes*h*w*d['ticks'],count]


def verify():
    src,nb=notebook()
    assert (HERE/'Ada-detail.py').read_text()==src
    assert json.loads((HERE/'Ada-detail.ipynb').read_text())==nb
    assert len(nb['cells'])==1 and nb['cells'][0]['outputs']==[]
    controlled=load('pixels')
    camera=load('camera')
    assert [r['tag'] for r in controlled]==[f'hd-{i:02}' for i in range(26)]+['uhd-06']
    assert [r['case'] for r in camera]==list(range(7))
    total={'controlled':[0,0],'camera':[0,0]}
    for key,group in zip(total,(controlled,camera)):
        for r in group:
            data,add=inspect(r,key=='camera')
            for j,n in enumerate(add):
                total[key][j]+=n
            if key=='camera' and r['case']==4:
                loss=[a-b for a,b in zip(data[0][3],data[0][4])]
                assert sum(loss)==463666
                corner_rows=loss[0]+loss[-1]
                assert corner_rows==1 and sum(loss)-corner_rows==463665
    assert total=={'controlled':[50114764800,744468480],'camera':[11147673600,115722240]}
    connected=camera[4]['readings'][0]
    assert connected['totals'][0]==[1510936,785384,37390,745937,282271,251898,102812]
    assert connected['same_last_changed_test'][0]==92498
    assert camera[4]['changed_in']['reverse_S_then_N']==[1949223,97207,21565,5605]
    one=load('one_place')
    assert one['position']==[818,538] and one['scrambled']['case']==9
    assert [x['drive_N'] for x in one['scrambled']['original']]==[9,-3]
    target=controlled[9]['result']['readings'][0]
    assert target['exterior']==[0,540,0,360,360,300,60]
    assert target['same_last_outside']==[60,59]
    return dict(order=['viewing_updates','named_optical_tests'],counts=total,panels=[27,7],
                columns_per_row_per_wiring=66,non_usable_changes_in_two_edge_rows=corner_rows,
                single_cell_version=src.split("\nDETAIL_VERSION = '")[1].split("'")[0])


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled')
    print(json.dumps(verify(),indent=2))
