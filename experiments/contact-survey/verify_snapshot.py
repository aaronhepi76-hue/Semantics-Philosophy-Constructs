"""Check a local, committed survey prefix without opening the writer.

Run python3 -B verify_snapshot.py SNAPSHOT [--check-panels]. The directory
must be a static copy. Later batches and unfinished panels are out of scope.
"""
import argparse
import json
import re
import sys
import zlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'evidence' / 'checks'))
import ada_colab as ac
from check_prefix import visible


BATCH = re.compile(r'([0-9]{10})-([0-9]{10})-[0-9a-f]{64}\.json\.gz')


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read_json(path):
    require(not path.is_symlink() and path.is_file(), f'Missing or linked {path.name}')
    return json.loads(path.read_bytes())


def committed_batches(directory, limit):
    """Discover direct and grouped files. Never open a path from the summary."""
    require(not directory.is_symlink() and directory.is_dir(), 'Missing or linked batch directory')
    for path in directory.iterdir():
        if path.name.endswith('.json.gz'):
            match = BATCH.fullmatch(path.name)
            require(match, 'Malformed batch filename')
            start, end = map(int, match.groups())
            if start >= limit:
                continue
            require(start < end <= limit, f'Invalid or straddling interval at {start}')
            require(not path.is_symlink() and path.is_file(), f'Invalid batch file at {start}')
            yield start, end, path
        elif path.name.startswith('group-') and not path.name.endswith('.partial'):
            yield from committed_batches(path, limit)


def check_row(row, number, seed, check_panels):
    panel, counts = row['input'], row['counts']
    require(type(row['id']) is int and type(panel['number']) is int
            and number == row['id'] == panel['number'], f'Panel ID mismatch at {number}')
    require(all(type(v) is int and v >= 0 for v in counts.values())
            and counts['panels'] == 1 and counts['visible_panels'] in (0, 1)
            and counts['pair_disagreements'] == 0, f'Invalid counts at panel {number}')
    if check_panels:
        expected = ac.make_panel(number, seed)
        require(ac.serialize(panel) == ac.serialize(expected), f'Input mismatch at panel {number}')
        require(counts['subsets'] == 1 << expected['m'] and counts['states'] == 4 ** expected['k'],
                f'Wrong number of states or lists at panel {number}')
        require(counts['visible_panels'] == int(visible(expected)),
                f'Visibility mismatch at panel {number}')


def verify_snapshot(folder, check_panels=False):
    root = Path(folder)
    require(not root.is_symlink() and root.is_dir(), 'Missing or linked snapshot directory')
    header = read_json(root / 'study-start.json')
    report = read_json(root / 'Ada-return.json')
    seed = header['identity']['seed']
    identity = {'version': ac.VERSION, 'seed': seed}
    require(type(seed) is int and header['identity'] == identity, 'Unexpected study protocol or seed')
    require(ac.serialize(report['header']) == ac.serialize(header), 'Header mismatch')
    limit = report['progress']['next_id']
    require(type(limit) is int and limit > 0, 'Invalid committed cursor')

    progress = ac.empty_progress()
    chain, last = ac.digest(ac.serialize(header)), ''
    files = sorted(committed_batches(root / 'batches', limit))
    for start, end, path in files:
        require(start == progress['next_id'], f'Missing, duplicate or overlapping batch at {start}')
        book = ac.read_block(path)
        require(ac.serialize(book['identity']) == ac.serialize(identity), f'Wrong study at {start}')
        require(book['chain_in'] == chain and book['parent'] == last, f'Broken chain at {start}')
        rows = book['rows']
        require(isinstance(rows, list) and len(rows) == end - start, f'Wrong row count at {start}')
        for number, row in enumerate(rows, start):
            check_row(row, number, seed, check_panels)
        progress = ac.add_rows(progress, rows)
        require(ac.serialize(progress) == ac.serialize(book['progress']), f'Progress mismatch at {end}')
        chain, last = ac.roll(chain, path.name), path.name
        telemetry = book['telemetry']

    require(progress['next_id'] == limit, 'Missing committed tail')
    require(last == report['latest'] and chain == report['chain'], 'Return chain mismatch')
    require(ac.serialize(progress) == ac.serialize(report['progress']), 'Return progress mismatch')
    require(ac.serialize(telemetry) == ac.serialize(report['last_session']), 'Return session mismatch')
    counts = progress['counts']
    return dict(batches=progress['chunks'], panels=limit, subsets=counts['subsets'],
                states=counts['states'], visible_panels=counts['visible_panels'],
                inputs_and_visibility_checked=check_panels)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('snapshot', type=Path)
    parser.add_argument('--check-panels', action='store_true',
                        help='Regenerate each scheduled panel and recalculate visibility on the CPU.')
    args = parser.parse_args()
    try:
        result = verify_snapshot(args.snapshot, args.check_panels)
    except (ValueError, RuntimeError) as error:
        parser.exit(1, f'Snapshot check failed. {error}\n')
    except (OSError, EOFError, zlib.error, TypeError, KeyError, IndexError, AttributeError, RecursionError):
        parser.exit(1, 'Snapshot check failed. Missing, unreadable or malformed data.\n')
    print(json.dumps(result, sort_keys=True))


if __name__ == '__main__':
    main()
