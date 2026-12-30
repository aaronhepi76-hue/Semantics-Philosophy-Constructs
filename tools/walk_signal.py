"""Build the self-contained step reader from the four confirmed examples."""
import json
from pathlib import Path

root=Path(__file__).resolve().parents[1]
examples=json.loads((root/'experiments/reading-a-use/evidence/tiny.json').read_text())
template=(root/'tools/walk_signal.html').read_text()
payload={name:examples[name] for name in ('schema','examples')}
assert len(payload['examples'])==4
assert all(len(row[k])==66 for row in payload['examples'] for k in ('intact','single'))
assert template.count('__RECORDS__')==1
data=json.dumps(payload,ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c')
page=template.replace('__RECORDS__',data)
(root/'reports/reading-a-use/Follow.html').write_text(page)
print('Four histories, two copies, 66 steps each')
