"""Run a historical calculation using just the five inputs it reads."""
from pathlib import Path
from hashlib import sha256
import json
import sys

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / 'selected'
MANIFEST = '1ef1d5f0364134a8f829534973f900e88059e8dcd57107e167e7c1de003dae36'


def run(operation):
    manifest = (SOURCE / 'SHA256SUMS').read_bytes()
    if not __debug__ or sha256(manifest).hexdigest() != MANIFEST:
        raise ValueError('Use the selected edition with assertions enabled.')
    for line in manifest.decode().splitlines():
        digest, name = line.split('  ', 1)
        if sha256((SOURCE / name).read_bytes()).hexdigest() != digest:
            raise ValueError('Changed input ' + name)
    sys.path.insert(0, str(ROOT))
    if operation == 'check':
        import check
        report = check.inspect(SOURCE)
        check.late(SOURCE, report)
        return report
    if operation == 'history':
        from history import collect
        return collect(SOURCE)
    if operation == 'reconstruct':
        from reconstruct import examine
        return examine(SOURCE)
    if operation == 'replies':
        from replies import compare
        return compare(SOURCE)
    raise ValueError('Unknown calculation')


if __name__ == '__main__':
    print(json.dumps(run(sys.argv[1]), indent=2, sort_keys=True))
