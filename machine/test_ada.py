"""Checks of the file interface. Each call below starts a new process."""
import itertools
import json
from pathlib import Path
import subprocess
import sys
import unittest

HERE = Path(__file__).resolve().parent
READER = HERE / 'ada.py'
STUDIES = HERE.parent / 'experiments'
FILES = HERE / 'examples'
EARLIER = json.loads((STUDIES / 'private-inlets/evidence/movement.json').read_text())


def sample(name):
    return (FILES / f'{name}.txt').read_text()


def invoke(program, *args, stream=None):
    return subprocess.run([sys.executable, '-ISB', str(program), *map(str, args)], input=stream,
                          text=True, capture_output=True, timeout=30, cwd=FILES)


def log(result, label):
    return [json.loads(line.split(' ', 1)[1]) for line in result.stderr.splitlines()
            if line.startswith(label + ' ')]


def data(*rows):
    return ''.join(json.dumps(row) + '\n' for row in rows)


class Reading(unittest.TestCase):
    def successful(self, *args, **kwargs):
        r = invoke(READER, *args, **kwargs)
        self.assertEqual(r.returncode, 0, r.stderr)
        return r

    def bad(self, mode, text, reason):
        r = invoke(READER, mode, '-', stream=text)
        self.assertEqual(r.returncode, 2, r.stderr)
        self.assertIn(reason, r.stderr)
        self.assertNotIn("Traceback", r.stderr)
        self.assertFalse(r.stdout, r.stdout)


class Rail(Reading):
    def test_against_the_earlier_apparatus(self):
        for name, case, public in [('first', 'first', 'out 22\nback 12\n'),
                                   ('second', 'second', 'out 28\nback 18\n'),
                                   ('open', 'less_context', 'out held\nback held\n')]:
            with self.subTest(name=name):
                old = EARLIER[case]
                inspected = self.successful('rail', name+'.txt', '--inspect')
                quiet = self.successful('rail', '-', stream=sample(name))
                self.assertEqual((inspected.stdout, quiet.stdout, quiet.stderr), (public, public, ''))
                self.assertEqual(log(inspected, 'calculation'), old['arithmetic'])
                self.assertEqual(log(inspected, 'sent'), [old['sent']])
                self.assertEqual(log(inspected, 'possible'), [dict(
                    entries=[v for v in old['result'] if v != 'none'],
                    missing_allowed='none' in old['result'], conflict=False)])
                self.assertEqual(log(inspected, 'release'), [
                    dict({key: old['use'][when][key] for key in
                          ('phase', 'reference', 'value', 'destination', 'contact')},
                         motor_input=next(e['incoming'] for e in old['use'][when]['route']
                                          if e['part'] == 'motor' and e['incoming']))
                    for when in ('first', 'last')])
                labels = [line.split()[0] for line in inspected.stderr.splitlines()]
                self.assertEqual(labels, ['calculation'] * 6 + ['possible', 'sent', 'release', 'release'])

    def test_motor_access(self):
        a = sample('second')
        b = a.replace('0'*12+'6'+'0'*19, '0'*11+'6'+'0'*20)
        self.assertNotEqual(a, b)
        r, s = [self.successful('rail', '-', '--inspect', stream=t) for t in (a, b)]
        self.assertNotEqual(log(r, 'sent'), log(s, 'sent'))
        self.assertEqual(log(r, 'release'), log(s, 'release'))
        self.assertEqual([e['motor_input'] for e in log(s, 'release')], [['seek', '28'], ['seek', '18']])

    def test_no_common_order_required(self):
        for name in ['first', 'second']:
            readings = sample(name).splitlines()
            groups = (readings[:7], readings[7:12], readings[12:18])
            orders = [sum(p, []) for p in itertools.permutations(groups)]
            orders.append([a for t in itertools.zip_longest(*groups) for a in t if a])
            for order in orders:
                mix = '\n'.join(['# unrelated to any clock', '', *order, *readings[-3:]])
                r = self.successful('rail', '-', '--inspect', stream=mix)
                self.assertEqual(log(r, 'sent'), [EARLIER[name]['sent']])
                self.assertEqual([a['destination'] for a in log(r, 'release')],
                                 EARLIER[name]['destinations'])

    def test_same_action_different_interior(self):
        a, b = [self.successful('rail', name+'.txt', '--inspect') for name in ['open', 'conflict']]
        self.assertEqual(a.stdout, b.stdout)
        self.assertEqual(log(b, 'possible'), [dict(entries=[], missing_allowed=False, conflict=True)])
        self.assertNotEqual(log(a, 'possible'), log(b, 'possible'))
        self.assertIsNone(log(b, 'sent')[0][-1])

    def test_quiet_strips_direction_and_amount(self):
        low = 'light ' + '1' * 32 + '\n'
        case = sample('first')
        for text, public in [(low + case + '\n', 'out 22\nback 12\n'),
                             (case.replace('up', 'down'), 'out 2\nback 12\n'),
                             (case.replace('n(2)', 'n(4)', 1), 'out 24\nback 12\n')]:
            r = self.successful('rail', '-', '--inspect', stream=text)
            self.assertEqual(r.stdout, public)
            self.assertEqual(log(r, 'sent')[0][-1], 4)

    def test_no_default_and_no_labels(self):
        case = sample('first')
        one = case.splitlines(keepends=True)[0]
        for text, reason in [
            ('occasion 5\n' + case, 'line 1'), ('correct 4\n' + case, 'line 1'),
            (case.replace('n(2)', 'n(5)'), 'one numeral'),
            (case.replace('word up', 'word right'), 'unknown word'),
            (case.replace('word it', 'word now'), 'incomplete'),
            (case.replace('word it\n', ''), 'incomplete'),
            (case.replace('number n(2)\n', '', 1), 'incomplete'),
            ('word it\n'+case, 'five words'), ('number n(1)\n'+case, 'six numbers'),
            (one*2 + case, 'too many active'), ('light 0\n'+case, '32-digit'),
            ('light ' + '8'*32 + '\n' + case, '32-digit'),
            ('light ' + '3'*32 + '\n' + case, 'more than one active'),
            (case.partition('transfer')[0], 'missing transfer'),
            (case.replace('out\nback\n', ''), 'missing release out'),
            (case.replace('out\n', ''), 'expected out'),
            (case.replace('out\n', one), 'expected out'),
            (case.replace('n(2)', 'n(3)').replace('n(1)', 'n(4)'), '0 to 24'),
            (case.replace('00000000000060000000000000000000', '0'*31+'6'), 'outside the rail')
        ]:
            with self.subTest(reason=reason):
                self.bad('rail', text, reason)


