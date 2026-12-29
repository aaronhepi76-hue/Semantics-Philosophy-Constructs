"""Build a portable reading kit with the assigned audit method only.

Call with an output zip outside the repository. No installed file is changed.
"""
import hashlib
from pathlib import Path, PurePosixPath
import re
import sys
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
GUIDE = ROOT / 'workflow'
SKILL = ROOT / '.agents' / 'skills' / 'hard-to-vary'
PAGES = ['START-HERE.md', 'REVIEW.md', 'WORKFLOW.md', 'STUDY.md', 'EXAMPLE.md', 'AUDIT.md']
METHOD = ['SKILL.md', 'references/checks.md', 'agents/openai.yaml']
ARCHIVE_ROOT = 'Fable-research-workflow'


def digest(data):
    return hashlib.sha256(data).hexdigest()


def contents():
    files = {}
    for name in PAGES:
        text = (GUIDE / name).read_text(encoding='utf8')
        text = text.replace('../.agents/skills/hard-to-vary/', 'hard-to-vary/')
        text = text.replace('](EDITION.md)', '](hard-to-vary/README.md)')
        files[name] = text.encode('utf8')
    files['hard-to-vary/README.md'] = (GUIDE / 'EDITION.md').read_bytes()
    for name in METHOD:
        files['hard-to-vary/' + name] = (SKILL / name).read_bytes()
    if b'Audit edition 1.1a' not in files['hard-to-vary/SKILL.md']:
        raise ValueError('Review the portable note before changing the active edition')
    if b'allow_implicit_invocation: false' not in files['hard-to-vary/agents/openai.yaml']:
        raise ValueError('The packaged audit requires explicit designation')
    for name, data in files.items():
        body = data.decode('utf8')
        for link in re.findall(r'\[[^\]\n]*\]\(([^)\n]+)\)', body):
            target = PurePosixPath(name).parent / link
            if str(target) not in files:
                raise ValueError(f'Broken portable link from {name} to {link}')
    files['SHA256SUMS'] = ''.join(
        f'{digest(files[k])}  {k}\n' for k in sorted(files)).encode('utf8')
    return files


def build(dest):
    if dest.is_relative_to(ROOT) or dest.suffix != '.zip':
        raise ValueError('Supply an output zip outside the research checkout')
    files = contents()
    with ZipFile(dest, 'x') as archive:
        for name, data in files.items():
            info = ZipInfo(ARCHIVE_ROOT + '/' + name, (2026,12,29,0,0,0))
            info.compress_type = ZIP_DEFLATED
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            archive.writestr(info, data)
    with ZipFile(dest) as archive:
        if archive.testzip() or len(archive.infolist()) != len(files):
            raise ValueError('Archive check failed')
        for name, data in files.items():
            if archive.read(ARCHIVE_ROOT + '/' + name) != data:
                raise ValueError(name)
    print(f'{dest.name} · {len(files)} files · {digest(dest.read_bytes())}')


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit('Specify a new output zip outside the repository')
    build(Path(sys.argv[1]).resolve())
