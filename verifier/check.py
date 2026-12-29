"""Check a finite attribution. Run with python3 -ISB verifier/check.py --help."""
import argparse
import csv
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import kernel as k
from records import READERS, Sources


def catalogue():
    items = k.parse((HERE/'claims.json').read_text(encoding='utf8'))
    k.need(type(items) is list and items, 'empty catalogue')
    claims = {}
    for item in items:
        k.need(type(item) is list and len(item) == 4, 'each catalogue item needs four entries')
        code, group, text, claim = item
        for label in (code, group, text):
            k.name(label, 'catalogue')
        k.need(code not in claims and group in READERS, f'duplicate check or unknown study at {code}')
        claims[code] = dict(study=group, statement=text, claim=claim)
    return claims


def evaluate(record, claim, minimal=False, marks=False):
    result = k.check(record, claim)
    if minimal:
        result['minimal'] = k.minimal_views(record, claim)
    if marks:
        result['supplement'] = k.exact_marks(record, claim)
    return result


def bundled(claims, codes, minimal=False, marks=False):
    """Cache source bytes only for this invocation. Use the same checker as for new cases."""
    s, records, results = Sources(), {}, {}
    for code in codes:
        k.need(code in claims, f'unknown check {code!r}. Try --list')
        item = claims[code]
        study = item['study']
        if study not in records:
            records[study] = READERS[study](s)
        answer = evaluate(records[study], item['claim'], minimal, marks)
        results[code] = dict(study=study, statement=item['statement'], **answer)
    return results


def emit(value):
    print(json.dumps(value, ensure_ascii=True, indent=2, allow_nan=False))


def detail(r):
    op = r['claim']['op']
    if op == 'possible':
        line = f"{r['conflicting']} of {r['groups']} distinct views have incompatible answers."
        if r['constant_possible']:
            line += " One constant answer would already suffice."
        elif not r['shared_views']:
            line += " Each view occurs only once."
        return line
    if op == 'separate':
        return (f"{r['extra']} extra pairings in {r['affected']} of {r['groups']} groups. "
                f"{r['original']} original pairings.")
    if op == 'matches':
        return f"{r['different']} of {r['rows']} values disagree."
    return (f"{r['matching']} of {r['rows']} cases match. "
            f"{r['different']} disagree. {r['unrecorded']} lack a record.")


LABELS = {'counterexample': 'Counterexample', 'holds_on_rows': 'Holds on these rows',
          'undetermined': 'Insufficient record'}


def present(results, one):
    if one:
        short, r = next(iter(results.items()))
        print(short, '\u00b7', LABELS[r['finding']])
        if 'statement' in r:
            print(r['statement'])
        print('Recipient   ', r['recipient'])
        print('When        ', r['cut'])
        print('Scope       ', r['scope'])
        print('Claim       ', json.dumps(r['claim'], ensure_ascii=True))
        print(detail(r))
        if 'minimal' in r:
            print('All inclusion-minimal sets of the offered fields', json.dumps(r['minimal']))
        if 'supplement' in r:
            m = r['supplement']
            print("Supplement alphabet needed with a fully informed recorder", m['width'])
            print("One widest group, with a working example of the assignment")
            emit(m)
        for key, title in [('witness', 'Case against the claim'), ('not_recorded', 'Missing record'),
                           ('example', 'One recorded example')]:
            if key in r:
                print('\n' + title)
                emit(r[key])
        return
    for code, r in results.items():
        print(f"{code:<22} {LABELS[r['finding']]:<21} {detail(r)}")
    print()
    print('This survey includes deliberately false claims. Use a check name to inspect its evidence.')
    print('Agreement on these rows does not establish the operation a recipient performed.')


def run(args):
    arg = argparse.ArgumentParser(description='Test claims against explicit, finite records.',
                                  allow_abbrev=False)
    mode = arg.add_mutually_exclusive_group()
    mode.add_argument('code', nargs='?', help='one named check, or omit for a survey')
    mode.add_argument('--list', action='store_true', help='show checks with their precise claims')
    mode.add_argument('--file', metavar='PATH', help='new JSON record and claim, or - to read standard input')
    mode.add_argument('--export', metavar='CODE', help='print one named check as editable JSON input')
    mode.add_argument('--on', metavar='STUDY', help='use another claim on a named study, with --claim')
    arg.add_argument('--claim', metavar='JSON', help='one claim for --on')
    arg.add_argument('--minimal', action='store_true',
                     help='enumerate minimal subsets for one possible-answer claim, at most ten fields')
    arg.add_argument('--marks', action='store_true',
                     help='minimum supplementary alphabet for one exact possible-answer claim')
    arg.add_argument('--json', action='store_true', help='show full machine-readable results')
    arg.add_argument('--strict', action='store_true',
                     help='extend the single-check failure codes to the survey')
    a = arg.parse_args(args)
    k.need((a.on is None) == (a.claim is None), 'use --on and --claim together')
    one = any(x is not None for x in (a.code, a.file, a.on))
    k.need(one or not (a.minimal or a.marks), '--minimal and --marks require one check')
    if a.file is not None:
        payload = sys.stdin.buffer.read() if a.file == '-' else Path(a.file).read_bytes()
        doc = k.parse(payload.decode('utf8'))
        k.fields(doc, ['record', 'claim'], where='input')
        results = {'custom': evaluate(doc['record'], doc['claim'], a.minimal, a.marks)}
    elif a.on is not None:
        k.need(a.on in READERS, f'unknown study {a.on!r}. Try --list')
        results = {'custom': dict(study=a.on, **evaluate(READERS[a.on](Sources()),
                                                        k.parse(a.claim), a.minimal, a.marks))}
    else:
        claims = catalogue()
        if a.list:
            if a.json:
                emit(claims)
            else:
                print(f"{'Name':<22} {'Study':<12} Claim in every case")
                for code, r in claims.items():
                    print(f"{code:<22} {r['study']:<12} {r['statement']}")
            return 0
        if a.export is not None:
            k.need(a.export in claims, 'use --list to choose a check')
            item = claims[a.export]
            data = READERS[item['study']](Sources())
            k.check(data, item['claim'])
            emit(dict(record=data, claim=item['claim']))
            return 0
        results = bundled(claims, [a.code] if one else claims, a.minimal, a.marks)
    if a.json:
        emit(results)
    else:
        present(results, one)
    states = {r['finding'] for r in results.values()}
    if 'undetermined' in states:
        return 2
    return int((one or a.strict) and 'counterexample' in states)


if __name__ == '__main__':
    try:
        sys.exit(run(sys.argv[1:]))
    except (ValueError, OSError, KeyError, IndexError, TypeError, RecursionError, csv.Error) as e:
        if isinstance(e, BrokenPipeError):
            sys.exit(2)
        print('Cannot check this input.', ascii(str(e)), file=sys.stderr)
        sys.exit(2)
