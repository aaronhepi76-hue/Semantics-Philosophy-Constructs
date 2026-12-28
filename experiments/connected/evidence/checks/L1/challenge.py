"""Run the saved-record checker against five modified copies under L1."""
from pathlib import Path
import gzip
import json
import subprocess
import sys
import tempfile

here = Path(__file__).resolve().parent
study = Path(sys.argv[1]).resolve() / 'records'
mutations = [
    ('supply.json', ['stock',0], 'A'),
    ('conditions.jsonl.gz', [6,1], 3),
    ('formed.jsonl.gz', [197,'acts','switch',4,0], 'other'),
    ('after.jsonl.gz', [720,'outlets','none',7], 1),
    ('totals.json', ['changes','neither'], 191),
]
with tempfile.TemporaryDirectory(dir=here) as root:
    d = Path(root)/'records'
    d.mkdir()
    for f in [study/'16-stream.jsonl.gz', *study.glob('24-*')]:
        (d/f.name).write_bytes(f.read_bytes())
    for filename, path, replacement in mutations:
        f = d/('24-'+filename)
        saved = f.read_bytes()
        data = [json.loads(s) for s in gzip.decompress(saved).splitlines()] if f.suffix=='.gz' else json.loads(saved)
        target = data
        for key in path[:-1]:
            target = target[key]
        assert target[path[-1]] != replacement
        target[path[-1]] = replacement
        if f.suffix == '.gz':
            f.write_bytes(gzip.compress(('\n'.join(map(json.dumps,data))+'\n').encode()))
        else:
            f.write_text(json.dumps(data))
        r = subprocess.run([sys.executable, '-ISB', here/'check_four.py',root], capture_output=True, text=True)
        assert r.returncode and 'mismatch at 24-' in r.stderr, r
        print('Rejected', filename, path, r.stderr.splitlines()[-1])
        f.write_bytes(saved)
