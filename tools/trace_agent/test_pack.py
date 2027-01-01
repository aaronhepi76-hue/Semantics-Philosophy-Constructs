"""Check a new release in isolation. No uploaded archive or existing project is executed."""
from io import BytesIO
from pathlib import Path
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
import zipfile

sys.path.insert(0,str(Path(__file__).resolve().parent))
import pack

if not __debug__:
    raise SystemExit('Run this test without optimisation.')
if not shutil.which('node'):
    raise SystemExit('The portability check requires Node 18 or newer.')
with tempfile.TemporaryDirectory(prefix='fresh GPT ') as d:
    b=Path(d)/'Trace-for-GPT'
    with zipfile.ZipFile(BytesIO(pack.bundle())) as z:
        assert len(z.namelist())==len(set(z.namelist()))
        assert z.testzip() is None
        for x in z.namelist(): assert not Path(x).is_absolute() and '..' not in Path(x).parts
        z.extractall(d)
    for line in (b/'SHA256SUMS.txt').read_text().splitlines():
        stamp,f=line.split('  ',1)
        assert hashlib.sha256((b/f).read_bytes()).hexdigest()==stamp
    counter=[0]
    def go(prefix,*args,expect=0,raw=False):
        counter[0]+=1
        proc=subprocess.run(prefix+list(args),cwd=b,capture_output=True,text=True,env={'PATH':'','HOME':d,'LANG':'C.UTF-8'},timeout=25)
        assert proc.returncode==expect,(prefix,args,proc.returncode,proc.stdout[:200],proc.stderr[:240])
        return proc.stdout if raw or expect==1 else json.loads(proc.stdout)
    node=[shutil.which('node'),'trace.cjs']
    py=[sys.executable,'-ISB','trace_agent.py']
    for prefix in (py,node):
        version=go(prefix,'version')
        assert version['edition']==json.loads((pack.ENGINE/'edition.json').read_bytes())['edition']
        assert go(prefix,'self-test')['passed']
        assert go(prefix,'check','memory/Ada.json')['checks']==5
        assert go(prefix,'status','memory/Ada.json',raw=True).count('M10')>=1
        state=go(prefix,'check','memory/Ada-comparisons.json')
        assert (state['checks'],state['entries'],state['at'])==(11,21,23) and not state['flags']
        assert 'M22' in go(prefix,'status','memory/Ada-comparisons.json',raw=True)
        for mid,mode,expected in (('M13','Keep',2),('M14','Keep',6),('M16','Question',18),('M17','Question',0),('M18','Question',12),('M19','Question',0)):
            item=mid+('node' if prefix==node else 'py')+'.json'
            go(prefix,'question','memory/Ada-comparisons.json',mid,item)
            current=go(py if prefix==node else node,'run',item,mode)
            assert current['messages' if mode=='Keep' else 'conflicts']==expected
        assert json.loads((b/'memory/Ada-comparisons.json').read_bytes())==json.loads((pack.KIT/'memory/Ada-comparisons.json').read_bytes())
        assert (b/'memory/Study.txt').read_bytes()==pack.STUDY.read_bytes()
    (b/'unbound.txt').write_text((b/'examples/unknowns.txt').read_text().split('\n\n')[0])
    for args in (['demo'],['impact','memory/Ada.json','M2'],['find','memory/Ada.json','earlier'],['stamp','memory/Ada.json'],['starts','4','2','1','0'],['writes','0101','-000'],['blanks','examples/unknowns.txt','?a','?b'],['unrestricted','unbound.txt']):
        assert go(node,*args)==go(py,*args),args
    for f in ('plan','repeat'):
        for m in ('Question','Plan','Keep'):
            for action in ('run','detail'):
                args=[action,'examples/'+f+'.json',m]
                assert go(node,*args)==go(py,*args),args
    for n,(p,s) in enumerate(((node,py),(py,node))):
        prefix=str(n)
        target=prefix+'-question.json'
        go(p,'make','examples/repeat.txt','examples/roles.json',target)
        go(p,'make','examples/repeat.txt','examples/roles.json',target,expect=1)
        assert go(s,'run',target,'Keep')['messages']==3
        go(p,'question','memory/Ada.json','M2',prefix+'-copy.json')
        assert json.load((b/target).open())==json.load((b/(prefix+'-copy.json')).open())
        flagged=prefix+'-flagged.json'
        go(p,'apply','memory/Ada.json','examples/flag-copy.json',flagged)
        assert set(go(s,'check',flagged,expect=2)['flags'])=={'M2','M5','M10'}
        go(p,'apply',flagged,'examples/flag-copy.json',prefix+'wrong-version.json',expect=1)
        assert not (b/(prefix+'wrong-version.json')).exists()
        script='examples/save_work.'+('cjs' if p==node else 'py')
        go(p[:-1],script,prefix+'-proof.json',raw=True)
        assert go(s,'check',prefix+'-proof.json')['checks']==1
        edited=json.load((b/'memory/Ada.json').open())
        edited['events'][1]['item']['expected']='Unknown'
        ff=prefix+'-different.json'
        (b/ff).write_text(json.dumps(edited))
        rr=go(p,'check',ff,prefix+'-warnings.json',expect=2)
        assert rr['detected']==1 and set(rr['flags'])=={'M2','M5','M10'}
        rr=go(s,'check',prefix+'-warnings.json',expect=2)
        assert not rr['detected'] and len(rr['flags'])==3
    cli=node[:1]+['engine/cli.js']
    for args in ([],['--find','contact'],['--table','examples/repeat.txt','f3','f4'],['--plan','--open','examples/plan.json'],['--keep','--open','examples/repeat.json'],['--ages']):
        assert go(cli,*args,raw=True)
    for p in ('HANDOVER.md','SKILL.md','EDITION.md','memory/SOURCES.md'):
        import re
        for target in re.findall(r'\]\(([^)]+)\)', (b/p).read_text()):
            assert (b/p).parent.joinpath(target).is_file(),(p,target)
    assert 'moving-memory' in go(cli,'--find','moving-memory',raw=True)
    print('OK',counter[0],'CLI calls and all handover links from extracted ZIP in a path with spaces. Both interpreters run with empty PATH.')
