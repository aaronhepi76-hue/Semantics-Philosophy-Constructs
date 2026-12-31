"""Read-only replay on a clean public Fable snapshot. Never imports an Ada."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys

HERE=Path(__file__).resolve().parent
ROOT=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else HERE.parents[2]
read=lambda name: json.loads((HERE/name).read_bytes())
reference=read('frozen.json')


def compare(command,name):
    raw=subprocess.check_output(command,cwd=HERE)
    actual=json.loads(raw)
    if actual!=read(name):
        raise SystemExit('Observed a difference from '+name+'. Inspect the output of '+str(command))
    print('Reproduced',name,flush=True)
    return actual


def run():
    if not __debug__:
        raise SystemExit('Run without -O. The checks use assertions.')
    changed=[k for k,v in reference['files'].items() if hashlib.sha256((ROOT/k).read_bytes()).hexdigest()!=v]
    if changed:
        raise SystemExit('Use the recorded snapshot. Different basis in '+', '.join(changed))
    data=json.loads((ROOT/'tools/ada_trace/edition.json').read_bytes())
    assert data['logic']==reference['logic'] and data['reader']==reference['reader']
    assert {c['id']:c['fingerprint'] for c in data['cases']}==reference['cases']
    assert data['review']==json.loads((ROOT/'memory/trace/claims.json').read_bytes())
    assert json.loads((ROOT/'memory/trace/reviews.json').read_bytes())==[], 'Use a clean copy'
    print('Matching program and inputs.',len(reference['files']),'files,',len(data['cases']),'cases.',
          'Original edition.' if data['edition']==reference['edition'] else 'Different edition, same cases.',flush=True)
    direct=compare(['node','requests.js',str(ROOT),'--check'],'results.json')
    assert direct['baseline']=={'checked':67,'flags':[]}
    independent=compare([sys.executable,'-ISB','crosscheck.py'],'crosscheck.json')
    compare([sys.executable,'-ISB','old_record.py',str(ROOT)],'old-record.json')
    sources=compare([sys.executable,'-ISB','sources.py',str(ROOT)],'source-results.json')
    assert sources['original']['recorded']==sources['negated-row']['recorded']==sources['misattached']['recorded']==[]
    assert sources['paraphrase']['recorded']==['switches']
    assert sources['misattached']['waits'][1]['differentAtFive']!=sources['misattached']['waits'][1]['effect']
    print(len(list((HERE.parent/'questions').glob('*.json'))),'reopened questions,',
          len(direct['bySignal']),'ways of delivering six inputs,',
          independent['two_state_maps_checked'],'two-state rules,',len(sources),'source conditions.')
    assert json.loads((ROOT/'memory/trace/reviews.json').read_bytes())==[]
    print('All comparisons reproduced. No Ada trial. Source variants were made only in temporary copies.')


if __name__=='__main__':
    run()
