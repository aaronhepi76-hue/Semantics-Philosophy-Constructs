"""Offline control cases. Run with python3 -ISB verifier/test_verifier.py."""
import csv
from copy import deepcopy
import gzip
from itertools import combinations, product
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import check
import kernel as k
import records as r
import reference_motion
from read_batches import batches


YES, NO, OPEN = 'holds_on_rows', 'counterexample', 'undetermined'


def sample(label):
    return k.parse((HERE/'examples'/(label+'.json')).read_text(encoding='utf8'))


def ask(want, *fields):
    return {'op': 'possible', 'from': list(fields), 'want': want}


def trial(rows):
    return r.dataset('test recipient', 'at the end', 'constructed cases only', rows)


def run(*args, script='check.py', data=None, **opts):
    return subprocess.run([sys.executable, '-ISB', str(HERE/script), *args],
                          input=data, capture_output=True, timeout=45, **opts)


class KernelTests(unittest.TestCase):
    def test_explicit_missing_and_actual_zero(self):
        doc = sample('unrecorded')
        rows = doc['record']['rows']
        q = doc['claim']
        out = k.check(trial(rows), q)
        self.assertEqual((out['finding'], out['matching'], out['not_recorded']['id']), (OPEN, 1, 'B'))
        self.assertEqual(k.check(trial(rows), {'op': 'quiet'})['finding'], NO)
        rows[1]['arrivals'] = []
        self.assertEqual(k.check(trial(rows), q)['finding'], NO)
        self.assertEqual(k.check(trial(rows[1:]), {'op': 'quiet'})['finding'], YES)
        rows[1]['arrivals'] = [['pulse', False]]
        self.assertEqual(k.check(trial(rows), q)['finding'], YES)
        self.assertEqual(k.check(trial(rows), dict(op='received', ports=['pulse','other']))['finding'], NO)

    def test_types_order_and_multiple_answers(self):
        values = [False, 0, '0', True, 1, [], [0], {}, [0, 1], [1, 0]]
        d = trial([r.row(i, 'table', {'x': v}, t=i) for i, v in enumerate(values)])
        self.assertEqual(k.check(d, ask('t', 'x'))['groups'], len(values))
        self.assertEqual(k.check(d, dict(op='matches', field='x', want='t'))['different'], len(values))
        a, b = r.row(1, 'table', dict(x=dict(a=1, b=0)), t=False), r.row(2, 'table', dict(x=dict(b=0, a=1)), t=0)
        self.assertEqual(k.check(trial([a,b]), ask('t', 'x'))['finding'], NO)
        a['answers']['t'] += [0]
        self.assertEqual(k.minimal_views(trial([a,b]), ask('t', 'x')), [[]])

    def test_bad_input_is_never_a_finite_success(self):
        z = r.row('a', 'table', {'x': 1}, t=1)
        for changes in [dict(id=''), dict(id=2), dict(source=' '), dict(id='\\', source=None),
                        dict(view={'x': None}), dict(view={'x':[None]}), dict(view={'x': 0.0}),
                        dict(view={1: 0}), dict(view={'x':'\ud801'}), dict(view=[]),
                        dict(answers={'t': []}), dict(answers={'t': [1,1]}),
                        dict(answers={'t': 1}), dict(context={'x': None}), dict(extra=1),
                        dict(arrivals=None), dict(arrivals=[['p']]), dict(arrivals=[['p', None]])]:
            with self.subTest(changes=changes), self.assertRaises(k.Invalid):
                k.check(trial([z | changes]), ask('t', 'x'))
        for bad in [trial([z,z]), trial([]), trial([z, z|dict(id='b',view={'x':0,'y':0})]),
                    trial([z, z|dict(id='b',answers={})]), trial([z]) | {'scope':''},
                    trial([z]) | {'recipient':1}, trial([z]) | {'cut':None}]:
            with self.assertRaises(k.Invalid):
                k.check(bad, ask('t', 'x'))
        for raw in ['{"q":{"x":1,"x":2}}','[NaN]', '[Infinity]', '{"a":1,"\\u0061":2}']:
            with self.assertRaises(k.Invalid):
                k.parse(raw)

    def test_views_exclude_unavailable_labels(self):
        z = sample('three')['record']
        for row in z['rows']:
            row['context'] = dict(answer=row['id'])
        for field in ('id','source','answer','context','colour','answers','scope','cut','arrivals'):
            with self.assertRaises(k.Invalid):
                k.check(z, ask('colour', field))
        self.assertEqual(k.check(z, ask('colour', 'lamp'))['finding'], NO)
        for q in [{}, dict(op=['quiet']), dict(op='quiet', ports=[]), dict(op='received', ports=[]),
                  dict(op='received',ports=['x','x']), dict(op='possible', want='colour'),
                  ask('colour','lamp','lamp'), ask('colour', True), ask('wrong'),
                  dict(op='separate', left='lamp',right='lamp',by=[])]:
            with self.assertRaises(k.Invalid):
                k.check(z, q)
        with self.assertRaises(k.Invalid):
            k.minimal_views(z, dict(op='quiet'))

    def test_all_four_rows_with_three_alternative_answers(self):
        # Independently try each literal as a constant answer. Search all
        # proper subsets of a claimed witness for a smaller obstruction.
        vals = range(3)
        options = [[j for j in vals if mask >> j & 1] for mask in range(1, 8)]
        counts = {}
        for allowed in product(options, repeat=4):
            rows = [dict(id=str(i), source='table', view={}, answers=dict(t=a))
                    for i, a in enumerate(allowed)]
            result = k.check(trial(rows), ask('t'))
            def impossible(items):
                return all(any(j not in a for a in items) for j in vals)
            if impossible(allowed):
                self.assertEqual(result['finding'], NO)
                w = result['witness']
                self.assertTrue(w['smallest'])
                n = len(w['cases'])
                self.assertTrue(impossible([allowed[int(t['id'])] for t in w['cases']]))
                self.assertFalse(any(impossible(c) for c in combinations(allowed,n-1)))
                counts[n] = counts.get(n,0)+1
            else:
                self.assertEqual(result['finding'], YES)
                counts[0] = counts.get(0,0)+1
        self.assertEqual(sum(counts.values()), 2401)
        self.assertEqual(set(counts), {0,2,3})

    def test_larger_conflict_and_search_cutoff(self):
        z = sample('three')['record']
        rows = z['rows']
        tag, d = k.possible(rows, ['lamp'], 'colour', limit=0)
        self.assertEqual(tag, NO)
        self.assertFalse(d['witness']['smallest'])
        self.assertEqual(len(d['witness']['cases']), 3)
        for i in range(4):
            rows.append(dict(id=str(i), source='table', view={'lamp':2},
                             answers={'colour':[x for x in range(4) if x!=i]}))
        self.assertEqual(len(k.check(trial(rows[3:]),ask('colour','lamp'))['witness']['cases']),4)
        rows.extend([r.row('H', 'table', {'lamp':3}, colour=1), r.row('J', 'table', {'lamp':3}, colour=2)])
        for order in (rows,rows[::-1]):
            self.assertEqual(len(k.check(trial(order),ask('colour','lamp'))['witness']['cases']),2)

    def test_all_nonempty_relations_on_three_by_three(self):
        q = dict(op='separate', by=['g'], left='a', right='b')
        universe = list(product(range(3), repeat=2))
        for mask in range(1, 512):
            pairs = [v for i, v in enumerate(universe) if mask >> i & 1]
            rows = [r.row(i, 'table', dict(g=0, a=x,b=y)) for i,(x,y) in enumerate(pairs+pairs[:1])]
            rows.append(r.row('other', 'table', dict(g=1, a=4,b=4)))
            result = k.check(trial(rows), q)
            extra = {(x,y) for x,_ in pairs for _,y in pairs} - set(pairs)
            self.assertEqual((result['original'],result['extra']), (len(pairs)+1,len(extra)))
            self.assertEqual(result['finding'], NO if extra else YES)
            if extra:
                i = result['witness']['invented']
                self.assertIn((i['a'],i['b']),extra)
        with self.assertRaises(k.Invalid):
            k.check(trial(rows), q | {'by':['a']})

    def test_exact_supplement_against_every_small_assignment(self):
        # For each deterministic four-row table, try every assignment
        # of symbols from narrower alphabets. A reader must be single valued.
        groups = ('one','one','one','two')
        def legal(t, m):
            return all(t[i]==t[j] or groups[i]!=groups[j] or m[i]!=m[j]
                       for i,j in combinations(range(4),2))
        for values in product(range(3),repeat=4):
            rows = [r.row(i,'table',{'group':groups[i]},t=values[i]) for i in range(4)]
            got = k.exact_marks(trial(rows),ask('t','group'))
            n = next(width for width in range(1,4)
                     if any(legal(values,m) for m in product(range(width),repeat=4)))
            self.assertEqual(got['width'], n)
            self.assertEqual(len(got['example']),n)
            self.assertEqual(len({x['required'] for x in got['example']}),n)
        with self.assertRaises(k.Invalid):
            k.exact_marks(sample('three')['record'],sample('three')['claim'])

    def test_minimal_fixed_subsets(self):
        z = sample('smaller')
        self.assertEqual(k.minimal_views(z['record'],z['claim']), [['left']])
        d = trial([r.row(i,'table',dict(x=i%2, y=i//2, z=i, w=0), value=i) for i in range(4)])
        self.assertEqual(k.minimal_views(d, ask('value','x','y','z','w')), [['z'],['x','y']])
        self.assertEqual(k.minimal_views(d, ask('value','y','w')), [])
        self.assertEqual(k.minimal_views(d, ask('value')), [])
        eleven = {str(i):0 for i in range(11)}
        with self.assertRaises(k.Invalid):
            k.minimal_views(trial([r.row(1,'table',eleven,t='a')]), ask('t',*eleven))


class ArchiveTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.s = r.Sources()
        cls.claims = check.catalogue()
        cls.results = check.bundled(cls.claims, cls.claims)

    def test_expected_claims(self):
        positive = set('''motor-quiet register-bind register-entry motor-seek later-identification
            used-entry four-histories four-mismatch four-wrong both-ends received-answer
            middle-arrival worker-forecast unchanged-sites by-sites early-displays by-place which-place'''.split())
        negative = set('''motor-bind motor-entry actual-partner what-was-sent offered-set
            issued-alone received-alone all-differing all-initial fresh-read simultaneous
            one-age last-display all-displays two-lists is-mixing-safe with-flag with-count
            lower-place upper-place'''.split())
        self.assertEqual({c for c,a in self.results.items() if a['finding']==YES},positive)
        self.assertEqual({c for c,a in self.results.items() if a['finding']==NO},negative)
        self.assertEqual(set(self.results),positive|negative)
        self.assertEqual({a['study'] for a in self.results.values()}, set(r.READERS))
        for code in negative:
            self.assertIn('witness',self.results[code])

    def test_rebuild_both_installations_and_compare_movements(self):
        trial = run(script='capture_rail.py')
        self.assertEqual(trial.returncode,0,trial.stderr)
        self.assertEqual(trial.stdout,self.s.raw(r.INSTALL))
        result = k.parse(trial.stdout)
        for name in ('first','second'):
            case = result[name]
            self.assertEqual((len(case['initial']),len(case['offers']),len(case['events'])),(10,10,10))
            self.assertTrue(all(not state[2] for state in case['views'].values()))
        self.assertEqual([z['arrivals'] for z in r.installation(self.s,'reference')['rows']],
                         [[['bind','4']],[['bind','7']]])
        self.assertEqual(self.results['motor-entry']['conflicting'], 1)
        self.assertEqual(self.results['motor-bind']['matching'], 0)
        self.assertEqual([z['arrivals'] for z in r.releases(self.s)['rows']],
                         [[['seek','22'],['seek','12']],[['seek','28'],['seek','18']]])

    def test_delivery_and_use_can_change_apart_then_be_restored(self):
        real = self.s.obj(r.MOVES)
        q = self.claims['used-entry']['claim']
        class Copy:
            def obj(self,path):
                if path!=r.MOVES:
                    raise ValueError(path)
                return data
        for edit in ['original','packet','first','last','both','restored']:
            data = deepcopy(real)
            if edit=='packet':
                data['first']['rail_receives'][3]=7
            if edit in ('first','last'):
                data['first']['use'][edit]=data['second']['use'][edit]
            if edit=='both':
                data['first']['use']=data['second']['use']
            got = k.check(r.transfers(Copy()),q)
            if edit in ('original','restored'):
                self.assertEqual(got['finding'],YES)
            else:
                self.assertEqual((got['finding'],got['different'],got['witness']['id']),(NO,1,'first'))

    def test_other_rail_objections(self):
        for key, keep in [('four-histories',['digit','calculation','sent']),
                          ('four-mismatch',['sent']),('four-wrong',['digit']),
                          ('both-ends',['issued','consumed'])]:
            c = self.claims[key]
            d = r.READERS[c['study']](self.s)
            self.assertEqual(k.minimal_views(d,c['claim']),[keep])
        self.assertEqual(self.results['actual-partner']['different'],4)
        self.assertEqual(self.results['actual-partner']['rows'],16)
        self.assertEqual(self.results['used-entry']['rows'],23)
        self.assertEqual(self.results['what-was-sent']['conflicting'],1)
        self.assertEqual(self.results['offered-set']['conflicting'],2)
        for code in ('issued-alone','received-alone'):
            self.assertEqual({x['acceptable'][0] for x in self.results[code]['witness']['cases']},{False,True})

    def test_scope_of_transfers(self):
        d = r.transfers(self.s)
        short = [x['id'] for x in d['rows'] if len(x['view']['packet'][0])!=7]
        self.assertEqual(short, ['less_context'])
        d['rows'] = [x for x in d['rows'] if len(x['view']['packet'][0])==7]
        self.assertEqual(len(d['rows']),22)
        for code in ('used-entry','what-was-sent','offered-set'):
            new = k.check(d,self.claims[code]['claim'])
            self.assertEqual(new['finding'],self.results[code]['finding'])

    def test_two_controls_depend_on_earlier_grants(self):
        # Pair the ends differently. If the examiner now *defines* mismatch
        # from that pairing, the comparison cannot test the pairing itself.
        data = self.s.obj(r.ACTS)
        def motor(case):
            route = data['interventions']['cases'][case]['outward']['route']
            return next(e for e in route if e['part']=='motor' and e['incoming'])
        u,e = motor('unchanged'), motor('exchange')
        u['incoming'],e['incoming'] = e['incoming'],u['incoming']
        class Copy:
            def obj(self,path):
                return data
        d = r.local(Copy(),'both')
        claim = self.claims['both-ends']['claim']
        self.assertEqual(k.check(d,claim)['finding'],YES)
        for x,y in zip(d['rows'],r.local(self.s,'both')['rows'],strict=True):
            x['answers'] = y['answers']
        self.assertEqual(k.check(d,claim)['finding'],NO)

        # Same alteration before and after the extraction's own control.
        old = self.s.obj(r.HEARD)
        way = old['experiments'][30]['cases'][1]['ways'][6]
        way['end']['answer'] = way['used'][0][1]['answer'] = 'PY'
        with self.assertRaisesRegex(ValueError,'answer'):
            batches(old,'settled')
        d = r.ordered(self.s,'settled')
        d['rows'][6]['answers']['answer'] = ['PY']
        result = k.check(d,self.claims['received-answer']['claim'])
        self.assertEqual(result['finding'], NO)
        self.assertEqual([x['id'] for x in result['witness']['cases']], ['way-6','way-10'])

    def test_exact_prefix_and_changed_question(self):
        for code,count in [('all-differing',3),('all-initial',2)]:
            got = self.results[code]
            self.assertEqual((got['rows'],got['matching'],got['unrecorded']),(13,count,0))
        diff, first = [r.READERS[n](self.s)['rows'] for n in ('differing','initial')]
        self.assertEqual([x['context']['offered'] for x in diff],
                         [x['context']['offered'] for x in first])
        self.assertEqual(diff[6]['arrivals'],[['Y',[[],3]]])
        self.assertEqual((diff[6]['context']['pending'],diff[6]['answers']['answer']),('PM',['PM']))
        self.assertEqual(diff[0]['answers']['stopped'],['contradiction'])
        self.assertEqual(diff[3]['answers']['stopped'],['contradiction'])
        self.assertEqual(first[3]['context']['pending'],'MY')
        self.assertEqual(first[3]['answers']['answer'],['MY'])
        self.assertEqual([len(a['arrivals']) for a in (diff[3],first[3])],[3,1])

    def test_reject_wrong_stopping_point_incomplete_or_repeated_schedule(self):
        original = self.s.obj(r.HEARD)
        for edit in ['pending','order','omit','duplicate','false','value','remove-batch','request']:
            data = deepcopy(original)
            case = data['experiments'][30]['cases'][1]
            ways = case['ways']
            if edit=='pending':
                ways[6]['end']['pending']=''
            elif edit=='order':
                ways[6]['offered'].reverse()
            elif edit=='omit':
                ways.pop()
            elif edit=='duplicate':
                ways[0]=ways[1]
            elif edit=='false':
                data['experiments'][30]['delay_admitted']=0
            elif edit=='value':
                data['completed'][1]['fields']['Y']['received']=[[],2]
            elif edit=='remove-batch':
                ways[0]['used']=[]
            else:
                case['request']='PM'
            with self.assertRaises(ValueError, msg=edit):
                batches(data,'settled')
        self.assertEqual(len(batches(original,'settled')),13)

    def test_receiving_and_sampling(self):
        msgs = r.messages(self.s)
        rows = {x['id']:x for x in msgs['rows']}
        a,b = rows['Copy-000'],rows['Fresh-000']
        self.assertEqual(a['view'],b['view'])
        self.assertEqual(a['view']['deliveries'],[0,0,0])
        self.assertEqual((a['answers']['middle_read'],b['answers']['middle_read']),(['no read'],[0]))
        self.assertEqual(rows['Lost-000']['answers']['middle_arrival'],['no arrival'])
        self.assertEqual(self.results['fresh-read']['conflicting'],8)
        self.assertEqual(self.results['simultaneous']['conflicting'],8)
        self.assertEqual(self.results['worker-forecast']['conflicting'],0)
        self.assertEqual(self.results['worker-forecast']['shared_views'],8)

    def test_three_pasts_for_one_interval(self):
        case = self.results['one-age']
        self.assertEqual((case['rows'],case['groups']), (4,1))
        w = case['witness']
        self.assertTrue(w['smallest'])
        self.assertEqual(len(w['view']['strip']),6)
        self.assertEqual([x['acceptable'] for x in w['cases']],[[5,6],[6,7],[5,7]])
        d = r.intervals(self.s)
        for pair in combinations(d['rows'],2):
            self.assertEqual(k.check(trial(list(pair)),case['claim'])['finding'],YES)


    def test_all_walks_independently(self):
        fact = reference_motion.check(reference_motion.ARCHIVE)
        self.assertEqual(fact['routes'],7269)
        for name, expected in dict(original=7161, groups=6441, affected=408, extra=768).items():
            self.assertEqual(fact[name], expected)
            self.assertEqual(self.results['all-displays'][name], expected)
        last = self.results['last-display']
        self.assertEqual((last['original'], last['extra']), (3,1))
        example = last['witness']['invented']
        mixed = tuple((*s,v[2]) for s,v in zip(example['signs'],example['visits'],strict=True))
        self.assertEqual(fact['line_6441']['absent'][0]['report'],mixed)
        self.assertEqual(self.results['unchanged-sites']['extra'],0)
        # Another harmless separation, a whole report paired with fixed final sites.
        d = r.lights(self.s,last=True)
        for row in d['rows']:
            v = row['view']
            v['whole'] = [v['signs'],v['visits']]
        got = k.check(d,dict(op='separate',by=['display'],left='whole',right='sites'))
        self.assertEqual((got['extra'],got['original']),(0,3))

    def test_the_same_output_can_be_valid_elsewhere(self):
        d = r.lights(self.s)
        by_sites = k.check(d,self.claims['all-displays']['claim']|{'by':['sites']})
        self.assertEqual((by_sites['groups'],by_sites['original'],by_sites['extra']),(15,120,0))
        extra, seen = [], set()
        for group in k.bunches(d['rows'],['display']).values():
            pairs = {(k.key(z['view']['signs']),k.key(z['view']['visits'])) for z in group}
            extra.extend({(x,y) for x,_ in pairs for _,y in pairs}-pairs)
            seen.update(pairs)
        self.assertEqual((len(extra),len(set(extra)),set(extra)-seen),(768,100,set()))
        w = self.results['last-display']['witness']['invented']
        self.assertTrue(any(z['id'].startswith('34.') and k.project(z,['signs','visits'])==w
                            for z in d['rows']))

    def test_incorrect_journey_rejected_independently_of_digest(self):
        with tempfile.TemporaryDirectory() as folder:
            p = Path(folder)/'damaged.gz'
            lines = gzip.decompress(self.s.raw(r.MOTION)).splitlines(keepends=True)
            first = k.parse(lines[0])
            first['possible'] = []
            p.write_bytes(gzip.compress(json.dumps(first).encode() + b'\n' + b''.join(lines[1:])))
            with self.assertRaisesRegex(ValueError,'possible'):
                reference_motion.check(p)

    def test_recovery_and_independent_walks(self):
        import recovery
        result = recovery.check()
        saved = k.parse((HERE/'evidence/recovery.json').read_text(encoding='utf8'))
        self.assertEqual(k.key(result), k.key(saved))
        routes = reference_motion._groups()
        disjoint = []
        for group in routes.values():
            a,b,c,d = map(set,next(iter(group)))
            if a==b and max(a)-min(a) in (1,5) and not b&d:
                disjoint.append({tuple(x[3] for x in t) for t in group.values()})
        self.assertEqual(len(disjoint),66)
        self.assertTrue(all(len(t)==1 for t in disjoint))
        self.assertEqual(len(result['frames']),16)
        self.assertEqual(result['minimal'],['12'])
        self.assertEqual(result['frames']['']['histogram'],{'1':194,'2':24,'3':6,'4':12})
        self.assertEqual(result['local']['alphabet'],4)
        self.assertEqual(sorted(result['local']['example_lines']),[1,87,2719,3019])
        for code, (groups,conflicts) in {
                'by-place':(308,0), 'two-lists':(236,42), 'is-mixing-safe':(236,12),
                'lower-place':(280,16), 'upper-place':(280,16), 'which-place':(308,0),
                'with-count':(278,30), 'with-flag':(248,42), 'early-displays':(3393,0)
                }.items():
            got = self.results[code]
            self.assertEqual((got['groups'],got['conflicting']),(groups,conflicts))

    def test_relation_input_has_no_order_or_multiplicity_channel(self):
        d = r.relations(self.s)
        for row in d['rows']:
            v = row['view']
            display = [v[k] for k in ('first','second','third','fourth')]
            relation, = row['answers']['joint']
            repeat = r.joint_row(row['id'],display,relation[::-1]+relation[:1])
            self.assertEqual(row,repeat)
        redundant = [g for g in k.bunches(d['rows'],['signs','visits']).values()
                     if g[0]['view']['selected'] and len({k.key(t['answers']['joint']) for t in g})==1]
        self.assertEqual((len(redundant),sum(map(len,redundant))),(27,58))
        bound = k.exact_marks(d,self.claims['two-lists']['claim'])
        self.assertEqual(bound['width'],4)
        self.assertEqual({t['id'] for t in bound['example']},{'1','87','2719','3019'})
        self.assertEqual(bound['reconstructed'],6441)

    def test_saved_formal_comparison(self):
        # This validates the saved answers and witnesses without invoking F1.
        import f1
        stored = k.parse((HERE/'evidence/f1.json').read_text(encoding='utf8'))
        witnesses = {k.key(t['table']):t['missing_pair'] for t in stored['tables']}
        self.assertEqual(len(witnesses),15)
        self.assertEqual(k.key(f1.crosscheck(lambda t:witnesses[k.key(t)])), k.key(stored))
        self.assertEqual(stored['groups'],dict(refuted=408,certified=6033))
        self.assertEqual(stored['line_6441'],self.results['last-display']['witness']['invented'])
        self.assertEqual(sum(t['groups']*t['direct_extra'] for t in stored['tables']),768)
        with self.assertRaises(k.Invalid):
            f1.crosscheck(lambda t:list(t[0]))

    def test_pinned_files_reject_changed_deleted_or_unlisted_records(self):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder)
            pin = root/'verifier/sources.json'
            pin.parent.mkdir()
            pin.write_bytes((HERE/'sources.json').read_bytes())
            self.assertEqual(len(r.Sources(root).pins),12)
            for path in r.INPUTS:
                p = root/path
                p.parent.mkdir(exist_ok=True,parents=True)
                source = self.s.raw(path)
                p.write_bytes(source[:-1])
                with self.assertRaisesRegex(k.Invalid,'changed study input'):
                    r.Sources(root).raw(path)
                p.write_bytes(source)
                self.assertEqual(r.Sources(root).raw(path),source)
            path = root/r.PULSES
            path.write_bytes(b''.join(path.read_bytes().splitlines(keepends=True)[:-1]))
            with self.assertRaises(k.Invalid):
                r.messages(r.Sources(root))
            path.unlink()
            with self.assertRaises(FileNotFoundError):
                r.messages(r.Sources(root))
            with self.assertRaises(k.Invalid):
                r.Sources(root).raw('elsewhere')
            pin.write_text('{}',encoding='utf8')
            with self.assertRaises(k.Invalid):
                r.Sources(root)

    def test_table_headers(self):
        class Raw:
            table=r.Sources.table
            def raw(self, path):
                return path.encode()
        for bad in ['a,,b\n1,2,3','a,b,b\n1,2,3','a,b\n1', 'a\n"unclosed']:
            with self.assertRaises((ValueError,csv.Error)):
                Raw().table(bad)


class CommandTests(unittest.TestCase):
    def test_named_checks_and_default_survey(self):
        for args,expect in [(('motor-bind',),1),(('motor-quiet',),0),
                            (('typo',),2),(('motor-bind','--minimal'),2), (('--minimal',),2),
                            (('--list','motor-entry'),2),(('--file','-', 'motor-entry'),2),
                            (('--list',),0),((),0),(('--strict',),1)]:
            result=run(*args)
            self.assertEqual(result.returncode,expect,(args,result.stderr))
        x=run('four-mismatch','--json','--minimal')
        self.assertEqual(k.parse(x.stdout)['four-mismatch']['minimal'],[['sent']])
        self.assertEqual(run('one-age','--marks').returncode,2)
        self.assertEqual(run('last-display','--marks').returncode,2)
        y=run('motor-entry','--marks','--json')
        self.assertEqual(y.returncode,1)
        self.assertEqual(k.parse(y.stdout)['motor-entry']['supplement']['width'],2)
        y=run('--on','four','--claim',k.key(ask('history','sent','digit')),'--json')
        self.assertEqual(y.returncode,1)
        self.assertEqual(k.parse(y.stdout)['custom']['conflicting'],1)

    def test_input_without_the_archive_and_roundtrip(self):
        for label, expected in [('three',1), ('unrecorded',2), ('smaller',0)]:
            arg = str(HERE/'examples'/(label+'.json'))
            result=run('--file',arg,'--json')
            self.assertEqual(result.returncode,expected, result.stderr)
            doc=sample(label)
            self.assertEqual(k.parse(result.stdout)['custom'],k.check(doc['record'],doc['claim']))
        z=run('--export','one-age')
        x=run('--file','-','--json',data=z.stdout)
        self.assertEqual(x.returncode,1)
        case=k.parse(x.stdout)['custom']
        self.assertEqual([a['id'] for a in case['witness']['cases']],['T2','T5','T10'])
        doc=k.parse(z.stdout)
        doc['record']['rows']=doc['record']['rows'][:2]
        self.assertEqual(run('--file','-',data=k.key(doc).encode()).returncode,0)

    def test_invalid_inputs(self):
        for data in [b'{"claim":0, "claim":1}', b'\xff', b'null', b'{}', b'[', b'{"unsupported":1}']:
            result=run('--file','-',data=data)
            self.assertEqual(result.returncode,2)
            self.assertEqual(result.stdout,b'')
            self.assertNotIn(b'Traceback',result.stderr)


if __name__ == '__main__':
    unittest.main()
