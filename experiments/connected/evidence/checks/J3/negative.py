"""Run in-memory negative controls with python3 -ISB negative.py STUDY_ROOT."""
import gzip
import io
import json
from pathlib import Path
import runpy
import sys
from unittest.mock import patch

root = Path(sys.argv[1])
here = Path(__file__).resolve().parent
m = runpy.run_path(str(here / 'check_bridge.py'))
records = root / 'records'
prefix, stock, sources = m['stream16'](records)
plans = m['form21'](records, prefix, stock)
read = Path.read_text

def expect(label, fn, *args):
    try:
        fn(*args)
    except AssertionError:
        print("Rejected", label)
    else:
        raise ValueError(label)

def edit(filename, content, label, fn, *args):
    def injected(path, *other_args, **kwargs):
        return content if path.name == filename else read(path, *other_args, **kwargs)
    with patch.object(Path, 'read_text', injected):
        expect(label, m[fn], *args)

edit("route.py", (root/'history/route_v1.py').read_text(), "v1 route ancestry", "check_syntax", root)
edit("same.py", (root/'same.py').read_text().replace("lost=later(base,frame)", "lost=later(base,frame,x)"),
     "link sent to lost arm", "check_syntax", root)
row = m['read'](records, '21-boundary')
row['carried'][1][0]['gate'] = 1
edit("21-boundary.json", json.dumps(row), "gate hidden in shared alternatives", "form21", records, prefix, stock)
panel = m['read'](records, '18-uses')
panel['panel'][0]['after_early_change'][0] = 0
edit("18-uses.json", json.dumps(panel), "change on wrong delivery", "route18", records)
data = gzip.decompress((records/'16-stream.jsonl.gz').read_bytes()).decode()
with patch.object(gzip, 'open', return_value=io.StringIO(data.replace('["plain","a",0,0,0]', '["plain","a",0,1,0]'))):
    expect("changed receipt", m['stream16'], records)
result = m['read'](records, '21-results')
result['extended']['answers'][0]['lost'] = 1
edit("21-results.json", json.dumps(result), "spurious lost answer", "check_results", records, plans, sources)
