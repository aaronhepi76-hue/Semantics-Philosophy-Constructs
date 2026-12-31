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
    'ada-detail': rows('witness', 'test_journal', 'sanity'),
    'video-arrivals': rows('contacts', 'test_journal', 'paired_rows', 'check_release'),
    'shared-motion': rows('board_exam', 'beyond', 'pictures', 'grid', 'headings', 'effect', 'bypass'),
    'directions': rows('witness', 'alternate', 'source_trials', 'distance', 'paired',
                       'checks_faces', 'exchange', 'reconstruct', 'kinds', 'symmetry', 'action',
                       'remote'),
    'local-permissions': rows('projection', 'waiting', 'cause', 'reference', 'physical',
                              'controls', 'sign', 'restore', 'survey'),
    'motion-topology': rows('census', 'pictures', 'lattice', 'physical', 'interrupt',
                            'second', 'compare_groups', 'arms', 'later', 'missed',
                            'origins', 'camera', 'rival'),
    'earlier-colour': rows('census', 'comparison', 'use', 'physical_reference', 'two_replays', 'extra'),
    'return-order': rows('selection', 'coverage', 'contacts', 'fractions_check',
                            'independent', 'barrier', 'orders', 'redirect', 'later',
                            'passage_reference', 'compare_order'),
    'simultaneous-lights': rows('histories', 'cover', 'compare', 'extend', 'balance', 'forget',
                                'route_checks', 'influence', 'late', 'attainable', 'triple',
                                'keep_links', 'patterns', 'pairs', 'hold', 'imposed', 'row_effects'),
    'movement-field': rows('physical', 'around', 'cut', 'interrupt',
                           'separate', 'drive_tests', 'start', 'registration', 'history', 'circuit',
                           'without_writing', 'meeting'),
    'wait-placement': rows('physical', 'minima', 'clock', 'placement', 'exposure'),
    'joint-releases': rows('physical', 'geometry', 'local', 'all_small', 'class_controls', 'reader',
                            'families', 'alternate'),
    'field-of-view': rows('certificates', 'direct', 'enumerate_films', 'uses',
                          'distance', 'reader'),
    'open-camera': rows('crossing', 'crossing_reference', 'agree', 'rows_reference',
                         'line_reference', 'extent', 'six_reference', 'six', 'same_film',
                         'product_reference', 'product', 'reader_control'),
    'video': rows('bands', 'paths', 'literal', 'contact', 'dark', 'distribution',
                  'neighbor', 'orbit', 'joint_check', 'permissions'),
    'video-grid': rows('check_coord', 'gridcheck'),
    'reading-a-count': rows('tables', 'ceiling', 'combine', 'varying', 'seven'),
    'reading-a-use': rows('limits', 'general', 'later', 'consequence', 'independent',
                          'agreement', 'destination', 'tiny', 'all_steps'),
    'receipt-history': rows('single', 'joint', 'multisets', 'literal', 'steps'),
    'returning-use': rows('prior', 'period', 'same', 'changed', 'number',
                          'same_reference', 'changed_reference', 'number_reference',
                          'check_returns', 'companion', 'companion_reference', 'companion_check',
                          'subsets', 'subsets_reference', 'subsets_check'),
    'two-uses': rows('four', 'order', 'moving', 'further', 'many', 'smaller',
                         'defer', 'pairs', 'recipient_reference', 'postponed_reference',
                         'pairing_reference', 'reconcile'),
    'gaps': rows('uses', 'windows', 'available', 'target', 'placement',
                 'receipt_reference', 'pulse_reference', 'placement_reference', 'reconcile'),
    'memory-of-contacts': rows('ordinary', 'ordinary_reference', 'order', 'order_reference',
                               'interval', 'interval_reference', 'classes', 'reconcile'),
    'automatic-suppression': rows('destination', 'destination_reference',
                                  'perturb', 'omission_reference', 'loss_paths',
                                  'context', 'context_reference', 'crossed',
                                  'crossed_reference', 'reconcile', 'onset'),
    'sharing-and-loss': rows('loss', 'loss_reference', 'joint', 'joint_reference',
                             'cycles', 'pictures', 'exercise', 'visual_reference',
                             'continuing', 'continuing_reference', 'protection', 'protection_reference'),
    'representation': rows('access', 'access_reference', 'images', 'visual_reference',
                           'growth', 'change_reference', 'installation', 'comparison',
                           'pair_reference', 'profiles', 'outlet', 'returns', 'return_reference',
                           'protocol', 'identity_reference', 'fixed_search', 'fixed', 'fixed_reference', 'scope'),
    'sensing-reorganised': rows('run', 'reference', 'limits', 'order'),
    'four-adas': rows('periods', 'copies', 'interventions', 'fresh') + [('study_check.py', None),
                                                               ('../return/arithmetic.py', None)],
    'two-adas': rows('examine', 'histories', 'intervene', 'limits', 'rivals',
                     'cuts', 'crosscheck', 'delivery', 'schedules'),
    'anonymous-reports': rows('timing_checks', 'paired', 'flow_checks',
                              'preparations', 'connections', 'views', 'order_checks', 'order_use', 'transfer', 'readout'),
    'contact-basis': rows('necessity', 'delivery', 'circuit', 'arrivals', 'lights'),
    'audit-contrast': rows('verify'),
    'one-or-two': rows('orders', 'patterns', 'reconstruct', 'uses', 'checked', 'timing', 'wide',
                       'repairs', 'table'),
    'unpaired-pulses': [*rows('outside', 'compare', 'sweep', 'orders', 'resets', 'distinguish'),
                     ('recheck.py', 'checked.txt')],
    'count-together': [*rows('operands', 'fields', 'links', 'rings'),
                       ('verify.py', 'checked.txt')],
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
    'shared-example': [('repeat.py', 'checked.txt'), ('classes.py', 'classes.txt'),
                       ('audit_replay.py', None)],
    'one-path': [('cut.py', None), ('one_path.py', None), ('copies.py', None),
                ('reconstruct.py', 'check.txt'), ('second_act.py', None),
                ('boundaries.py', 'boundaries.txt'), ('audit_replay.py', None)],
    'after-use': [('prepare.py', None), ('follow.py', None),
                  ('counts.py', 'counts.txt'), ('order.py', 'order.txt'),
                  ('examine.py', 'examination.txt'), ('independent.py', 'independent.txt'),
                  ('qualify.py', 'qualifications.txt'), ('bridge.py', 'bridge.txt'),
                  ('audit_replay.py', None)],
    'creative-audit': [('repeat.py ../../inputs', None)],
    'enduring': rows('check_all', 'uses'),
    'later-module': rows('sets', 'every', 'worked', 'unused'),
    'one-machine': rows('local', 'service', 'tapes', 'contacts', 'signals'),
    'unlabelled': rows('records', 'damage', 'readers'),
    'operand': rows('copies', 'idle', 'vectors', 'exercise'),
    'without-a-dictionary': rows('structures', 'acting'),
    'later-contacts': rows('bounds', 'loops', 'checking', 'withdraw', 'route', 'access'),
    'private-inlets': rows('bound', 'minimum', 'checks', 'probes', 'feedback', 'movement'),
    'incomplete-inlets': rows('acts', 'arrivals', 'compare', 'blocks', 'survive', 'early'),
    'shared-reversals': rows('transfer', 'compare', 'counts', 'scale'),
    'ongoing-lines': rows('oracle', 'verify_matching', 'compare', 'links', 'distinguish', 'bursts'),
    'movement-words': rows('delivery', 'digits', 'forward'),
    'new-switch': rows('blank', 'spare', 'delay', 'verify', 'memory_cases', 'episodes', 'available'),
}


