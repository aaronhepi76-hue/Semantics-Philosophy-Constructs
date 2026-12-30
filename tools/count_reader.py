"""Build the reader from all 68 measured contacts of the four short histories."""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
source = ROOT / 'experiments/reading-a-count/evidence/seven.json'
stories = json.loads(source.read_text(encoding='utf-8'))['stories']
assert [(row['a'],row['r']) for row in stories] == [(0,0),(0,1),(1,0),(1,1)]
assert all(len(row['steps'])==17 for row in stories)
assert len({tuple((s['high'],s['mid']) for s in row['steps']) for row in stories})==1
template = (ROOT/'tools/count_reader.html').read_text(encoding='utf-8')
assert template.count('__READS__') == 1
text = template.replace('__READS__', json.dumps(stories,separators=(',',':')).replace('<',r'\u003c'))
(ROOT/'reports/reading-a-count/Four.html').write_text(text,encoding='utf-8')
print('Four histories. Seventeen contacts each.')
