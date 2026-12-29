#!/usr/bin/env python3
"""Synthetic records, never attributed to actual readers."""
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

HERE = Path(__file__).resolve().parent


class Records(unittest.TestCase):
    def setUp(self):
        t = TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.root = Path(t.name)
        self.trial = self.root / "trial"
        self.plan = json.loads((HERE / "example.json").read_text(encoding="utf8"))
        self.plan.update(claim="PRIVATE CLAIM", prediction="UNSEEN", prior_exposure="PRIVATE HISTORY")
        self.note = "NEITHER.\r\nA reason — the sign could have lit up again.\r\n"
        (self.root / "answer").write_bytes(self.note.encode())

    def call(self, *args, ok=True):
        r = subprocess.run([sys.executable, "-ISB", str(HERE / "readings.py"), *args],
                           cwd=self.root, text=True, capture_output=True)
        if ok:
            self.assertEqual(r.returncode, 0, r.stderr)
        else:
            self.assertNotEqual(r.returncode, 0)
            self.assertIn("Cannot process comparison", r.stderr)
        return r.stdout

    def prep(self, name="trial", count="2", single=False, ok=True):
        (self.root / "plan").write_text(json.dumps(self.plan), encoding="utf8")
        self.call("prepare", "plan", name, count, *(["--single"] if single else []), ok=ok)

    def read(self, dest):
        return (self.trial / dest).read_text(encoding="utf8")

    def add(self, slot="R001", instance="anon", *args, ok=True):
        self.call("receive", "trial", slot, instance, "uncertain", "answer", *args, ok=ok)

    def test_comparison(self):
        self.prep()
        self.assertNotEqual(self.read("sheets/R001.txt"), self.read("sheets/R002.txt"))
        for sheet in (self.trial / "sheets").iterdir():
            material = sheet.read_text(encoding="utf8")
            for word in ("PRIVATE", "UNSEEN", "original"):
                self.assertNotIn(word, material)
            for word in ("At six", "At eight"):
                self.assertIn(word, material)
        self.assertEqual(self.call("report", "trial").count("PENDING"), 2)

    def test_single(self):
        self.prep(count="3", single=True)
        sides = []
        for p in (self.trial / "sheets").iterdir():
            s = p.read_text(encoding="utf8")
            self.assertEqual(("At six" in s) + ("At eight" in s), 1)
            sides.append("At six" in s)
        self.assertIn(sum(sides), (1, 2))

    def test_missing_overlapping_and_unchanged(self):
        self.plan.update(piece="AAA", span="ZZ")
        self.prep(ok=False)
        self.plan.update(span="AA")
        self.prep(ok=False)
        self.plan.update(span="AAA", replacement="AAA")
        self.prep(ok=False)
        self.plan.update(replacement="B", prediction=" ")
        self.prep(ok=False)
        self.assertFalse(self.trial.exists())

    def test_unique_span_cut(self):
        self.plan.update(replacement="")
        self.prep()
        self.assertIn(" the sign went dark.", self.read("sheets/R001.txt"))

    def test_copy_and_reply(self):
        self.prep()
        self.add("R001", "anon", "--copy", "trial/sheets/R001.txt")
        self.add("R002", "other", "--copy", "trial/sheets/R001.txt")
        out = self.call("report", "trial")
        self.assertIn("copy differs", out)
        self.assertIn("copy matches", out)
        r = json.loads(self.read("returns/R001.json"))
        self.assertEqual(r["reply"], self.note)

    def test_collision(self):
        self.prep()
        self.add()
        self.add(ok=False)
        self.add("R002", "anon", ok=False)
        self.prep(ok=False)
        self.assertIn("copy unverified", self.call("report", "trial"))

    def test_forecast_and_misplaced_receipt(self):
        self.prep()
        self.add()
        receipt = self.trial / "returns/R001.json"
        key = self.trial / "key.json"
        k = json.loads(self.read("key.json"))
        k["plan"]["prediction"] = "A different prediction"
        key.write_text(json.dumps(k), encoding="utf8")
        self.call("report", "trial", ok=False)
        self.prep("new")
        (self.root / "new/returns/R001.json").write_bytes(receipt.read_bytes())
        self.call("report", "new", ok=False)

    def test_changed_sheet(self):
        self.prep()
        (self.trial / "sheets/R001.txt").write_bytes(b"changed")
        self.call("report", "trial", ok=False)

    def test_changed_answer(self):
        self.prep()
        self.add()
        r = json.loads(self.read("returns/R001.json"))
        r["reply"] = "changed"
        (self.trial / "returns/R001.json").write_text(json.dumps(r), encoding="utf8")
        self.call("report", "trial", ok=False)

    def test_empty_response_pending(self):
        self.prep()
        (self.root / "answer").write_bytes(b"\n")
        self.add(ok=False)
        self.assertEqual(self.call("report", "trial").count("PENDING"), 2)


if __name__ == "__main__":
    unittest.main()
