"""Check the handover against a disposable reader. No Ada trials."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

ROOT = Path(__file__).resolve().parents[1]


class TraceReview(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        temp = TemporaryDirectory()
        cls.addClassCleanup(temp.cleanup)
        cls.root = Path(temp.name)
        cls.dist = cls.root / 'tools/ada_trace'
        cls.folder = cls.root / 'memory/trace'
        for sub in ('tools', 'memory'):
            shutil.copytree(ROOT / sub, cls.root / sub, ignore=shutil.ignore_patterns('__pycache__', '.writing'))
        for name in ('experiments', 'papers', 'reports', 'agenda', 'sources', '.agents', 'machine', 'verifier', 'workflow', 'glossary'):
            # Only the archived records are used. Copy them so no test can
            # change even the bundled reader in the project under study.
            shutil.copytree(ROOT / name, cls.root / name, ignore=shutil.ignore_patterns('__pycache__'))
        for p in ROOT.glob('*.md'):
            shutil.copy(p, cls.root / p.name)
        cls.source = cls.dist / 'review.js'
        cls.original = cls.source.read_text()
        cls.catalogue = cls.dist / 'edition.json'
        cls.copy = cls.catalogue.read_bytes()

    def setUp(self):
        self.source.write_text(self.original)
        self.catalogue.write_bytes(self.copy)
        self.log = self.folder / 'reviews.json'
        self.log.write_text('[]\n')
        self.notice = self.root / 'notice.json'

    def call(self, *cmd, success=True, data=None):
        p = subprocess.run(cmd, cwd=self.root, input=data, capture_output=True)
        self.assertEqual(p.returncode == 0, success, (cmd, p.stdout.decode()[-1000:], p.stderr.decode()[-1000:]))
        return p.stdout.decode(), p.stderr.decode()

    def memory(self, *args, **kw):
        return self.call(sys.executable, '-ISB', 'tools/memory.py', *args, **kw)

    def read(self):
        return json.loads(self.log.read_bytes())

    def fail_age(self):
        # Recreate the earlier rule, selecting the first change of the slot
        # at the given step without checking the requested age.
        broken = self.original.replace('&&t.k+1===age', '')
        self.assertNotEqual(broken, self.original)
        self.source.write_text(broken)

    def test_expected_collisions_and_private_questions(self):
        stdout, _ = self.memory('trace', 'scan')
        self.assertIn('68 registered claims · 0 open reviews', stdout)
        self.assertEqual(self.read(), [])
        command = ('node', 'tools/ada_trace/cli.js', 'partners')
        value, error = self.call(*command)
        self.assertFalse(error)
        self.assertIn('conflict', value)
        saved, _ = self.call('node', '-e', """
