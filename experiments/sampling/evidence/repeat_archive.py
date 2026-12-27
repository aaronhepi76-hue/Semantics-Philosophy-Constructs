"""Optional full replay and regeneration, restricted to the previously inspected edition."""
import gzip
import json
import platform
import subprocess
import sys
import tempfile
import zipfile
from hashlib import sha256
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from original import ARCHIVE

PROGRAMS = ('first tests necessity rhythm transfer paired_test action_tests use_test '
            'empty_hand spare phase origin_test isolate protocol second source_verify '
            'witness make_reader').split()


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def invoke(cwd, *args):
    return subprocess.run([sys.executable, '-ISB', *args], cwd=cwd, check=True,
                          text=True, stdout=subprocess.PIPE).stdout


def repeat(path, root):
    if digest(path) != ARCHIVE:
        raise ValueError('This command accepts only the inspected archive edition.')
    with zipfile.ZipFile(path) as z:
        assert z.testzip() is None
        z.extractall(root)
    old, new = root/'What-did-Ada-keep', root/'new'
    stored = {f.relative_to(old): digest(f) for f in old.rglob('*') if f.is_file()}
    verify = invoke(old, 'verify.py', '--all')
    assert stored == {f.relative_to(old): digest(f) for f in old.rglob('*') if f.is_file()}
    (new/'records').mkdir(parents=True)
    for f in stored:
        if f.suffix == '.py' or f.name == 'reading.in':
            (new/f).parent.mkdir(exist_ok=True)
            (new/f).write_bytes((old/f).read_bytes())
    assert not list((new/'records').iterdir())
    for program in PROGRAMS:
        invoke(new, program + '.py', '--record')
    out = {p.relative_to(new) for p in (new/'records').iterdir()}
    assert out == {p for p in stored if p.parts[0] == 'records'}
    generated = out | {Path('Examples.txt'), Path('What-did-Ada-keep.html')}
    counts = {}
    for f in sorted(generated):
        assert (new/f).read_bytes() == (old/f).read_bytes(), f
        if f.suffix == '.gz':
            raw = gzip.decompress((new/f).read_bytes())
            assert raw == gzip.decompress((old/f).read_bytes())
            counts[f.name] = len(raw.splitlines())
    assert len(out) == 57 and len(counts) == 48 and sum(counts.values()) == 47608
    return dict(archive_sha256=ARCHIVE, python=platform.python_version(),
                supplied_check=verify.splitlines(), regenerated_records=len(out),
                other_regenerated=['Examples.txt', 'What-did-Ada-keep.html'],
                bytes_matched=True, lines=counts,
                generated_sha256={f.as_posix(): digest(new/f) for f in sorted(generated)})


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) != 2:
        sys.exit('Use python3 -ISB repeat_archive.py PATH/TO/What-did-Ada-keep.zip')
    with tempfile.TemporaryDirectory(prefix='check-ada-') as folder:
        print(json.dumps(repeat(Path(sys.argv[1]), Path(folder)), indent=2, sort_keys=True))
