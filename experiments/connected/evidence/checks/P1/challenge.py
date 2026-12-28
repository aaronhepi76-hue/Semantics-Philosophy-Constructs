"""P1 r1. Try eight in-memory faults against the local check.py. Read only."""
from contextlib import redirect_stdout
import gzip
import io
import json
from pathlib import Path
import runpy
import sys
from unittest.mock import patch

if not __debug__ or len(sys.argv) != 2:
    sys.exit('Use python3 -ISB challenge.py STUDY_ROOT')
root = Path(sys.argv[1])
check = str(Path(__file__).with_name('check.py'))
read_path, read_gzip = Path.read_text, gzip.open


def trial(name, key, change):
    source = key == 'one_more.py'
    path = root / key if source else root / 'records' / key
    zipped = path.suffix == '.gz'
    if zipped:
        with read_gzip(path, 'rt') as stream:
            obj = [json.loads(line) for line in stream]
    else:
        obj = path.read_text() if source else json.loads(path.read_text())
    altered = change(obj)
    if source:
        assert altered != obj
        obj = altered
    as_text = obj if source else json.dumps(obj)
    as_lines = ''.join(json.dumps(x)+'\n' for x in obj) if zipped else ''

    def local_text(p, *args, **kwargs):
        return as_text if p == path else read_path(p, *args, **kwargs)

    def local_gzip(p, *args, **kwargs):
        return io.StringIO(as_lines) if p == path else read_gzip(p, *args, **kwargs)

    with patch.object(Path, 'read_text', local_text), patch.object(gzip, 'open', local_gzip):
        try:
            with redirect_stdout(io.StringIO()):
                runpy.run_path(check)
        except (AssertionError, KeyError):
            print('Rejected', name)
        else:
            raise AssertionError('Missed ' + name)


trial('stage reading global history', 'one_more.py',
      lambda x: x.replace('    use=[', '    hidden = data\n    use=['))
trial('false sample', '27-samples.json', lambda x: x[0].__setitem__(3, 1))
trial('lost edge', '27-saved.jsonl.gz', lambda x: x[0]['saved']['filled'].pop())
trial('changed word', '27-acts.jsonl.gz', lambda x: x[0]['acts']['exact'][0][0].__setitem__(2, 'ab'))
trial('unflagged impossible branch', '27-uses.jsonl.gz', lambda x: x[2].update(exact='?'*256))
trial('B using a flag', '27-witnesses.jsonl.gz',
      lambda x: x.__setitem__(next(i for i, w in enumerate(x) if w[:4] == [0,'B',1,4]),
                              [0,'B',1,4,0,0,0,'1','!']))
trial('repeated witness', '27-witnesses.jsonl.gz', lambda x: x.__setitem__(1, x[0]))
trial('missing failures', '27-totals.json', lambda x: x[-1].update(failed_profiles={}))
print('Intact replay follows.')
runpy.run_path(check)
