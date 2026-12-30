"""A second reading of the identical 512 by 512 transitions."""
from collections import defaultdict, Counter
from hashlib import sha256
import json

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

from access import reduced
from bench import all_middle, emit, frame, label
from comparison import generate, prepared, dots, O


def main():
    s = prepared()
    base = json.loads(Path(__file__).with_name('comparison.json').read_text())['all']
    seen = {k: defaultdict(list) for k in ('state', 'ordinary', 'all_replies', 'output', 'singletons')}
    raw = sha256()
    lines = {}
    wrong = Counter()
    for p in range(512):
        mid = generate(s, p)
        late = generate(s, p, 'late')
        assert late.loads[O] == mid.loads[O]
        line = tuple(all_middle(frame(mid, q)).pulses for q in range(512))
        out = bytes(m >> O & 1 for m in line)
        small = tuple(out[1 << i] for i in range(9))
        assert all(int(not (mid.pulses >> i & 1)) == y for i, y in enumerate(small))
        raw.update(out)
        if not out[p]:
            wrong[p.bit_count()] += 1
        seen['state'][mid].append(p)
        seen['ordinary'][reduced(mid), all_middle(mid).pulses].append(p)
        seen['all_replies'][line].append(p)
        seen['output'][out].append(p)
        seen['singletons'][small].append(p)
        lines[p] = line
    assert raw.hexdigest() == base['sha256_row_major_reply_bytes']
    assert wrong == {0: 1, 5: 108}
    assert len(seen['state']) == len(seen['ordinary']) == 506
    assert sorted(seen['singletons'].values()) == sorted(seen['output'].values())
    overall = {}
    for name, groups in seen.items():
        overall[name] = {'count': len(groups), 'sizes': dict(Counter(map(len, groups.values()))),
                         'first_nonsingleton': next(([label(p) for p in group]
                                                    for group in groups.values() if len(group) > 1), [])}
    a, b = dots('124578'), dots('123457')
    different = [(q, x, y) for q, (x, y) in enumerate(zip(lines[a], lines[b])) if x != y]
    first = None
    if different:
        q, x, y = min(different, key=lambda t: (t[0].bit_count(), t[0]))
        first = [label(q), label(x, '123456789ohjl'), label(y, '123456789ohjl')]
    lost = []
    for group in seen['all_replies'].values():
        u = group[0]
        for v in group[1:]:
            if generate(s, u) != generate(s, v):
                lost.append([label(u), label(v)])
                break
    return {'classes': overall, 'repeat_failures_by_size': dict(wrong),
            'full_profile_merges_distinct_states_examples': lost[:5],
            'separations_for_124578_123457': len(different), 'first': first,
            'sha256_row_major_reply_bytes': raw.hexdigest()}


if __name__ == '__main__':
    emit(main())
