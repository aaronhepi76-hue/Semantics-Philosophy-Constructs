"""Local coverage tests. The CPU-backed device is a test double, never part of Colab."""
from pathlib import Path
import copy
import gzip
import json
import os
import shutil
import tempfile
import unittest
from unittest.mock import patch

import numpy as np
import ledger
from runner import collect_run
from ledger import (Writer, Interval, load_archive, read_json, write_json, sha, dump,
                    check_block, block_name, catalogue, initial, start_header)
from series import (GROUPS, signature, locate, FIRST, STRIDE, NAMES, duplicate, count_at,
                    check_samples, check_rows, verify_sample, batch_stats)
from local import LocalCases

SPEC = signature('local-checks',230237)


class TestDevice:
    info = {"model":"CPU test double"}
    def __init__(self, impl, width=2, stop=None):
        self.cpu = impl
        self.width = width
        self.stop = stop
        self.calls = 0

    def submit(self, pos, slot, maximum):
        if self.stop is not None and self.calls == self.stop:
            raise KeyboardInterrupt
        self.calls += 1
        i,k,space = locate(pos)
        group = GROUPS[i]
        num = min(space,self.width,maximum)
        return num, lambda: (self.cpu(k,num,*group),self.cpu(k,num,1<<group[1],group[1],0)
                             if duplicate(group) else None,.001)

    def sync(self):
        pass


def discard(*args, **kwargs):
    pass


