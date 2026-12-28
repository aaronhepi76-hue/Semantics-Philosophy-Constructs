"""Check the prior inputs in this edition and optionally compare original ZIPs."""
import csv
from hashlib import file_digest, sha256
from pathlib import Path
import sys
from zipfile import ZipFile

BASE = Path(__file__).resolve().parent
INDEX_SHA256 = '24a05a4e833f483a217117d1276869f7a359790d249a921e1d8736b047c96882'


def check_inputs():
    if not __debug__:
        raise SystemExit('Enable assertions.')
    index = (BASE / 'earlier-inputs.csv').read_bytes()
    if sha256(index).hexdigest() != INDEX_SHA256:
        raise ValueError('Changed earlier-inputs.csv')
    rows = list(csv.DictReader(index.decode('utf-8').splitlines()))
    for row in rows:
        path = BASE / row['local_path']
        if sha256(path.read_bytes()).hexdigest() != row['sha256']:
            raise ValueError('Changed input ' + row['local_path'])
    return rows


def compare_archive(path, rows):
    # Identify the edition by its bytes even if the local filename has changed.
    with path.open('rb') as source:
        digest = file_digest(source, 'sha256').hexdigest()
        members = [row for row in rows if row['archive_sha256'] == digest]
        if not members:
            raise ValueError('Unrecognised archive digest for ' + path.name)
        source.seek(0)
        with ZipFile(source) as archive:
            for row in members:
                if archive.read(row['member']) != (BASE / row['local_path']).read_bytes():
                    raise ValueError('Changed archive member ' + row['member'])
    print(f"Matched {len(members)} original members of {members[0]['archive']}.")


if __name__ == '__main__':
    inputs = check_inputs()
    print(f'Checked {len(inputs)} local copies of prior inputs.')
    for name in sys.argv[1:]:
        compare_archive(Path(name), inputs)
