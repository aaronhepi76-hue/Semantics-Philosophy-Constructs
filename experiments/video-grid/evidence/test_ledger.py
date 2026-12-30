"""Local filesystem checks, with one writer and a pure piece validator.

For interruptions immediately before/after rename, reopening should yield the
old/full batch respectively. A stale report must never supply progress. A
damaged, out-of-order or incompatible part must stop replay before any append.
"""

import hashlib
import json
import os
import tempfile
import unittest
from datetime import datetime, timedelta
from pathlib import Path
from unittest.mock import patch

from ledger import VideoStore


def piece(i):
    return {"id": i, "value": [f"frame {i}"]}


def validate(p):
    if p != piece(p["id"]):
        raise ValueError("Invalid content")


class LedgerTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(dir=Path(__file__).parent)
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name) / "v1"
        self.live = self.folder / "Ada-video-live.json"
        self.store = self.open()

    def open(self, study="test", device="CPU", check=validate):
        return VideoStore(self.folder, study, check, {"type": device})

    def parts(self):
        return sorted(self.folder.glob("part-*.json"))

    def rewrite(self, index, **changes):
        path = self.parts()[index]
        record = json.loads(path.read_bytes())
        record.update(changes)
        data = json.dumps(record, separators=(",", ":")).encode()
        path.write_bytes(data)
        path.rename(self.folder / f"part-{index:03d}-{hashlib.sha256(data).hexdigest()}.json")

    def test_bootstrap_restart_and_device_change(self):
        self.assertEqual((self.open().pieces, self.store.head), ([], None))
        pending = [piece(0), piece(1)]
        self.store.commit(pending)
        pending[0]["value"].clear()
        self.assertEqual(self.store.pieces[0], piece(0))
        first, = self.parts()
        original = first.read_bytes()
        digest = hashlib.sha256(original).hexdigest()
        self.assertEqual(self.store.head, digest[:16])
        second = self.open(device="GPU")
        self.assertEqual(second.head, self.store.head)
        second.commit([piece(2)])
        self.assertEqual(first.read_bytes(), original)
        _, last = self.parts()
        self.assertEqual(json.loads(last.read_bytes())["previous"], digest)
        self.assertEqual(json.loads(last.read_bytes())["device"], {"type": "GPU"})
        self.assertEqual(self.open().pieces, list(map(piece, range(3))))

    def test_stale_broken_and_new_snapshot(self):
        self.store.snapshot({"results": []})
        self.store.commit([piece(0)])
        self.assertEqual(self.open().pieces, [piece(0)])
        self.live.write_bytes(b"broken")
        (self.folder / "crash.tmp").write_bytes(b"partial")
        reopened = self.open()
        self.assertEqual(reopened.pieces, [piece(0)])
        info = {"results": ["ok"]}
        reopened.snapshot(info)
        report = json.loads(self.live.read_bytes())
        journal = report.pop("journal")
        self.assertEqual(report, info)
        self.assertEqual(datetime.fromisoformat(journal.pop("utc")).utcoffset(), timedelta(0))
        self.assertEqual(journal, {"study_id": "test", "pieces": 1, "head": reopened.head,
                                   "device": {"type": "CPU"}})

    def test_bad_digest(self):
        self.store.commit([piece(0)])
        part, = self.parts()
        part.write_bytes(part.read_bytes().replace(b"CPU", b"GPU"))
        with self.assertRaises(ValueError):
            self.open()

    def test_failed_verification_preserves_existing_snapshot(self):
        self.store.snapshot({"results": []})
        original = self.live.read_bytes()
        with patch.object(Path, "read_bytes", return_value=b"damaged"), self.assertRaises(OSError):
            self.store.snapshot({"results": ["changed"]})
        self.assertEqual(self.live.read_bytes(), original)
        self.assertEqual(self.open().pieces, [])

    def test_unrelated_file_blocks_startup(self):
        (self.folder / "other-study.json").write_bytes(b"{}")
        with self.assertRaises(ValueError):
            self.open()

    def test_missing_middle(self):
        for i in range(3):
            self.store.commit([piece(i)])
        self.parts()[1].unlink()
        with self.assertRaises(ValueError):
            self.open()

    def test_fork_and_duplicate(self):
        self.store.commit([piece(0)])
        part, = self.parts()
        other = part.read_bytes().replace(b"CPU", b"GPU")
        (self.folder / f"part-000-{hashlib.sha256(other).hexdigest()}.json").write_bytes(other)
        with self.assertRaises(ValueError):
            self.open()
        with self.assertRaises(RuntimeError):
            self.store.commit([piece(1)])

    def test_stale_writer_and_wrong_study(self):
        stale = self.open()
        self.store.commit([piece(0)])
        with self.assertRaises(RuntimeError):
            stale.commit([piece(0)])
        with self.assertRaises(ValueError):
            self.open("unrelated")
        self.assertEqual(len(self.parts()), 1)

    def test_invalid_appends_are_atomic(self):
        self.store.commit([piece(0)])
        head = self.store.head
        for bad in ([], [piece(0)], [piece(2)], [piece(True)], [piece(1.0)], [{}], [None],
                    [piece(1), piece(1)], [piece(1), {"id": 2}], (piece(1),)):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                self.store.commit(bad)
        self.assertEqual((self.store.pieces, self.store.head), ([piece(0)], head))
        self.assertEqual(len(self.parts()), 1)
        self.store.commit(list(map(piece, range(1, 256))))
        with self.assertRaises(ValueError):
            self.store.commit([piece(256)])
        self.assertEqual(len(self.open().pieces), 256)

    def test_replay_requires_valid_content_format_and_chain(self):
        self.store.commit([piece(0)])
        self.store.commit([piece(1)])
        for changes in ({"previous": None}, {"format": "ada-video-2"}, {"pieces": [piece(0)]},
                        {"pieces": [{"id": 1}]}):
            self.rewrite(1, **changes)
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                self.open()
            self.rewrite(1, previous=hashlib.sha256(self.parts()[0].read_bytes()).hexdigest(),
                         format="ada-video-1", pieces=[piece(1)])
        self.assertEqual(len(self.open().pieces), 2)

    def test_interruption_before_and_after_rename(self):
        self.store.commit([piece(0)])
        batch = [piece(1), piece(2)]
        with patch("os.replace", side_effect=OSError), self.assertRaises(OSError):
            self.store.commit(batch)
        self.assertEqual(self.open().pieces, [piece(0)])
        replace = os.replace

        def interrupted(a, b):
            replace(a, b)
            raise OSError("Interrupted immediately after rename")

        with patch("os.replace", side_effect=interrupted), self.assertRaises(OSError):
            self.store.commit(batch)
        self.assertEqual(self.open().pieces, [piece(0)] + batch)
        with self.assertRaises(RuntimeError):
            self.store.commit(batch)


if __name__ == "__main__":
    unittest.main()
