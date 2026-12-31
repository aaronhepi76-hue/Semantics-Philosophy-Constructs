"""Rebuild only the examiner's catalogue in disposable folders.
No model runs. No change to Trace, the research copy, or its live reviews.
"""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else HERE.parents[2]
ED = json.loads((ROOT/'tools/ada_trace/edition.json').read_bytes())
PAPER = 'papers/acting-together.md'
ARCHIVE = 'experiments/wait-placement/evidence/placement.json'


def input_copy(tmp):
    for folder in ['tools','memory','reports','experiments','agenda','papers','.agents','machine',
                   'sources','verifier','glossary','workflow']:
        shutil.copytree(ROOT/folder, tmp/folder, ignore=shutil.ignore_patterns('__pycache__','.writing'))
    for md in ROOT.glob('*.md'):
        shutil.copyfile(md,tmp/md.name)
    assert json.loads((tmp/'memory/trace/reviews.json').read_bytes()) == [], 'Use the clean 75d2e59 copy'


def inspect_copy(tmp):
    # Build to stdout so the changed sources and the saved edition coexist.
    v = subprocess.check_output([sys.executable,'-ISB','tools/ada_trace/build.py'],cwd=tmp)
    d = json.loads(v)
    assert d['logic']==ED['logic'] and d['reader']==ED['reader']
    observed = json.loads(subprocess.check_output(['node','tools/ada_trace/review.js'],input=v,cwd=tmp))
    run = subprocess.run([sys.executable,'-ISB','tools/memory.py','trace','scan'],cwd=tmp,capture_output=True)
    assert run.returncode == int(bool(observed['findings'])), run.stderr
    flags = json.loads((tmp/'memory/trace/reviews.json').read_bytes())
    assert all(t['action']=='flag' for t in flags)
    recorded = [e['finding']['id'] for e in flags]
    assert recorded == [f['id'] for f in observed['findings']]
    cases={c['id']:c for c in d['cases']}
    answer = dict(checked=observed['checked'],recorded=recorded)
    status=subprocess.run([sys.executable,'-ISB','tools/memory.py','status'],cwd=tmp,capture_output=True,text=True)
    answer['projectStatus']=('source drift' if 'Review the changed bases' in status.stderr else
                             'changed study' if 'Study changed outside its inventory' in status.stderr else
                             'no drift' if status.returncode==0 else 'unexpected')
    assert answer['projectStatus']!='unexpected',status.stderr
    answer['directions']=''.join(str(r['cells']['both']['v']) for r in cases['switches']['rows'])
    rows=[]
    for r in cases['waits']['rows']:
        c=r['cells']
        line={k:c[k]['v'] for k in ['intact','blocked','effect']}
        line['differentAtFive']=str(int(line['intact'][4]!=line['blocked'][4]))
        rows.append(line)
    answer['waits']=rows
    return answer


def main():
    results={}
    for action in ['original','paraphrase','negated-row','misattached']:
        with tempfile.TemporaryDirectory() as work:
            tmp=Path(work)
            input_copy(tmp)
            if action in ['paraphrase','negated-row']:
                p=tmp/PAPER
                text=p.read_text()
                old='| High | High | The two high responses must differ |'
                assert text.count(old)==1
                job='The two high responses must be unequal' if action=='paraphrase' else (
                    'It is false that the two high responses must differ. They must agree.')
                p.write_text(text.replace(old,'| High | High | '+job+' |'))
            if action=='misattached':
                p=tmp/ARCHIVE
                evidence=json.loads(p.read_bytes())
                rec=evidence['comparisons'][0]['sides'][1]['received']
                rec['A'],rec['B']=rec['B'],rec['A']
                p.write_text(json.dumps(evidence))
            results[action]=inspect_copy(tmp)
    print(json.dumps(results,indent=2))


if __name__=='__main__':
    main()
