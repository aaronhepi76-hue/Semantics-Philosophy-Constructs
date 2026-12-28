"""M3 r1. Negative controls against temporary copies of the saved evidence."""
import gzip
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


def negative(path, field, key, replacement):
    source = original/'records'/path
    target = root/'records'/path
    if path.endswith('.gz'):
        data = [json.loads(line) for line in gzip.decompress(source.read_bytes()).splitlines()]
    else:
        data = json.loads(source.read_text())
    row = data
    for step in field:
        row = row[step]
    if row[key] == replacement:
        raise ValueError('unchanged test')
    row[key] = replacement
    if path.endswith('.gz'):
        target.write_bytes(gzip.compress(''.join(json.dumps(v,sort_keys=True,separators=(',',':'))+'\n'
                                                 for v in data).encode(),mtime=0))
    else:
        target.write_text(json.dumps(data,indent=2,sort_keys=True)+'\n')
    result = subprocess.run(test, capture_output=True, text=True)
    if result.returncode != 1 or 'ValueError:' not in result.stderr:
        raise ValueError((field,key,result.returncode,result.stderr[-200:]))
    print('Rejection confirmed', path, *field, key)
    shutil.copyfile(source,target)


original = Path(sys.argv[1])
with tempfile.TemporaryDirectory(dir=Path(__file__).parent) as work:
    root = Path(work)
    (root/'records').mkdir()
    (root/'plans').mkdir()
    for f in ('24-after.jsonl.gz','24-conditions.jsonl.gz','24-formed.jsonl.gz',
              '25-relations.jsonl.gz','25-totals.json','25-added.json'):
        shutil.copyfile(original/'records'/f,root/'records'/f)
    for f in ('26-four','27-timing','28-order'):
        for ext in ('.txt','.sha256'):
            shutil.copyfile(original/'plans'/(f+ext),root/'plans'/(f+ext))
    test = [sys.executable,'-B',str(Path(__file__).with_name('check.py')),str(root)]
    subprocess.run(test,check=True,stdout=subprocess.DEVNULL)
    print('Unaltered copies passed')
    negative('24-after.jsonl.gz',(767,'outlets','fixed'),1,0)
    negative('25-relations.jsonl.gz',(0,'possible_old'),1,[0])
    negative('25-relations.jsonl.gz',(0,'guaranteed'),0,1)
    negative('25-totals.json',('examples','(1, 2, 15, 15)','guaranteed'),0,1)
    negative('25-added.json',(6,'views',0,'compatible',0),0,1)
    subprocess.run(test,check=True,stdout=subprocess.DEVNULL)
    print('Restored copies passed')