const t=require('./tools/ada_trace/reason'),d=require('./tools/ada_trace/edition.json'),c=d.cases[0];
console.log(JSON.stringify(t.save(c,{...t.blank(c),skip:[1]},d.logic,'my private text')));
""")
        self.notice.write_text(saved)
        self.call('node', 'tools/ada_trace/cli.js', '--open', str(self.notice))
        self.assertEqual(self.read(), [])
        self.assertNotIn('my private text', (self.folder / 'README.md').read_text())

    def test_retrieval_regression_survives_repair_and_recurrence(self):
        self.fail_age()
        old_head = (self.root / 'memory/reviewed.json').read_bytes()
        result, warning = self.call('node', 'tools/ada_trace/cli.js', 'partners', success=False)
        self.assertIn('subject', json.loads(result))
        self.assertIn('line-choice', warning)
        [event] = self.read()
        f = event['finding']
        self.assertEqual(f['id'], 'line-choice')
        self.assertEqual([v['id'] for v in f['affected']], ['reader-repair','guide-evidence'])
        self.assertEqual(len(f['details']), 3)
        self.assertIn('step 23 · slot 4 · expected age 5 (3780 → 4450), got age 4 (1727 → 4456)', f['details'][0])
        self.assertNotIn('reply-count', warning)
        self.assertNotIn('line-table', warning)
        self.assertNotIn('network-example', warning)
        self.memory('trace', 'scan', success=False)
        self.memory('trace', 'close', event['issue'], '--reason', 'Too early', success=False)
        self.assertEqual(self.read(), [event])
        self.source.write_text(self.original)
        out, err = self.call('node', 'tools/ada_trace/cli.js', 'partners', success=False)
        self.assertIn('awaiting decision', err)
        self.memory('trace', 'close', event['issue'], '--reason', 'Restored age and checked all fifteen selections.')
        self.assertEqual(len(self.read()), 2)
        self.assertIn('Open reviews (0)', (self.folder / 'README.md').read_text())
        self.fail_age()
        self.memory('trace', 'scan', success=False)
        self.assertEqual(self.read()[-1]['issue'], 'TR-0003')
        self.assertEqual(old_head, (self.root / 'memory/reviewed.json').read_bytes())

    def test_record_change_travels_only_down_the_declared_paths(self):
        d = json.loads(self.copy)
        c = next(c for c in d['cases'] if c['id'] == 'partners')
        c['rows'][1]['cells']['act']['v'] = c['rows'][0]['cells']['act']['v']
        self.catalogue.write_text(json.dumps(d))
        self.memory('trace', 'scan', success=False)
        flags = {e['finding']['id']:e['finding'] for e in self.read()}
        self.assertEqual(set(flags), {'partners-3','partners'})
        self.assertEqual(flags['partners-3']['affected'][-1]['path'],
                         ['partners-3','partners','connected-example','network-example'])
        self.assertEqual(flags['partners']['actual'], 'constant')
        self.assertNotIn('return-1', self.log.read_text())

    def test_changed_scope_is_unavailable(self):
        d = json.loads(self.copy)
        d['cases'][0]['view'] = ['old']
        self.catalogue.write_text(json.dumps(d))
        self.memory('trace', 'scan', success=False)
        [f] = self.read()
        self.assertEqual(f['finding']['kind'], 'unavailable')
        self.assertIn('question changed', f['finding']['actual'])

    def test_notice_verified_locally(self):
        d = json.loads(self.copy)
        notice = dict(format='trace-notice-1', edition=d['edition'], flags=[])
        self.notice.write_text(json.dumps(notice))
        self.memory('trace', 'import', str(self.notice))
        for bad in (dict(edition='old'), dict(note='my private text'), dict(flags=['partners'])):
            self.notice.write_text(json.dumps({**notice, **bad}))
            self.memory('trace', 'import', str(self.notice), success=False)
        self.assertEqual(self.read(), [])

    def test_status_carries_the_warning_through_a_repair(self):
        self.fail_age()
        # Status also reports source drift while the disposable code is
        # deliberately wrong. The warning must be saved before that guard.
        def status():
            p = subprocess.run([sys.executable, '-ISB', 'tools/memory.py', 'status'],
                               cwd=self.root, capture_output=True, text=True)
            if p.returncode:
                self.assertIn('Review the changed bases', p.stderr)
            return p.stdout.split('Recorded checkpoint')[0]
        out = status()
        self.assertIn('line-choice', out)
        self.assertIn('guide-evidence', out)
        self.source.write_text(self.original)
        out = status()
        self.assertIn('awaiting decision', out)
        self.assertNotIn('reply-count', out)

    def test_verified_positive_notice(self):
        self.fail_age()
        src, _ = self.call(sys.executable, '-ISB', 'tools/ada_trace/build.py')
        notice = dict(format='trace-notice-1',edition=json.loads(src)['edition'],flags=['line-choice'])
        self.notice.write_text(json.dumps(notice))
        out, err = self.memory('trace', 'import', str(self.notice), success=False)
        self.assertIn('line-choice', out)
        self.assertNotIn('Stale or altered notice', err)
        self.assertEqual(len(self.read()), 1)

    def test_preserve_finding_before_second_scan_fails(self):
        self.fail_age()
        self.catalogue.write_bytes(b'{')
        msg, err = self.memory('trace', 'scan', success=False)
        self.assertIn('Incomplete Trace review', err)
        self.assertIn('line-choice', msg)
        [e] = self.read()
        self.assertEqual(e['source'], 'live')
        self.source.write_text(self.original)
        self.memory('trace', 'close', e['issue'], '--reason', 'Premature closure', success=False)
        self.assertEqual(self.read(), [e])

    def test_saved_warning_survives_missing_source(self):
        d = json.loads(self.copy)
        d['cases'][0]['rows'][1]['cells']['act'].pop('v')
        d['edition'] = '1'*64
        self.catalogue.write_text(json.dumps(d))
        bad = self.root / 'experiments/two-adas/evidence/histories.json'
        original = bad.read_bytes()
        try:
            bad.write_bytes(b'{')
            self.memory('trace', 'scan', success=False)
        finally:
            bad.write_bytes(original)
        self.assertEqual({e['finding']['id'] for e in self.read()}, {'partners','partners-3'})
        for event in self.read():
            self.assertEqual(event['source'], 'saved')
            self.assertEqual(event['edition'], '1'*64)
            self.assertEqual(event['finding']['kind'], 'unavailable')
            self.memory('trace', 'close', event['issue'], '--reason', 'Still absent', success=False)

    def test_direct_check_cannot_be_closed_by_relabelling(self):
        d = json.loads(self.copy)
        next(c for c in d['cases'] if c['id']=='switches')['rows'][3]['cells']['both']['v'] = 0
        self.catalogue.write_text(json.dumps(d))
        self.memory('trace', 'scan', success=False)
        [e] = self.read()
        self.assertEqual(e['finding']['id'], 'switches')
        path = self.folder / 'claims.json'
        original = path.read_bytes()
        try:
            r = json.loads(original)
            r['conclusions']['switches'] = dict(r['cases'].pop('switches'),depends=['return'])
            path.write_text(json.dumps(r))
            _, err = self.memory('trace','close',e['issue'],'--reason','Bad replacement',success=False)
            self.assertIn('original check disappeared', err)
            self.assertEqual(self.read(), [e])
        finally:
            path.write_bytes(original)

    def test_actual_table_order_and_missing_comparison(self):
        script = """
