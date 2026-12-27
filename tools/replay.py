"""Repeat the finite studies on disposable copies using only Python 3.11+.

The checks compare the consequences of the supplied rules. They cannot
certify the history or the intended interpretation of a rule.
"""
import argparse
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

STUDIES = Path(__file__).resolve().parents[1] / 'experiments'


def rows(*names):
    return [(name + '.py', name + '.json') for name in names]


# A missing filename means the study has a verifier of its own.
JOBS = {
    'sensor-limits': [('check.py', 'Results.json')],
    'two-exposures': [('verify.py', None), ('run.py', None)],
    'regrouping': [('replay.py', None)],
    'joint-reports': [('count.py', 'results.json'), ('crosscheck.py', None),
                      ('matching.py', 'matching.json')],
    'late-evidence': [('extension.py', 'extension.json'),
                      ('extension.py --table', 'readings.csv')],
    'occasions': [('study.py', 'observations.json'),
                  ('study.py --traces', 'traces.json'),
                  ('study.py --table', 'messages.csv'),
                  *rows('reports', 'renewal', 'shutter', 'again', 'several'),
                  ('verify.py', None)],
    'sampling': [('audit.py', 'results.json'), ('audit.py --steps', 'steps.csv'),
                 ('audit.py --controls', 'controls.csv'), ('audit.py --orders', 'orders.csv'),
                 ('states.py', 'states.json'), ('followup.py', 'followup.csv')],
    'subjects': [('observations.py --table', 'four-claims.csv'),
                 *rows('observations', 'reply', 'use', 'later', 'switch', 'shared', 'groups'),
                 ('verify.py', None)],
    'comparison-order': rows('timing'),
    'inquiry': [('verify.py --replay', None), ('selected.py', '../Selected-records.txt')],
    'durations': [('recorder_check.py', 'recorder.json'), *rows('durations')],
    'continuity': rows('first', 'equal', 'deliveries', 'finer', 'qualities',
                       'common', 'twice', 'sources', 'turn', 'ending', 'crosscheck'),
    'what-changed': [('verify.py', None)],
    'receipt-logic': [*rows('cases'), ('audit.py', 'pairs.csv'),
                      ('light_controls.py', 'light-controls.csv')],
}


def repeat(name, verbose=False):
    with tempfile.TemporaryDirectory(prefix='fable-replay-') as sandbox:
        directory = Path(sandbox) / name
        shutil.copytree(STUDIES / name, directory)
        work = directory / 'evidence'
        for command, output in JOBS[name]:
            # The two-exposures program imports sibling modules by name.
            flags = '-ESsB' if name == 'two-exposures' else '-ISB'
            run = subprocess.run([sys.executable, flags, *command.split()],
                                 cwd=work, stdout=subprocess.PIPE, check=True)
            if output:
                if run.stdout != (work / output).read_bytes():
                    raise ValueError(f'{name}/{command} differs from {output}')
            elif verbose:
                print(run.stdout.decode().strip())
        print(f'Passed  {name}', flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('study', nargs='*', help='study directory names, default all')
    parser.add_argument('--verbose', '-v', action='store_true')
    opts = parser.parse_args()
    if not __debug__ or sys.version_info < (3, 11):
        parser.error('Use Python 3.11 or newer and leave assertions on.')
    unknown = set(opts.study) - JOBS.keys()
    if unknown:
        parser.error('Unknown study. Choose from ' + ', '.join(JOBS))
    for name in opts.study or JOBS:
        repeat(name, opts.verbose)


if __name__ == '__main__':
    main()
