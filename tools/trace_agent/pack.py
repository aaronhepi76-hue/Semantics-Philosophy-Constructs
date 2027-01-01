"""Assemble the public, offline Trace handover without reading any other project."""
import argparse
import hashlib
from io import BytesIO
import json
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED


HERE = Path(__file__).resolve().parent
ENGINE = HERE.parent / 'ada_trace'
STUDY = HERE.parents[1] / 'reports/using-a-repeat/Read.txt'
KIT = HERE / 'kit'
PREFIX = 'Trace-for-GPT/'
RULES = '0a003cdbe862e027a7101d667f6a9ee8982b9dd6ac5448601de254c55bdde07b'
MODULES = """
age-check ask-reader blanks carry challenge cli equality examples gaps occasion
orders plan readings reason recalculate refine replies review stages tables transition
""".split()
PORTABLE = """
trace.cjs trace_agent.py engine/journal.cjs
examples/clicks.txt examples/flag-copy.json examples/plan.json examples/repeat.json
examples/repeat.txt examples/roles.json examples/save_work.cjs examples/save_work.py
examples/unknowns.txt memory/Blank.json portable/__init__.py portable/engine.py
portable/journal.py portable/worksheets.py
""".split()


def read_below(root, name):
    file = root / name
    if file.resolve() != file or not file.is_file():
        raise ValueError('Expected a local project file '+name)
    return file.read_bytes()


def files():
    """Use an allowlist. No directory sweep and no external journal in the ZIP."""
    payload = {name: read_below(KIT, name) for name in PORTABLE}
    raw = read_below(ENGINE, 'edition.json')
    ed = json.loads(raw)
    if ed['logic'] != RULES:
        raise ValueError('Review the Python implementation and both saved projects against the changed rules.')
    payload['engine/edition.json'] = raw
    for module in MODULES:
        name = module+'.js'
        code = read_below(ENGINE, name)
        if module == 'cli':
            # The project command scans the local checkout on startup. The kit has no checkout.
            a = code.index(b'if(require.main===module){')
            b = code.index(b'const d=JSON.parse(fs.readFileSync', a)
            code = code[:a]+code[b:]
            if b'child_process' in code:
                raise ValueError('Review the portable command entry point.')
        if module == 'review':
            signature = b'controls,scan,previous,receipt};'
            if code.count(signature) != 1:
                raise ValueError('Check the review module exports before packaging.')
            code = code.replace(signature, b'controls,scan,previous,receipt,consequences};')
        payload['engine/'+name] = code
    for name in ['HANDOVER.md','EDITION.md','SKILL.md','memory/SOURCES.md']:
        template = read_below(KIT, name+'.in').decode()
        template = template.replace('@@COUNT@@',str(len(ed['index'])))
        template = template.replace('@@EDITION@@',ed['edition']).replace('@@SHORT@@',ed['edition'][:12])
        if '@@' in template:
            raise ValueError('Incomplete publication text in '+name)
        payload[name] = template.encode()
    book = json.loads(read_below(KIT, 'memory/Ada-comparisons.json'))
    if len(book['events']) != 23 or book['events'][10]['action'] != 'checkpoint':
        raise ValueError('Review the dates, examples and stopping points in the handover.')
    sample = dict(book, events=book['events'][:11])
    payload['memory/Ada.json'] = (json.dumps(sample,ensure_ascii=False,indent=2)+'\n').encode()
    payload['memory/Ada-comparisons.json'] = (
        json.dumps(book,ensure_ascii=False,separators=(',',':'))+'\n').encode()
    payload['memory/Study.txt'] = read_below(STUDY.parent, STUDY.name)
    payload['SHA256SUMS.txt'] = ''.join(
        hashlib.sha256(data).hexdigest()+'  '+name+'\n' for name,data in sorted(payload.items())
    ).encode()
    return payload


def bundle():
    stream = BytesIO()
    with ZipFile(stream, 'w') as archive:
        for name, data in sorted(files().items()):
            entry = ZipInfo(PREFIX+name, date_time=(2027,1,1,0,0,0))
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, data, compress_type=ZIP_DEFLATED, compresslevel=9)
    return stream.getvalue()


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--output', type=Path, help='new ZIP path')
    group.add_argument('--check', type=Path, help='compare an existing ZIP to current sources')
    args = parser.parse_args()
    if args.output:
        data = bundle()
        with args.output.open('xb') as f:
            f.write(data)
        print(args.output, len(data), hashlib.sha256(data).hexdigest())
    else:
        with ZipFile(args.check) as src:
            expected = files()
            if sorted(src.namelist()) != sorted(PREFIX+k for k in expected):
                raise SystemExit('Check the list of supplied files.')
            for name,data in expected.items():
                if src.read(PREFIX+name) != data:
                    raise SystemExit('Changed '+name)
        print('Matches all',len(expected),'entries in',args.check)