class Recovery(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.impl = LocalCases()
        cls.cases = cls.impl(FIRST, 15, *GROUPS[0])

    def setUp(self):
        self.lab = tempfile.TemporaryDirectory()
        self.addCleanup(self.lab.cleanup)
        self.where = Path(self.lab.name)
        self.w = Writer(self.where, SPEC)
        self.w.publish({"mode":"test"})

    def add(self,n=3):
        start = self.w.state['hi']
        batch = Interval(start)
        batch.add(start, self.cases[start:start+n])
        return self.w.commit(batch, {"mode":"test"})

    def test_rebatch(self):
        for n in (1,3,6,5):
            self.add(n)
            self.w = Writer(self.where,SPEC)
        w = Writer(self.where/'second',SPEC)
        collect_run(w,TestDevice(self.impl,4),0,10,end=15,print_fn=discard)
        self.assertEqual(w.state["science"],self.w.state["science"])
        self.assertEqual(w.state["examples"],self.w.state["examples"])
        self.assertNotEqual(w.head,self.w.head)
        self.assertEqual(load_archive(self.where,SPEC,True)[0],self.w.head)
        self.assertEqual(sum(count_at(15,i) for i in range(len(GROUPS))),15)

    def test_keyboard(self):
        collect_run(self.w,TestDevice(self.impl,2,3),0,10,end=15,print_fn=discard)
        self.assertEqual(self.w.state["hi"],4)
        self.assertEqual(read_json(self.where/'Ada-live.json')['status']['mode'],'stopped')
        w = Writer(self.where,SPEC)
        collect_run(w,TestDevice(self.impl,7),0,10,end=15,print_fn=discard)
        self.assertEqual(w.state["hi"],15)
        _,expected,examples = batch_stats(0,self.cases)
        self.assertEqual(w.state["totals"],{"0":expected})
        self.assertEqual(w.state["examples"],examples)

    def test_stale_view_or_crash_after_block(self):
        self.add()
        old = (self.where/'Ada-live.json').read_bytes()
        with patch.object(self.w,'publish',side_effect=OSError("interrupted write")):
            with self.assertRaises(OSError):
                self.add()
        (self.where/'Ada-live.json').write_bytes(old)
        (self.where/'archive'/'.partial-bad').write_bytes(b'x')
        self.assertEqual(Writer(self.where,SPEC).state["hi"],6)
        (self.where/'Ada-return.json').write_bytes(b'garbage')
        self.assertEqual(Writer(self.where,SPEC).state["hi"],6)

    def test_new_session_does_not_relabel_a_checkpoint(self):
        first = Interval(0)
        first.add(0,self.cases[:1])
        old = self.w.commit(first,{"device":"A","mode":"first"})
        w = Writer(self.where,SPEC)
        new = w.publish({"device":"B","mode":"checking"})
        self.assertEqual(old['head'],new['head'])
        self.assertEqual(old['capture'],new['capture'])
        self.assertEqual(new['capture']['device'],"A")
        self.assertEqual(new['capture']['site_updates'],263680)
        self.assertEqual(new['status']['device'],"B")

    def test_interrupt_in_merge(self):
        actual = ledger.plus
        fired = False
        def interrupt(a,b):
            nonlocal fired
            if a and b and b['0'][0]==1 and not fired:
                fired = True
                raise KeyboardInterrupt
            return actual(a,b)
        with patch.object(ledger,'plus',side_effect=interrupt):
            collect_run(self.w,TestDevice(self.impl,1),0,10,end=5,print_fn=discard)
        self.assertEqual(Writer(self.where,SPEC).state['hi'],2)
        self.assertEqual(read_json(self.where/'Ada-live.json')['status']['mode'],'stopped')

    def test_hidden_newest(self):
        self.add()
        self.add()
        self.w.index[-1][-1].rename(self.where/'saved')
        with self.assertRaises(ValueError):
            Writer(self.where,SPEC)

    def test_hidden_middle(self):
        for _ in range(3):
            self.add()
        self.w.index[1][-1].rename(self.where/'saved')
        with self.assertRaises(ValueError):
            Writer(self.where,SPEC)

    def test_fork(self):
        self.add()
        block = self.w.state
        branch = self.w.archive/block_name(block,'2'*64)
        branch.write_bytes(b'x')
        with self.assertRaises(ValueError):
            Writer(self.where,SPEC)

    def test_checksum(self):
        self.add()
        self.w.index[0][-1].write_bytes(gzip.compress(b'{}'))
        with self.assertRaises(ValueError):
            Writer(self.where,SPEC)

    def test_relabelled_wrong_total(self):
        self.add()
        old = self.w.head,self.w.state
        self.add()
        fake = copy.deepcopy(self.w.state)
        fake['totals']['0'][9] ^= 1
        fake['science'] = ledger.stamp(6,fake['totals'],fake['examples'],fake['root'])
        with self.assertRaises(ValueError):
            check_block(fake,self.w.root,old)

    def test_competing_writers_and_seed(self):
        self.add()
        with self.assertRaises(ValueError):
            Writer(self.where,signature('local-checks',230238))
        Writer(self.where,SPEC)
        with self.assertRaises(ValueError):
            self.add()

    def test_bad_records(self):
        for bad in (0,1):
            data = self.cases.copy()
            if bad:
                data[0,0,0] += 1
            else:
                data[0,0,-1] = 497
            with self.assertRaises((ValueError, ArithmeticError)):
                batch_stats(0,data)
        with self.assertRaises(ValueError):
            batch_stats(STRIDE-1,self.cases)

    def test_group_cycle_and_repeats(self):
        # A unit-sized stride tests every boundary without an expensive survey.
        import series
        with patch.object(series,'STRIDE',1):
            chunk = Interval(0)
            for i,g in enumerate(GROUPS):
                word = self.impl(FIRST,1,*g)
                ctrl = self.impl(FIRST,1,1<<g[1],g[1],0) if duplicate(g) else None
                chunk.add(i,word,ctrl)
            check_rows(chunk.rows,0,len(GROUPS))
            check_samples(chunk.samples,0,len(GROUPS))
            self.assertEqual(locate(len(GROUPS)),(0,FIRST+1,1))
            for sample in chunk.samples.values():
                verify_sample(sample,SPEC["seed"])

    def test_rounding(self):
        for pos in (0,1,32767,32768,10**9,2**32,2**48+7):
            i,k,rem = locate(pos)
            self.assertEqual(k-FIRST,count_at(pos,i))
            self.assertEqual(sum(count_at(pos,j) for j in range(len(GROUPS))),pos)
            self.assertTrue(1<=rem<=32768)


if __name__=="__main__":
    unittest.main()
