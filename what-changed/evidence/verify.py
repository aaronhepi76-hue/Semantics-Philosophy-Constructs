"""Recreate the trials, compare their records and check the main examples.
Run: python3 -ISB verify.py. Uses the standard library only.
"""
from pathlib import Path
import subprocess,sys,hashlib,json,gzip

DIR=Path(__file__).resolve().parent
REC=DIR/'records'
PARTS={'01':['clicks','use'],'02':['old_ada'],'03':['outside'],'04':['beat'],
       '05':['lasting'],'06':['assignment'],'07':['challenge'],'08':['moving'],
       '09':['access'],'10':['crosscheck','separate_run'],'11':['observation'],'12':['middle']}
BATCH={'openings':('clicks','openings_sha256'),'probes':('use','probes'),
       'interval_levels':('beat','levels'),'lasting_variations':('lasting','variations'),
       'assignment_variations':('assignment','variations'),'paths':('challenge','paths'),
       'motion':('moving','motion'),'motion_levels':('moving','motion_levels'),
       'late_views':('access','late_views'),'report_edits':('observation','edits'),
       'middle_edits':('middle','edits')}


def load(name):
    return json.loads((REC/(name+'.json')).read_text(encoding='utf-8'))


def verify_manifest():
    f=DIR.parent/'SHA256SUMS'
    if not f.exists():return
    names=set()
    for line in f.read_text(encoding='utf-8').splitlines():
        expected,name=line.split('  ',1)
        p=f.parent/name
        assert not p.is_absolute() or p.resolve().is_relative_to(f.parent)
        assert name not in names and p.is_file()
        assert hashlib.sha256(p.read_bytes()).hexdigest()==expected,name
        names.add(name)
    print('Package checksums match.',flush=True)


def checks():
    for name,(summary,field) in BATCH.items():
        digest=hashlib.sha256(gzip.decompress((REC/(name+'.jsonl.gz')).read_bytes())).hexdigest()
        assert digest==load(summary)[field+'_unpacked'],name
    for k,members in PARTS.items():
        p,=(DIR/'plans').glob(k+'-*.txt')
        h=hashlib.sha256(p.read_bytes()).hexdigest()
        for name in members:
            if name!='separate_run':
                assert load(name)['plan']==h
    assert load('moving')['correction']==hashlib.sha256(
        (DIR/'plans'/'08a-exchange-check.txt').read_bytes()).hexdigest()
    assert len(list(REC.glob('*json')))==sum(map(len,PARTS.values()))
    assert len(list(REC.glob('*jsonl.gz')))==len(BATCH)
    print('All plans and unpacked table identities match.',flush=True)


def later_checks():
    # A second check of the observations in the final examples. Use the
    # paths of the external controls and no call to the tested procedures.
    z=load('middle')
    assert len(z['cases'])==9
    for entry in z['cases']:
        u,v=entry['initial']
        def value(j):
            return ('above','equal','below')[j-1]
        def last(name):
            a,b=(u,v) if name=='back' else (v,u)
            return [[[0,2],[3,2]],[[[0,4,value(a),'again'],[3,4,value(b),'again']]]]
        a=entry['examples']['back']
        b=entry['examples']['round']
        assert [k for k in range(5) if a['views'][k]!=b['views'][k]]==[2]
        for name,row in entry['examples'].items():
            assert row['log'][4]['outputs']==last(name)
            h,t=(u,v) if name=='back' else (v,u)
            kind='again' if name=='back' else 'new'
            assert row['log'][3]['outputs'][1]==[[[0,3,value(h),kind],[3,3,value(t),kind]]]
            assert row['late']==[[x+[name=='round'] for x in last(name)[1][0]]]
        for pair in entry['changes']:
            e=pair['results']
            assert e['ordinary_fifth']==e['restored']==last(pair['separated'])
            assert e['held_fifth']==last(pair['held'])
        assert len(entry['changes'])==8
    with gzip.open(REC/'middle_edits.jsonl.gz','rt') as f:
        rows=list(map(json.loads,f))
    assert len(rows)==18
    assert sum(len(r['edited']) for r in rows)==1944
    assert sum(bool(d[-1]) for r in rows for d in r['edited'])==1890
    with gzip.open(REC/'report_edits.jsonl.gz','rt') as f:
        field=list(map(json.loads,f))
    assert len(field)==28
    for v in field:
        rr=v['arrival']
        active=sum(rr)
        j=1 if rr[1] else 0
        expected=[]
        if active:
            for total,seen in zip([15,17],v['association']):
                delta=8*active-total
                expected.append(['above' if delta>0 else 'below' if delta<0 else 'equal',
                                 'again' if seen & 2**j else 'new'])
        assert sorted(expected)==v['answer']
        assert len(v['edits'])==38
        for case in v['edits']:
            if isinstance(case['edit'],list):
                assert case['answer']==(sorted(case['edit']) if active else [])
    print('Checked the last two studies by reading the saved reports directly.',flush=True)


def main():
    if sys.version_info<(3,10) or not __debug__:
        raise SystemExit('Use Python 3.10 or later with assertions enabled.')
    verify_manifest()
    checks()
    for key,programs in PARTS.items():
        for item in programs:
            result=subprocess.run([sys.executable,'-I','-S','-B',str(DIR/(item+'.py'))],
                                  cwd=DIR,check=True,stdout=subprocess.PIPE,text=True)
            if key=='10':
                assert json.loads(result.stdout)==load(item),item
            print(key,item,'agrees',flush=True)
    later_checks()
    selection=subprocess.run([sys.executable,'-I','-S','-B',str(DIR/'examples.py')],
                              cwd=DIR,check=True,stdout=subprocess.PIPE,text=True)
    assert selection.stdout==(DIR/'Readings.txt').read_text(encoding='utf-8')
    print('Selected examples agree with Readings.txt.')
    verify_manifest()
    print('All recorded comparisons reproduced. No records were rewritten.')


if __name__=='__main__':main()
