"""Black-box replay through ordinary line input, in a temporary directory.
A separation of what the examiner sends. Not a security sandbox.
"""
from pathlib import Path
import json,shutil,subprocess,sys,tempfile
from collections import Counter
from hashlib import sha256

HERE=Path(__file__).resolve().parent
RECEIVING=('wire.py','listener.py','interval.py','course.py','apart.py','circle.py',
           'later.py','prior/turning.py','prior/receiving.py')


def read(name):
    return json.loads((HERE/'records'/(name+'.json')).read_text())


def expect(p,msg,answer):
    p.stdin.write(json.dumps(msg)+'\n')
    p.stdin.flush()
    reply=p.stdout.readline()
    assert reply and json.loads(reply)==answer,(msg,answer,reply)


def open_worker(where,*args):
    return subprocess.Popen([sys.executable,'-I','-S','-B','-u',*args],
        cwd=where,stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)


def close_worker(p):
    p.stdin.close()
    assert not p.stdout.read()
    assert p.wait()==0


def sparse(entries,size):
    tape=[[0,0]]*size
    for t,x,y in entries:
        assert tape[t]==[0,0]
        tape[t]=[x,y]
    return tape


def steps(rows):
    want={}
    for t,*reading in rows:
        want.setdefault(t,[]).append(reading)
    return want


def replay(where):
    counts=Counter()
    def check(kind,shape,tape,expected):
        with open_worker(where,'wire.py',kind,shape) as p:
            for t,data in enumerate(tape):
                expect(p,data,expected.get(t,[]))
            assert all(0<=i<len(tape) for i in expected)
            close_worker(p)
        counts[kind+'_runs']+=1
        counts['samples']+=len(tape)
    c=read('clicks')
    b=read('beat')
    h=read('lasting')
    a=read('assignment')
    for shape in ('short','signed'):
        for event in list(c[shape]['named'].values())+[c[shape]['coincidence'][0]['heard']]:
            raw=sparse(event['input'],44)
            for kind in ('recent','saved','replay','mean'):
                rows=[[*r[:3],r[4] if kind=='mean' else r[3]] for r in event['reports']]
                check(kind,shape,raw,steps(rows))
        for body in b[shape]['principal'].values():
            example=body['base']
            check('rhythm',shape,sparse(example['input'],54),steps(example['interval']))
        for core in h[shape]['core'].values():
            obs=core['normal']
            check('course',shape,sparse(core['pressure'],80),steps(obs['before']+obs['after']))
        for key in ('first','second'):
            q=a[shape]['meeting'][key]
            for col,mode in enumerate(('course','strength','place'),1):
                check(mode,shape,sparse(q['pressure'],96),{r[0]:r[col] for r in q['outputs']})
    toy=read('moving')['endpoints']['examples']
    for t in toy.values():
        seq=t['observed']
        for m in ('circle','recording'):
            check(m,'pair',[u['views'] for u in seq],{i:u['reports'] for i,u in enumerate(seq)})
    late=read('access')
    for series in [*late['opposite'].values(),late['missing']['first'],late['missing']['second']]:
        for mode in ('circle','recording'):
            check(mode,'pair',series['views'],dict(enumerate(series['previous']+[series['ordinary']])))
    return counts


def replay_old(where):
    data=read('old_ada')
    rows=read('assignment')['old_worker']
    seqs=[[(q['visit'],q['steps']) for q in group['log']]
          for group in (data['examples']+data['probes'])]
    for group in rows.values():
        for variant in group.values():
            for more in variant['later']:
                seqs.append([(q['cover'],q['log']) for q in variant['path']+[more]])
    n=0
    with open_worker(where,'candidate.py','both') as p:
        for seq in seqs:
            expect(p,data['opening'],None)
            for cover,log in seq:
                msg=[cover,1]
                for line in log:
                    expect(p,msg,{k:v for k,v in line.items() if k!='reply'})
                    msg=line.get('reply')
                    n+=1
                assert log[-1]['ask'] is None
        close_worker(p)
    return dict(sessions=len(seqs),actions=n)


def main():
    if not __debug__:raise SystemExit('Keep assertions enabled.')
    with tempfile.TemporaryDirectory() as d:
        rx=Path(d)/'receiving'
        (rx/'prior').mkdir(parents=True)
        for path in RECEIVING:
            shutil.copyfile(HERE/path,rx/path)
        results=replay(rx)
        old=Path(d)/'older'
        old.mkdir()
        original=HERE/'prior/candidate.py'
        name=sha256(original.read_bytes()).hexdigest()
        assert name=='d9640936935808a3a46b8b67e322a4ae765634404804110b5275709918c1d5a9'
        shutil.copyfile(original,old/'candidate.py')
        previous=replay_old(old)
    print(json.dumps(dict(instruments=results,previous=previous,original=name),
                     sort_keys=True,indent=1))


if __name__=='__main__':main()
