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
    'zero': [('verify.py --selected', None)],
    'reading-count': [*rows('wire', 'clerk_check', 'message', 'relation', 'reversal',
                            'returns', 'comparisons', 'use', 'past'), ('verify.py', None)],
    'second-question': rows('timed_comparison', 'move_one_entry', 'check_return'),
    'enquiry-history': [('verify.py --replay', None), ('check_count.py', None)],
    'habit': [
        ('trials.py', 'body.csv'),
        *[('experiment.py ' + stem, stem + '.csv')
          for stem in ('experience', 'cases', 'exchange', 'questions', 'fault')],
        ('experiment.py details', 'details.json'),
        ('revision.py', 'revision.csv'), ('reopen.py', 'reopen.csv'),
        ('timing.py', 'timing.csv'), ('timing.py --windows', 'windows.csv'),
        ('pause.py', 'pause.csv'), ('closure.py', 'closure.csv'),
        ('current.py', 'current.csv'), ('current.py --replacement', 'replacement.csv'),
        *[('memory.py ' + stem, stem + '.csv')
          for stem in ('ages', 'answers', 'bounds', 'missed')],
        ('relevance.py', 'relevance.csv'), ('relevance.py --blanks', 'blanks.csv'),
        ('next_use.py', 'next_use.csv'), ('dependence.py', 'dependence.csv'),
        ('dependence.py --example', 'dependence.json'), ('return_to_panel.py', 'returns.csv'),
        ('paired.py', 'four.csv'), ('paired.py --pair', 'pair.csv'),
        ('chain.py', 'chain.csv'), ('verify.py', 'audit.json')],
    'moving-lights': [('read_records.py', 'read_records.txt'),
                      ('check_receiver.py', 'check_receiver.txt')],
    'second-use': [('check.py', None), ('replay.py', None)],
    'connected': [('replay.py --full', None)],
    'late-reading': [('stage.py', None), ('examiner.py', 'records/results.json'),
                     ('trace_check.py', 'records/traces.json'),
                     ('independent.py', 'records/independent.txt'),
                     ('registration.py', 'records/registration.json'),
                     ('two_openings.py', None), ('check_pairs.py', 'pairs/results.json'),
                     ('item_cross.py', 'pairs/items.csv'),
                     ('check_items.py', 'pairs/items.json')],
    'illusion': [('audit_old.py', 'records/audit.json'),
                 ('binding.py', 'records/binding.json'),
                 ('lighting.py', 'records/lighting.json'),
                 ('extra.py', 'records/extra.json'),
                 ('check_binding.py', None), ('check_light.py', None)],
    'contact-survey': [('checks/one_list.py', 'records/one-list.json'),
                       ('checks/placements.py', 'records/placements.json')],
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
        if name == 'illusion':
            # The historical comparison reads only the four pinned Series 24 records.
            records = Path('connected/evidence/records')
            (directory.parent / records).mkdir(parents=True)
            for f in ('24-conditions.jsonl.gz', '24-formed.jsonl.gz',
                      '24-after.jsonl.gz', '24-supply.json'):
                shutil.copy2(STUDIES / records / f, directory.parent / records / f)
        work = directory / 'evidence'
        for command, output in JOBS[name]:
            # These studies import sibling modules by name on the temporary copy.
            flags = '-ESsB' if name in {'two-exposures', 'contact-survey'} else '-ISB'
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