const d=require('./tools/ada_trace/edition.json'),R=require('./tools/ada_trace/review');
const ask=require('./tools/ada_trace/ask-reader'),original=ask.requests;
ask.requests=a=>original(a).map(q=>({...q,lines:q.lines.split(' → ').reverse().join(' → ')}));
delete d.cases.find(c=>c.id==='movement').checks;
console.log(JSON.stringify(R.scan(d).findings.map(f=>f.id)));
"""
        data, _ = self.call('node', '-e', script)
        self.assertEqual(set(json.loads(data)), {'movement-1','movement-2','line-table'})

    def test_opened_selection_does_not_require_object_identity(self):
        script = """
const d=require('./tools/ada_trace/edition.json'),R=require('./tools/ada_trace/review');
const a=require('./tools/ada_trace/age-check').verify(d.cases.find(c=>c.id==='uses')).revised;
const request=structuredClone(R.pick(a,1,23,4,5));
const {opened,focus}=R.selection(a,1,23,4,request);
console.log(JSON.stringify([focus.k+1,...R.pair(a,opened).map(x=>x.lines[0])]));
"""
        data, _ = self.call('node', '-e', script)
        self.assertEqual(json.loads(data), [5,3780,4450])

    def test_button_request_includes_its_age(self):
        wrong = self.original.replace('t.first,t.slot+1,t.k+1))', 't.first,t.slot+1,t.k))')
        self.assertNotEqual(wrong, self.original)
        self.source.write_text(wrong)
        self.memory('trace', 'scan', success=False)
        [e] = self.read()
        self.assertEqual(e['finding']['id'], 'line-choice')
        self.assertIn('3780 → 4450), got age 4', ' '.join(e['finding']['details']))

    def test_changed_recipient_and_erased_reading(self):
        d = json.loads(self.copy)
        p = next(c for c in d['cases'] if c['id']=='uses')['permissions']['usedE']
        p['permitted'].remove('ageE')
        p['outside'].append('ageE')
        next(c for c in d['cases'] if c['id']=='sample')['rows'][0]['cells']['took']['v'] = ''
        self.catalogue.write_text(json.dumps(d))
        self.memory('trace', 'scan', success=False)
        self.assertEqual({e['finding']['id'] for e in self.read()}, {'sample','sample-2','uses'})
        self.assertTrue(all(e['finding']['kind']=='unavailable' for e in self.read()))

    def test_detect_log_edit(self):
        self.fail_age()
        self.memory('trace', 'scan', success=False)
        history = self.read()
        history[0]['finding']['title'] = 'Quietly changed'
        self.log.write_text(json.dumps(history))
        _, err = self.memory('trace', 'scan', success=False)
        self.assertIn('Trace review 1 changed', err)


if __name__ == '__main__':
    unittest.main()