class Tables(Reading):
    def test_pulse(self):
        r = self.successful('tables', 'detector.txt', '--inspect')
        self.assertEqual(json.loads(r.stdout), ['D', 'pulse', 'yes'])
        self.assertEqual([s['send'] for s in log(r, 'step')], [None, None, ['pulse', 'yes'], None])

    def test_wired_and_already_delivered(self):
        quiet = self.successful('tables', 'connected.txt')
        r = self.successful('tables', 'connected.txt', '--inspect')
        self.assertEqual(quiet.stdout, r.stdout)
        self.assertEqual(quiet.stderr, '')
        self.assertEqual(json.loads(r.stdout), ['C', 'answer', 'odd'])
        steps = log(r, 'step')
        self.assertEqual(steps[2]['to'], ['C', 'in'])
        self.assertEqual(steps[4]['incoming'], ['in', 'yes'])
        self.assertIsNone(steps[4]['send'])
        changed = sample('connected').replace('["unwire"', '["change","C","read","now"]\n["unwire"')
        r = self.successful('tables', '-', stream=changed)
        self.assertEqual(r.stdout.splitlines(), ['["C", "answer", "even"]']*2)

    def test_blocked_and_silent(self):
        text = sample('detector').splitlines()[0] + '\n' + data(
            ['step', 'D'], ['offer', 'D', 'sense', 'other'], ['step', 'D'],
            ['change', 'D', 'sense', 'low'], ['step', 'D'], ['remove', 'D'])
        r = self.successful('tables', '-', '--inspect', stream=text)
        steps = log(r, 'step')
        self.assertEqual(r.stdout, '')
        self.assertEqual(steps[:2], [{'blocked': 'D'}]*2)
        self.assertEqual(steps[2]['after'], 'armed')
        self.assertIsNone(steps[2]['send'])

    def test_both_sides_of_tape(self):
        part = dict(start='a', receive=[], tape=['a', 'b'], left=['x', 'y'], rows=[
            ['a', 'a', None, 'b', 'z', -1, None],
            ['b', 'y', None, 'c', 'q', 1, None],
            ['c', 'z', None, 'd', '', 1, None],
            ['d', 'b', None, 'e', '', 1, None],
            ['e', '', None, 'f', '', 0, ['arrived', 'end']]])
        text = data(['add', 'T', part], *([['step', 'T']]*5))
        r = self.successful('tables', '-', '--inspect', stream=text)
        self.assertEqual(json.loads(r.stdout), ['T', 'arrived', 'end'])
        self.assertEqual([s['symbol'] for s in log(r, 'step')], ['a', 'y', 'z', 'b', ''])

    def test_bad_instructions(self):
        add = json.loads(sample('detector').splitlines()[0])
        row = add[2]['rows'][0]
        for text, reason in [
            ('look up the solution', 'line 1'),
            (data(['view', 'D']), 'unknown instruction'),
            (data(['step', None]), 'nonempty string'),
            ('["add","D",{"start":"a","start":"b"}]', 'repeated field'),
            (data(add, add), 'already in use'),
            (data(add, ['offer', 'D', 'sense', 'low'], ['remove', 'D']), 'pending delivery'),
            (data(add, ['change', 'D', 'sense', 'low']), 'no pending'),
            (data(add, ['wire', 'D', 'pulse', 'X', 'input']), 'unknown process'),
            (data(['add', 'D', {**add[2], 'rows': [row, row]}]), 'duplicate condition'),
            (data(['add', 'D', {**add[2], 'receive': []}]), 'invalid read'),
            (data(['add', 'D', {**add[2], 'rows': [row[:5]+[True, None]]}]), 'invalid tape'),
            (data(['add', 'D', {**add[2], 'run': 'anything'}]), 'program needs')
        ]:
            with self.subTest(reason=reason):
                self.bad('tables', text, reason)


class Forwarding(Reading):
    def test_demonstrations(self):
        for sub, study, flags in [
            ('shutters', 'one-machine', ['--x', '1', '--inside']),
            ('switches', 'new-switch', ['--case', 'second', '--converge']),
            ('withdraw', 'later-contacts', ['--case', 'withdraw', '--remove', 'second']),
            ('comparison', 'private-inlets', ['--down']),
        ]:
            with self.subTest(study=study):
                old = invoke(STUDIES / study / 'evidence/demo.py', *flags)
                new = self.successful(sub, *flags)
                self.assertEqual(old.returncode, 0, old.stderr)
                self.assertEqual((old.stdout, old.stderr), (new.stdout, new.stderr))
                self.assertTrue(old.stdout)


if __name__ == '__main__':
    unittest.main()
