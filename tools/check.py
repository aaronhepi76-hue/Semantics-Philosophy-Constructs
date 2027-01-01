"""Verify study files, historical checksums and local Markdown links offline."""
import argparse
import csv
import hashlib
from html.parser import HTMLParser
import importlib.util
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
EXPERIMENTS = ROOT / 'experiments'
FIRST_SHA256 = '4d93a5ebadc38f517e0abc4f0d433e4b95e66eb88a0705460f131069289611d6'
# Frozen public distribution assembled and checked at 6d8b2df. Any other
# archive, or different bytes at the release path, remains forbidden.
AGENT_HANDOVER = ROOT / 'tools/trace_agent/releases/2027-01-01/Trace-for-GPT.zip'
AGENT_SHA256 = 'c11c98a3429fc6fa3e31f11eea8c5c9820cb153d8fe20d6094033499c63367ac'
IGNORED = {'.git', '.venv', '.pytest_cache', '__pycache__', 'local', 'scratch'}


def relative(path):
    return path.relative_to(ROOT).as_posix()


def files_below(path):
    for item in path.rglob('*'):
        parts = item.relative_to(ROOT).parts
        if IGNORED.intersection(parts) or item.name == '.DS_Store':
            continue
        if 'evidence/replay/' in relative(item):
            continue
        if item.is_symlink():
            raise ValueError('Unexpected symbolic link ' + relative(item))
        if item.is_file():
            yield item


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def study_files(folder):
    for item in sorted(files_below(folder)):
        if item != folder / 'SHA256SUMS':
            yield item


def manifest(folder):
    return ''.join(f'{digest(f)}  {f.relative_to(folder).as_posix()}\n'
                   for f in study_files(folder))


def studies():
    module = importlib.util.spec_from_file_location('replay', ROOT / 'tools' / 'replay.py')
    runner = importlib.util.module_from_spec(module)
    module.loader.exec_module(runner)
    available = {d.name for d in EXPERIMENTS.iterdir() if d.is_dir()
                 and d.name not in IGNORED}
    missing = runner.JOBS.keys() ^ available
    if missing:
        raise ValueError(f'Study directories and replay list differ: {sorted(missing)}')
    index = (EXPERIMENTS / 'README.md').read_text(encoding='utf8')
    for name in sorted(available):
        if f']({name}/README.md)' not in index:
            raise ValueError(f'Missing from experiment index: {name}')
        folder = EXPERIMENTS / name
        if not (folder / 'evidence').is_dir():
            raise ValueError(f'Missing evidence folder: {name}')
        for command, expected in runner.JOBS[name]:
            targets = [command.split()[0]] + ([expected] if expected else [])
            for filename in targets:
                p = (folder / 'evidence' / filename).resolve()
                if not p.is_relative_to(folder) or not p.is_file():
                    raise ValueError(f'Invalid replay path: {p}')
        yield folder


def first_edition():
    listing = ROOT / 'sources' / 'first-edition.sha256'
    if digest(listing) != FIRST_SHA256:
        raise ValueError('First edition inventory has changed')
    entries = listing.read_text(encoding='utf8').splitlines()
    for line in entries:
        expected, name = line.split('  ', 1)
        folder = (EXPERIMENTS / 'what-changed' if name.startswith('evidence/')
                  else ROOT / 'papers' / 'what-got-stronger')
        if digest(folder / name) != expected:
            raise ValueError('Preserved file differs: ' + name)
    print(f'Preserved {len(entries)} first-edition files and their original checksum list.')


def anchors(path):
    seen = set()
    for title in re.findall(r'^#{1,6} (.+)$', path.read_text(encoding='utf8'), re.M):
        slug = re.sub(r'[^\w -]', '', title.lower()).replace(' ', '-')
        suffix = 0
        name = slug
        while name in seen:
            suffix += 1
            name = f'{slug}-{suffix}'
        seen.add(name)
    return seen


class HtmlTargets(HTMLParser):
    """Only actual target attributes count, including section IDs in offline readers."""
    def __init__(self):
        super().__init__()
        self.targets = set()

    def handle_starttag(self, tag, attrs):
        for name, value in attrs:
            if value and (name == 'id' or (tag == 'a' and name == 'name')):
                self.targets.add(value)


def navigation(files):
    docs = {p: anchors(p) for p in files if p.suffix == '.md'}
    local = 0
    fragments = dict(docs)
    targets = set()
    for p in docs:
        body = p.read_text(encoding='utf8')
        for path in re.findall(r'\[[^]\n]*\]\(([^)\n]+)\)', body):
            url = urlsplit(path)
            if url.scheme == 'https':
                continue
            source = (p.parent / unquote(url.path)).resolve() if url.path else p
            if url.scheme or url.netloc or not source.is_relative_to(ROOT) or not source.exists():
                raise ValueError(f'Broken link in {relative(p)}: {path}')
            if url.fragment and source.suffix == '.html' and source not in fragments:
                parser = HtmlTargets()
                parser.feed(source.read_text(encoding='utf8'))
                parser.close()
                fragments[source] = parser.targets
            if url.fragment and unquote(url.fragment) not in fragments.get(source, set()):
                raise ValueError(f'Broken heading in {relative(p)}: {path}')
            targets.add(source)
            local += 1
    missing = [relative(p) for p in docs if p not in targets
               and p != ROOT / 'README.md' and 'evidence' not in p.parts]
    if missing:
        raise ValueError('Unlinked pages: ' + ', '.join(sorted(missing)))
    print(f'Checked {local} local links in {len(docs)} Markdown files.')


def editions():
    with (ROOT / 'sources' / 'editions.csv').open(encoding='utf8', newline='') as f:
        records = list(csv.DictReader(f))
    keys = set()
    for row in records:
        key = (row['project_archive_or_folder'], row['text_inside_edition'])
        if key in keys or not re.fullmatch('[0-9a-f]{64}', row['sha256']) or int(row['bytes']) < 1:
            raise ValueError(f'Invalid edition entry {key}')
        keys.add(key)
    print(f'Checked format of {len(keys)} source identities. Outside sources were not read.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--print-manifest', metavar='STUDY',
                        help='print a checksum list instead of checking the repository')
    args = parser.parse_args()
    folders = list(studies())
    if args.print_manifest is not None:
        for folder in folders:
            if folder.name == args.print_manifest:
                sys.stdout.write(manifest(folder))
                return
        parser.error('No such study in the index')
    total = 0
    for folder in folders:
        actual = manifest(folder)
        if actual.encode('utf8') != (folder / 'SHA256SUMS').read_bytes():
            raise ValueError(f'Study inventory or content changed: {folder.name}')
        total += len(actual.splitlines())
    print(f'Checked {total} files in {len(folders)} study directories.')
    first_edition()
    files = set(files_below(ROOT))
    forbidden = {'your-words.txt', 'my-interpretations.md', 'private-index.md',
                 'private-survey.json', 'ada-return.json', 'study-start.json',
                 'active-0.part.gz', 'active-1.part.gz'}
    if (AGENT_HANDOVER not in files or AGENT_HANDOVER.is_symlink()
            or digest(AGENT_HANDOVER) != AGENT_SHA256):
        raise ValueError('Missing or changed public handover: ' + relative(AGENT_HANDOVER))
    for p in files - {AGENT_HANDOVER}:
        if (p.name.lower() in forbidden or p.suffix.lower() in {'.zip', '.bundle'}
                or 'fable-notebooks' in {part.lower() for part in p.relative_to(ROOT).parts}):
            raise ValueError('Local material in public tree: ' + relative(p))
    navigation(files)
    editions()


if __name__ == '__main__':
    main()
