"""Single orders, test copies and live replies. All input to the older clerk goes through its normal interface."""
from pathlib import Path
from contextlib import contextmanager
from itertools import product
from hashlib import sha256
from subprocess import Popen,PIPE
from tempfile import TemporaryDirectory
from copy import deepcopy
import json,sys
if not __debug__:raise SystemExit('Enable assertions.')
here=Path(__file__).resolve().parent
sys.path.insert(0, str(here))
from prior_inputs import check_inputs
check_inputs()
shop=here/'earlier/shop'
assert sha256((here/'Before-one-message.txt').read_bytes()).hexdigest()=='d9635e4f5623fbd7613303c927dc2e33312126586d75412f27202abb32f7ddcb'
for file,d in [('worker.py','69c98e63997c6a4e918838576f0e25f835e5472b228a2cd80cb849e10e9b4289'),
               ('clerk.py','05f231138b9bef42b91536688eda951ab01ff5b47f3133f9f9ff96dd06dae1e3'),
               ('inquiry.py','20d4602e947d32f24d8e394a670cc110eab5848ccb56f15df01ccf9342c5fe9e')]:
    assert sha256((shop/file).read_bytes()).hexdigest()==d
ports=('s4','s9','s7')
key='k0'
m,r,w=ports
bits=(0,1)
word=lambda q:''.join(map(str,q))
maps={'keep':(0,1),'high':(1,1),'low':(0,0),'turn':(1,0)}
def initial(y,route):
    return (y,y,1-y if route=='opposite' else y)
def act(row,transform,route):
    x,y,z=row
    a=maps[transform][x]
    return (a,y,a if route=='duplicate' else z)
def supply(route='separate',transform='keep',marks=ports,op=key):
    entries=[]
    for state in product(bits,repeat=3):
        after=act(state,transform,route)
        for k in (1,2):
            entries.append([op,word(state),marks[k],after[k]])
    return dict(ports=list(marks),keys=[op],entries=entries,
                openings=[word(initial(y,route)) for y in bits])
def task(x,offer=True,claims=(0,1),marks=ports):
    return dict(first=[marks[0],x],claims=[marks[i] for i in claims],
                available=[marks[2]] if offer else [])

@contextmanager
def recipient(book,mode):
    with TemporaryDirectory() as temp,Popen([sys.executable,'-ISBu',str(shop/'worker.py')],
               cwd=temp,stdin=PIPE,stdout=PIPE,text=True,encoding='utf-8') as proc:
        def send(packet):
            proc.stdin.write(json.dumps(packet)+'\n')
            proc.stdin.flush()
        def get():
            ans=proc.stdout.readline()
            assert ans,'no reply'
            return json.loads(ans)
        send(dict(book=book,mode=mode))
        yield send,get
        proc.stdin.close()
        assert proc.wait(timeout=30)==0
def serve(io,book,transform,route,row,job):
    marks=book['ports'];send,get=io
    assert row[0]==job['first'][1] and job['first'][0]==marks[0]
    answers=[]
    send(job)
    result=get()
    while 'question' in result:
        q=result['question']
        assert q['start'] in book['openings'] and set(q['forecasts'])=={0,1}
        copy=tuple(map(int,q['start']))
        for symbol in q['keys']:
            assert symbol==book['keys'][0]
            copy=act(copy,transform,route)
        outcome=copy[marks.index(q['port'])]
        answers.append(dict(before_answer=q,reply=outcome))
        send(outcome)
        result=get()
    want=result['response']['ask']
    reply=None
    if want:
        assert want in job['available']
        reply=row[marks.index(want)]
        send(reply)
    issued=get()['issued']
    return dict(first_packet=job,tests=answers,before_spare=result,
                spare=reply,issued=issued,examiner_only=list(row))
def one(transform,row,offer=True,claims=(0,1),mode='review',route='separate',marks=ports,op=key):
    b=supply(route,transform,marks,op)
    with recipient(b,mode) as io:
        return serve(io,b,transform,route,row,task(row[0],offer,claims,marks))
def possible(t,route):
    rows=set()
    for y in bits:
        row=initial(y,route)
        while row not in rows:
            rows.add(row);row=act(row,t,route)
    return sorted(rows)
def route_test(t,route):
    b=supply(route,t)
    jobs=[]
    for row in possible(t,route):
        for offered in (False,True):
            x=one(t,row,offered,route=route)
            assert x['issued'][m]==row[0]
            if r in x['issued']:assert x['issued'][r]==row[1]
            jobs.append(x)
    return dict(book=b,orders=jobs)
def controls():
    high=(1,0,0)
    result={mode:one('turn',high,mode=mode) for mode in ['old','wide','review']}
    result['message_only']=one('turn',high,claims=(0,))
    result['original_only']=one('turn',high,claims=(1,))
    result['renamed']=one('turn',high,marks=('p','b','n'),op='t')
    result['opposite']=one('turn',(1,0,1),route='opposite')
    result['copied']=one('turn',(1,0,1),route='duplicate')
    assert result['old']['issued']=={m:1,r:1}
    assert result['review']['issued']=={m:1,r:0}
    assert result['message_only']['issued']=={m:1}
    return result
def histories():
    runs=[]
    for t,first in product(maps,bits):
        b=supply()
        with recipient(b,'review') as io:
            orders=[]
            for v in (first,first,1-first,1-first,first):
                # New orders. The current operation need not have happened.
                row=initial(v,'separate')
                orders.append(serve(io,b,t,'separate',row,task(v)))
            runs.append(dict(transform=t,initial_receipt=first,orders=orders))
    return runs
def study():
    data={t:route_test(t,'separate') for t in maps}
    assert all(x['book']==data['turn']['book'] for x in data.values())
    return dict(ordinary=data,controls=controls(),repeated=histories(),
                duplicate=route_test('turn','duplicate'),
                opposite=route_test('turn','opposite'))
if __name__=='__main__':print(json.dumps(study(),sort_keys=True,indent=2))
