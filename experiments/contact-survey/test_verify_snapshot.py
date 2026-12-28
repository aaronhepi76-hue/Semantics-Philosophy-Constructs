"""Only synthetic snapshots, created by the original writer in disposable folders."""
import contextlib
import gzip
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import verify_snapshot as verifier
from verify_snapshot import ac


SEED = 1429


def synthetic_row(i):
    panel = ac.make_panel(i, SEED)
    counts = dict(panels=1, visible_panels=int(verifier.visible(panel)), states=4**panel['k'],
                  subsets=1 << panel['m'], pair_disagreements=0, full_group_isolated=0)
    return dict(id=i, input=panel, counts=counts, smallest_hidden_size=-1, withdrawal=None,
                consistent_withdrawal=None, first_missed_zero=None,
                route=dict(distinct_fail=None, both_fail=None))


@contextlib.contextmanager
def snapshot(change=None):
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        rows = [synthetic_row(i) for i in range(3)]
        if change:
            change(rows)
        writer = ac.RecordBook(root, ac.VERSION, SEED)
        writer.commit(rows[:2], {'round': 1})
        writer.commit(rows[2:], {'round': 2})
        yield root, ac.block_paths(root / 'batches')


def inventory(root):
    return {path.relative_to(root): (path.lstat().st_mtime_ns,
            path.read_bytes() if not path.is_symlink() and path.is_file() else None)
            for path in root.rglob('*')}


class VerifySnapshotTests(unittest.TestCase):
    def check(self, root, panels=False, fails=False):
        before = inventory(root)
        try:
            with patch.object(ac, 'RecordBook', side_effect=AssertionError('Writer opened')):
                if fails:
                    with self.assertRaises((RuntimeError, ValueError, OSError, KeyError)):
                        verifier.verify_snapshot(root, panels)
                else:
                    result = verifier.verify_snapshot(root, panels)
                    self.assertEqual((result['batches'], result['panels']), (2, 3))
                    self.assertEqual(result['inputs_and_visibility_checked'], panels)
        finally:
            self.assertEqual(inventory(root), before)

    def test_flat_grouped_and_newer(self):
        with snapshot() as (root, paths):
            self.check(root, panels=True)
            direct = root / 'batches'
            paths[0].rename(direct / paths[0].name)
            deeper = paths[1].parent / 'group-000001'
            deeper.mkdir()
            paths[1].rename(deeper / paths[1].name)
            later = direct / ('0000000003-0000000005-' + 'a' * 64 + '.json.gz')
            later.write_bytes(b'not a valid checkpoint')
            (root / 'active-0.part.gz').write_bytes(b'partial')
            (direct / 'pending.json.gz.10.partial').write_bytes(b'partial')
            with patch.object(ac, 'read_block', wraps=ac.read_block) as reader:
                self.check(root)
            self.assertEqual([call.args[0].parent for call in reader.call_args_list], [direct, deeper])

    def test_files(self):
        for issue in ('header', 'return', 'start', 'tail', 'duplicate', 'overlap',
                      'straddle', 'altered', 'malformed', 'link'):
            with self.subTest(issue=issue), snapshot() as (root, paths):
                first, last = paths
                directory = root / 'batches'
                if issue == 'header':
                    (root / 'study-start.json').unlink()
                elif issue == 'return':
                    (root / 'Ada-return.json').write_bytes(b'{')
                elif issue == 'start':
                    first.unlink()
                elif issue == 'tail':
                    last.unlink()
                elif issue == 'duplicate':
                    (directory / first.name).write_bytes(first.read_bytes())
                elif issue in ('overlap', 'straddle'):
                    start, end = (1, 3) if issue == 'overlap' else (2, 4)
                    last.rename(directory / f'{start:010d}-{end:010d}-{last.name.split("-")[-1]}')
                elif issue == 'altered':
                    first.write_bytes(first.read_bytes() + b'!')
                elif issue == 'malformed':
                    (directory / 'bad.json.gz').write_bytes(b'')
                elif issue == 'link':
                    other = first.rename(root / 'other')
                    first.symlink_to(other)
                self.check(root, fails=True)

    def test_resealed_last_batch(self):
        # Update hash and final chain too. The parent, rows and totals still need checking.
        for issue in ('identity', 'parent', 'chain_in', 'id', 'input_number', 'total'):
            with self.subTest(issue=issue), snapshot() as (root, paths):
                old = paths[-1]
                block = ac.read_block(old)
                if issue == 'identity':
                    block['identity']['seed'] += 1
                elif issue in ('parent', 'chain_in'):
                    block[issue] = ''
                elif issue == 'id':
                    block['rows'][0]['id'] = 1
                elif issue == 'input_number':
                    block['rows'][0]['input']['number'] = 1
                elif issue == 'total':
                    block['progress']['counts']['subsets'] += 1
                raw = gzip.compress(ac.serialize(block), mtime=0)
                name = old.name[:22] + ac.digest(raw) + '.json.gz'
                old.rename(old.with_name(name)).write_bytes(raw)
                summary = root / 'Ada-return.json'
                report = json.loads(summary.read_bytes())
                report.update(latest=name, chain=ac.roll(ac.read_block(paths[0])['chain_in'], paths[0].name))
                report['chain'] = ac.roll(report['chain'], name)
                summary.write_bytes(ac.serialize(report))
                self.check(root, fails=True)

    def test_return_disagreements(self):
        for key in ('header', 'progress', 'latest', 'chain', 'last_session'):
            with self.subTest(key=key), snapshot() as (root, _):
                summary = root / 'Ada-return.json'
                report = json.loads(summary.read_bytes())
                if key == 'progress':
                    report[key]['counts']['visible_panels'] += 1
                else:
                    report[key] = 'incorrect'
                summary.write_bytes(ac.serialize(report))
                self.check(root, fails=True)

    def test_seed_and_visibility_even_when_chain_agrees(self):
        def wrong_input(rows):
            rows[0]['input']['topology'] = 'unrecognised'

        def wrong_visibility(rows):
            rows[0]['counts']['visible_panels'] ^= 1

        def wrong_totals(rows):
            rows[0]['counts']['subsets'] += 1
            rows[1]['counts']['states'] += 1

        for change in (wrong_input, wrong_visibility, wrong_totals):
            with self.subTest(change=change.__name__), snapshot(change) as (root, _):
                self.check(root)
                self.check(root, panels=True, fails=True)


if __name__ == '__main__':
    unittest.main()