def repeat(name, verbose=False):
    with tempfile.TemporaryDirectory(prefix='fable-replay-') as sandbox:
        directory = Path(sandbox) / name
        shutil.copytree(STUDIES / name, directory)
        if name in ('unlabelled', 'operand', 'without-a-dictionary', 'later-contacts',
                    'incomplete-inlets', 'private-inlets', 'two-adas'):
            source = Path('one-machine/evidence/host.py')
            target = directory.parent / source
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(STUDIES / source, target)
        if name == 'anonymous-reports':
            # Repeat the original addressed receiver at the restricted boundary.
            source = Path('contact-basis/evidence/device.py')
            target = directory.parent / source
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(STUDIES / source, target)
        if name == 'contact-basis':
            record = Path('what-changed/evidence/records/motion.jsonl.gz')
            target = directory.parent / record
            target.parent.mkdir(parents=True)
            shutil.copy2(STUDIES / record, target)
            shutil.copy2(STUDIES.parent / 'verifier/reference_motion.py',
                         directory / 'evidence/reference_motion.py')
        if name == 'private-inlets':
            for filename in ('rail.py', 'apparatus.py', 'inlets.py', 'selection.py'):
                source = Path('incomplete-inlets/evidence') / filename
                target = directory.parent / source
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(STUDIES / source, target)
        if name == 'shared-reversals':
            for filename in ('matching.py', 'table.py'):
                source = Path('ongoing-lines/evidence') / filename
                target = directory.parent / source
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(STUDIES / source, target)
        if name in ('movement-words', 'ongoing-lines'):
            needed = ['connections.py', 'switches.py']
            if name == 'movement-words':
                needed.append('memory_cases.py')
            for filename in needed:
                source = Path('new-switch/evidence') / filename
                target = directory.parent / source
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(STUDIES / source, target)
        if name == 'video-arrivals':
            for filename in ('pixels.json', 'camera.json'):
                source = Path('ada-detail/evidence') / filename
                target = directory.parent / source
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(STUDIES / source, target)
        if name == 'later-contacts':
            for filename in ('parts.py', 'contacts.py'):
                source = Path('without-a-dictionary/evidence') / filename
                target = directory.parent / source
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(STUDIES / source, target)
        if name == 'one-or-two':
            # Pinned prior relay and contrast. The new circuit checks both identities.
            for item in ('unpaired-pulses/evidence/relay.py', 'continuity/evidence/receiving.py'):
                target = directory.parent / item
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(STUDIES / item, target)
        if name == 'unpaired-pulses':
            # Only the numerical contrast is shared with the earlier receiver.
            source = Path('continuity/evidence/receiving.py')
            target = directory.parent / source
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(STUDIES / source, target)
        if name == 'count-together':
            # The old receiver is an input, kept at its published paths.
            # operands.py checks these five source identities before import.
            files = ('circle.py', 'course.py', 'listener.py',
                     'prior/receiving.py', 'prior/turning.py')
            for item in files:
                source = Path('what-changed') / 'evidence' / item
                target = directory.parent / source
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(STUDIES / source, target)
        if name == 'creative-audit':
            # Stage only the data files named in the audit. No earlier programs run here.
            inventory = directory / 'evidence' / 'inputs.sha256'
            for row in inventory.read_text(encoding='utf8').splitlines():
                rel = Path(row.split('  ', 1)[1])
                source = STUDIES.parent / rel
                if (rel.is_absolute() or '..' in rel.parts or len(rel.parts) < 4
                        or rel.parts[0] != 'experiments' or rel.parts[2] != 'evidence'
                        or rel.suffix not in {'.csv', '.json', '.jsonl', '.gz'}
                        or not source.resolve().is_relative_to(STUDIES.resolve())):
                    raise ValueError(f'Unexpected audit input {rel}')
                target = directory.parent / 'inputs' / rel
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(source, target)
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
