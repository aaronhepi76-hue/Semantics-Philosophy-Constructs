"""Rebuild Trace on disposable source variants. No experiment is executed.

The four original challenges are in reports/breaking-trace/checks/sources.py.
Keep that replay unchanged. Here we test the revised reader and its journal.
"""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[2]
PAPER = 'papers/acting-together.md'
ARCHIVE = 'experiments/wait-placement/evidence/placement.json'
PYTHON = [sys.executable, '-ISB']


class TraceSources(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        work = tempfile.TemporaryDirectory()
        cls.addClassCleanup(work.cleanup)
        cls.root = Path(work.name)
        for name in ('tools', 'memory', 'reports', 'experiments', 'agenda', 'papers',
                     '.agents', 'machine', 'sources', 'verifier', 'glossary', 'workflow'):
            shutil.copytree(ROOT / name, cls.root / name, ignore=shutil.ignore_patterns(
                '__pycache__', '.writing', 'local', 'scratch', 'notebooks'))
        for md in ROOT.glob('*.md'):
            shutil.copyfile(md, cls.root / md.name)
        cls.paper = cls.root / PAPER
        cls.archive = cls.root / ARCHIVE
        cls.lines = cls.paper.read_text(encoding='utf-8').splitlines(keepends=True)
        cls.evidence = cls.archive.read_bytes()
        cls.log = cls.root / 'memory/trace/reviews.json'
        cls.saved = json.loads((cls.root / 'tools/ada_trace/edition.json').read_bytes())

    def setUp(self):
        self.paper.write_text(''.join(self.lines), encoding='utf-8')
        self.archive.write_bytes(self.evidence)

    def memory(self, *args):
        return subprocess.run([*PYTHON, 'tools/memory.py', *args], cwd=self.root,
                              text=True, capture_output=True)

    def inspect(self, drift=None):
        # Leave the saved edition in place. Each new variant starts with an
        # empty disposable journal and must produce its own live findings.
        self.log.write_text('[]\n', encoding='utf-8')
        data = subprocess.check_output([*PYTHON, 'tools/ada_trace/build.py'], cwd=self.root)
        edition = json.loads(data)
        for key in ('logic', 'reader'):
            self.assertEqual(edition[key], self.saved[key])
        review = json.loads(subprocess.check_output(
            ['node', 'tools/ada_trace/review.js'], input=data, cwd=self.root))
        findings = review['findings']
        run = self.memory('trace', 'scan')
        self.assertEqual(run.returncode, int(bool(findings)), run.stderr)
        self.assertNotIn('Incomplete Trace review', run.stderr)
        events = json.loads(self.log.read_bytes())
        self.assertEqual([e['finding'] for e in events], findings)
        for event in events:
            self.assertEqual((event['action'], event['source'], event['edition']),
                             ('flag', 'live', edition['edition']))
        if drift:
            # Project inventory changes are separate from comparison failures.
            status = self.memory('status')
            self.assertNotEqual(status.returncode, 0)
            self.assertIn(drift, status.stderr)
            self.assertEqual(json.loads(self.log.read_bytes()), events)
        return {c['id']: c['rows'] for c in edition['cases']}, findings

    def directions(self, rows, expected):
        cells = [r['cells']['both'] for r in rows]
        self.assertEqual([c['v'] for c in cells], expected)
        for i, cell in enumerate(cells, 15):
            self.assertEqual((cell['src'], cell['ptr'], cell['raw']),
                             (PAPER, f'L{i}', self.paper.read_text(encoding='utf-8').splitlines()[i-1]))

    def test_original(self):
        cases, findings = self.inspect()
        self.assertEqual(findings, [])
        self.directions(cases['switches'], [0, 0, 0, 1])
        self.check_waits(cases['waits'], json.loads(self.evidence), ['0', '1'])

    def replace_job(self, index, job):
        lines = self.lines.copy()
        parts = lines[14 + index].split('|')
        self.assertEqual(len(parts), 5)
        parts[3] = ' ' + job + ' '
        lines[14 + index] = '|'.join(parts)
        self.paper.write_text(''.join(lines), encoding='utf-8')

    def test_high_high(self):
        for job, last in [('The two high responses must be unequal', 1),
                          ('It is false that the two high responses must differ. They must agree.', 0)]:
            with self.subTest(job=job):
                self.replace_job(3, job)
                cases, findings = self.inspect('Review the changed bases')
                self.directions(cases['switches'], [0, 0, 0, last])
                self.assertEqual([(f['id'], f['kind']) for f in findings],
                                 [] if last else [('switches', 'disagrees')])

    def test_unrecognised_requirements(self):
        for i in range(4):
            with self.subTest(line=15 + i):
                # Even a complete recognised prefix cannot stand for the line.
                job = self.lines[14 + i].split('|')[3].strip()
                self.replace_job(i, job + ' unless a third switch intervenes')
                cases, findings = self.inspect()
                expected = [0, 0, 0, 1]
                expected[i] = None
                self.directions(cases['switches'], expected)
                self.assertEqual([(f['id'], f['kind']) for f in findings],
                                 [('switches', 'unavailable')])

    def test_retained_values(self):
        for retained in ([], [None]*4, None, ['1/5']*4):
            with self.subTest(retained=retained):
                evidence = json.loads(self.evidence)
                evidence['comparisons'][0]['sides'][1]['retained'] = retained
                self.archive.write_text(json.dumps(evidence), encoding='utf-8')
                _, findings = self.inspect()
                self.assertEqual([(f['id'], f['kind']) for f in findings],
                                 [('waits-1', 'unavailable'), ('waits-3', 'unavailable')])
                self.assertEqual([a['id'] for a in findings[0]['affected']], ['waits'])

    def test_other_order(self):
        for variant in ('exchanged','different','columns','word','name'):
            with self.subTest(variant=variant):
                evidence=json.loads(self.evidence)
                strict=evidence['comparisons'][0]
                a,b=strict['sides']
                other=evidence['other_use']
                if variant=='exchanged':
                    a['retained'],b['retained']=b['retained'],a['retained']
                elif variant=='different':
                    a['retained'].reverse()
                elif variant=='columns':
                    other['order'].reverse()
                elif variant=='word':
                    other['word'][0]='AB'
                else:
                    strict['name']='minimum'
                self.archive.write_text(json.dumps(evidence), encoding='utf-8')
                _, findings=self.inspect()
                expected=(['waits-1','waits-3'] if variant=='name' else ['waits-3'])
                self.assertEqual([f['id'] for f in findings],expected)
                kind='disagrees' if variant in ('exchanged','different') else 'unavailable'
                self.assertEqual(findings[-1]['kind'],kind)

    def check_waits(self, rows, evidence, computed):
        sides = evidence['comparisons'][0]['sides']
        self.assertEqual(len(rows), len(sides))
        for i, (row, side) in enumerate(zip(rows, sides)):
            cells = row['cells']
            intact, blocked = (side['received'][k]['b'] for k in ('AB', 'A'))
            self.assertEqual(cells['intact']['v'], intact)
            self.assertEqual(cells['blocked']['raw'], blocked)
            if len(blocked) >= 5:
                self.assertEqual(cells['blocked']['v'], blocked)
                self.assertEqual(str(int(intact[4] != blocked[4])), computed[i])
            else:
                self.assertIsNone(computed[i])
            report = side.get('b_effect')
            self.assertEqual(cells['effect']['v'], report[4] if report else None)
            self.assertEqual([cells[k]['v'] for k in ('normal', 'edit')],
                             evidence['other_use']['inputs'][i])

    def test_waits(self):
        for variant, computed in [('misattached', ['0', '0']), ('first-fifth', ['1', '1']),
                                  ('second-fifth', ['0', '0']), ('short', ['0', None]),
                                  ('missing-report', ['0', '1']), ('sixth', ['0', '1'])]:
            with self.subTest(variant=variant):
                evidence = json.loads(self.evidence)
                first, second = evidence['comparisons'][0]['sides']
                received = second['received']
                if variant == 'misattached':
                    received['A'], received['B'] = received['B'], received['A']
                elif variant == 'short':
                    received['A']['b'] = received['A']['b'][:4]
                elif variant == 'missing-report':
                    del second['b_effect']
                else:
                    record = (first if variant == 'first-fifth' else second)['received']['A']
                    k = 5 if variant == 'sixth' else 4
                    bits = record['b']
                    record['b'] = bits[:k] + str(1 - int(bits[k])) + bits[k+1:]
                self.archive.write_text(json.dumps(evidence), encoding='utf-8')
                drift = 'Study changed outside its inventory' if variant == 'misattached' else None
                cases, findings = self.inspect(drift)
                self.check_waits(cases['waits'], evidence, computed)
                if variant == 'sixth':
                    self.assertEqual(findings, [])
                    continue
                ids = {f['id'] for f in findings}
                ids.update(a['id'] for f in findings for a in f['affected'])
                self.assertTrue({'waits', 'waits-2', 'waits-3'} <= ids, ids)
                self.assertNotIn('waits-1', ids)
                self.assertTrue(all('waits' in key for key in ids), ids)
                kind = 'unavailable' if variant in ('short', 'missing-report') else 'disagrees'
                self.assertIn(kind, {f['kind'] for f in findings})
                if variant == 'misattached':
                    before = self.log.read_bytes()
                    self.archive.write_bytes(self.evidence)
                    run = self.memory('trace', 'scan')
                    self.assertEqual(run.returncode, 1, run.stderr)
                    self.assertIn('awaiting decision', run.stdout)
                    self.assertEqual(self.log.read_bytes(), before)


if __name__ == '__main__':
    unittest.main()
