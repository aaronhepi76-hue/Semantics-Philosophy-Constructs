"""Render a single intact trace using the already published returning-use field."""
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
EVIDENCE = ROOT / 'experiments/returning-use/evidence'
OUT = ROOT / 'reports/returning-use/Inside-one-Ada.html'
sys.path.insert(0, str(EVIDENCE))
from activity import label, q, trace  # noqa: E402


def data():
    source = json.loads((EVIDENCE / 'same.json').read_text())['cases']['ordinary']
    log = trace('same', blocks=3)
    results = []
    for (cycle, step), frame in log.items():
        before, after = frame.before, frame.actual
        high, _, medium = frame.action.partition('?')
        def values(state):
            return {a+b: float(q(state, a, b)) for a, b in ('BA', 'BC', 'BS', 'AC', 'AS', 'CS')}
        if cycle and step in (2, 8):
            assert str(frame.reply('B')) == source['pulses'][str(step)+'B'][cycle-1]
        results.append(dict(cycle=cycle, step=step, high=high, medium=medium, prev=label(before),
                            active=label(after), start=values(before), end=values(after)))
    return results


if __name__ == '__main__':
    template = Path(__file__).with_name('inside_one_ada.html').read_text()
    assert template.count('@@TRACE@@') == 1
    OUT.write_text(template.replace('@@TRACE@@', json.dumps(data(), separators=(',', ':'))))
    print(OUT.relative_to(ROOT))

