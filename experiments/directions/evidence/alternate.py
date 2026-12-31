"""Second placement after detecting a mistake in the north-only proposal."""
from pathlib import Path
import json
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from witness import check, drawings, inputs

if __name__ == '__main__':
    graph = next(g for g in drawings() if g.name == "north")
    shifted = graph._replace(offset=1)
    original = check(graph)
    high = check(shifted)
    assert inputs(shifted)[1] == inputs(graph)[1]
    for name in ('A', 'B'):
        assert original[name]['joint'] == high[name]['joint']
        for (x, y), (s, t) in high[name]['marks']:
            assert not (x+y) % 2 and x == s and t == y-1
    print(json.dumps(high, indent=2))
