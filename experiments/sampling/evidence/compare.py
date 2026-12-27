"""Optional. Compare each common field with source.jsonl.gz, using it only for checking."""
import gzip
import json
import sys
from hashlib import sha256
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from reconstruct import histories, run
from boundaries import placements, grid, duplicate_times, changed_question
from exchanges import exchange_cases, alterations


OTHER_RECORDS = {
    'identical-bit': duplicate_times,
    'new-question': changed_question,
    'one-link': exchange_cases,
    'source-cuts': alterations,
    'source-layouts': placements,
    'source-times': grid,
}


def canonical(rows):
    return sorted(json.dumps(row, sort_keys=True, separators=(',', ':')) for row in rows)


def check(path):
    records = {}
    with gzip.open(path, 'rt', encoding='utf-8') as f:
        for row in map(json.loads, f):
            key = row['profile'], row['route'], tuple(row['readings']), tuple(row['dups']), row['value']
            assert key not in records
            records[key] = row
    assert set(records) == set(histories())
    steps = paths = reports = 0
    for key in histories():
        fresh = list(run(*key))
        archived = records[key]
        events = [s for group in archived['history'] + archived['uses'] for s in group]
        events.extend(archived['probe'] + archived['free'] + archived['job'])
        assert len(events) == 56
        for t, (new, old) in enumerate(zip(fresh, events, strict=True)):
            steps += 1
            paths += int('path' in old)
            reports += int(new['activity']['move'] is not None)
            for field, expected in old.items():
                if new[field] != expected:
                    if field == 'activity':
                        for k, v in expected.items():
                            assert new[field][k] == v, (key, t, field, k, new[field][k], v)
                    raise ValueError((key, t, field, new[field], expected))
        assert fresh[49]['terms'] == archived['terms']
        assert fresh[55]['activity']['move']['forecast'] == archived['final']
    counts = {}
    for name, generate in OTHER_RECORDS.items():
        fresh = canonical(generate())
        with gzip.open(Path(path).with_name(name + '.jsonl.gz'), 'rt') as f:
            original = canonical(map(json.loads, f))
        assert fresh == original, name
        counts[name] = len(fresh)
    print(json.dumps(dict(other_rows=counts, source_sha256=sha256(Path(path).read_bytes()).hexdigest(),
                          histories=len(records), steps=steps, reports=reports,
                          paths_checked=paths), indent=2, sort_keys=True))


if __name__ == '__main__':
    if len(sys.argv) != 2 or not __debug__:
        sys.exit('Use python3 -ISB compare.py PATH/TO/source.jsonl.gz')
    check(sys.argv[1])
