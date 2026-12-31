"""Offline check with a single writer and local rename semantics.

An interruption before rename should expose the old prefix and one just
after it should expose the new prefix. No live summary supplies a piece.
Replaying a damaged or competing history would refute the recovery claim.
"""

import errno
import hashlib
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
from journal import DetailStore, read_detail_snapshot


def piece(i):
    return {"id": i, "frames": [str(i), i + 1]}


def check(p):
    if p != piece(p["id"]):
        raise ValueError("Invalid frames")


def encoded(doc):
    return (json.dumps(doc, allow_nan=False, indent=2) + "\n").encode()


def rewrite(data, live=False, **changes):
    # Simulate a structurally wrong record carrying a correct checksum.
    doc = json.loads(data)
    fields = doc["journal"] if live else doc
    fields.update(changes)
    del fields["sha256"]
    fields["sha256"] = hashlib.sha256(encoded(doc)).hexdigest()
    return encoded(doc)


class Recovery(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.folder = self.root / "survey" / "run"
        self.live = self.folder / "Ada-arrivals-live.json"
        self.store = self.open()

    def open(self, study="test", total=512, validate=check, device="CPU"):
        return DetailStore(self.folder, study, total, validate, {"device": device})

    def parts(self):
        return sorted(self.folder.glob("part-*.json"))

    def test_replay_on_another_device(self):
        self.assertEqual((self.store.head, self.store.pieces), (None, []))
        todo = [piece(0), piece(1)]
        self.store.commit(todo)
        todo[0]["frames"].clear()
        self.assertEqual(self.store.pieces[0], piece(0))
        first, = self.parts()
        saved = first.read_bytes()
        obj = json.loads(saved)
        self.assertEqual(obj.pop("sha256"), self.store.head)
        self.assertEqual(self.store.head, hashlib.sha256(encoded(obj)).hexdigest())
        self.assertIsNone(obj["previous"])
        seen = []
        resumed = self.open(device="GPU", validate=seen.append)
        resumed.commit([piece(2)])
        self.assertEqual(seen, list(map(piece, range(3))))
        self.assertEqual(first.read_bytes(), saved)
        last = json.loads(self.parts()[1].read_bytes())
        self.assertEqual(last["previous"], self.store.head)
        self.assertEqual(last["device"], {"device": "GPU"})
        self.assertEqual(self.open().pieces, seen)

    def test_invalid_parameters_and_batches(self):
        for args in [("", 2), (3, 2), ("test", 0), ("test", 1.0), ("test", True), ("test", 1, None)]:
            with self.assertRaises(ValueError):
                self.open(*args)
        self.store.commit([piece(0)])
        head = self.store.head
        for bad in ([], [piece(0)], [piece(2)], [piece(True)], [piece(1.0)], [{}], [None],
                    [piece(1), piece(1)], [piece(1), {"id": 2}], (piece(1),)):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                self.store.commit(bad)
        self.assertEqual((self.store.pieces, self.store.head), ([piece(0)], head))
        self.store.commit(list(map(piece, range(1, 512))))
        with self.assertRaises(ValueError):
            self.store.commit([piece(512)])
        self.assertEqual(len(self.open().pieces), 512)

    def test_stale_and_current_live(self):
        self.store.snapshot({"status": "ready"})
        self.store.commit([piece(0)])
        restarted = self.open()
        self.assertEqual(restarted.pieces, [piece(0)])
        report = restarted.snapshot({"status": "paused"})
        self.assertEqual(read_detail_snapshot(self.live, "test", 512), report)
        report["journal"]["device"].clear()
        restarted.commit([piece(1), piece(2)])
        self.assertEqual(json.loads(self.parts()[1].read_bytes())["device"], {"device": "CPU"})
        recovered = self.open()
        current = recovered.snapshot({"status": "running"})
        self.assertEqual(json.loads(self.live.read_bytes()), current)
        self.assertEqual(current["journal"]["pieces"], 3)
        self.assertEqual(current["journal"]["head"], recovered.head)
        self.assertEqual(current["journal"]["parts"], 2)

    def test_bad_live_is_preserved(self):
        self.store.commit([piece(0)])
        self.store.snapshot({"status": "running"})
        saved = self.live.read_bytes()
        for bad in (b"broken", b"{}", saved.replace(b"running", b"paused"),
                    rewrite(saved, True, study_id="foreign"), rewrite(saved, True, total=256),
                    rewrite(saved, True, head="f"*64), rewrite(saved, True, pieces=True)):
            self.live.write_bytes(bad)
            with self.assertRaises(ValueError):
                self.open()
            with self.assertRaises(RuntimeError):
                self.store.snapshot({"status": "paused"})
            self.assertEqual(self.live.read_bytes(), bad)

    def test_changed_study_or_size(self):
        self.store.commit([piece(0)])
        for args in [("different",), ("test", 1024)]:
            with self.assertRaisesRegex(ValueError, "Different study"):
                self.open(*args)

    def test_fork_with_equal_coverage(self):
        self.store.commit([piece(0)])
        self.store.snapshot({"status": "paused"})
        file, = self.parts()
        file.write_bytes(rewrite(file.read_bytes(), device={"device": "GPU"}))
        with self.assertRaisesRegex(ValueError, "different history"):
            self.open()

    def test_missing_middle_and_truncated_end(self):
        for i in range(3):
            self.store.commit([piece(i)])
        self.store.snapshot({"status": "running"})
        _, middle, last = self.parts()
        data = middle.read_bytes()
        middle.unlink()
        with self.assertRaisesRegex(ValueError, "Gap"):
            self.open()
        middle.write_bytes(data)
        last.unlink()
        with self.assertRaisesRegex(ValueError, "ahead"):
            self.open()

    def test_checksum_and_resealed_bad_records(self):
        self.store.commit([piece(0)])
        self.store.commit([piece(1)])
        path = self.parts()[1]
        saved = path.read_bytes()
        bad = [saved[:-1], saved.replace(b"CPU", b"GPU")]
        for changes in ({"part": True}, {"previous": None}, {"format": "other"},
                        {"pieces": [piece(0)]}, {"pieces": [{"id": 1}]}, {"utc": "yesterday"}):
            bad.append(rewrite(saved, **changes))
        for data in bad:
            path.write_bytes(data)
            with self.assertRaises(ValueError):
                self.open()
            with self.assertRaises((RuntimeError, ValueError)):
                self.store.commit([piece(2)])
        path.write_bytes(saved)
        self.assertEqual(self.open().pieces, [piece(0), piece(1)])

    def test_foreign_files_duplicates_and_links(self):
        self.store.commit([piece(0)])
        first, = self.parts()
        for name in ["other.json", first.stem + " (1).json"]:
            other = self.folder / name
            other.write_bytes(first.read_bytes())
            with self.assertRaisesRegex(ValueError, "fork or foreign"):
                self.open()
            other.unlink()
        outside = self.root / "unrelated"
        outside.write_text("keep")
        self.live.symlink_to(outside)
        with self.assertRaises(ValueError):
            self.open()
        with self.assertRaises(ValueError):
            self.store.snapshot({})
        self.assertEqual(outside.read_text(), "keep")

    def test_stale_writer(self):
        stale = self.open()
        self.store.commit([piece(0)])
        with self.assertRaises(RuntimeError):
            stale.commit([piece(0)])
        with self.assertRaises(RuntimeError):
            stale.snapshot({})
        self.assertEqual(len(self.parts()), 1)

    def interrupt(self, write, after):
        replace = os.replace

        def interrupted(src, dst):
            if after:
                replace(src, dst)
            raise KeyboardInterrupt

        with patch("os.replace", side_effect=interrupted), self.assertRaises(KeyboardInterrupt):
            write()

    def test_interrupt_part(self):
        self.store.commit([piece(0)])
        batch = [piece(1), piece(2)]
        self.interrupt(lambda: self.store.commit(batch), False)
        tmp, = self.folder.glob("*.tmp")
        tmp.write_bytes(b"{")
        recovered = self.open()
        self.assertEqual(recovered.pieces, [piece(0)])
        self.interrupt(lambda: recovered.commit(batch), True)
        with self.assertRaisesRegex(RuntimeError, "Reopen"):
            recovered.commit(batch)
        self.assertEqual(self.open().pieces, [piece(0)] + batch)
        self.assertEqual(tmp.read_bytes(), b"{")

    def test_interrupt_live(self):
        self.store.snapshot({"status": "ready"})
        self.store.commit([piece(0)])
        self.interrupt(lambda: self.store.snapshot({"status": "running"}), False)
        self.assertEqual(json.loads(self.live.read_bytes())["status"], "ready")
        restarted = self.open()
        self.assertEqual(restarted.pieces, [piece(0)])
        self.interrupt(lambda: restarted.snapshot({"status": "paused"}), True)
        self.assertEqual(json.loads(self.live.read_bytes())["status"], "paused")
        self.assertEqual(self.open().pieces, [piece(0)])

    def test_write_verification_and_sync(self):
        with patch("os.fsync", side_effect=OSError(errno.ENOTSUP, "unsupported")):
            self.store.snapshot({"status": "ready"})
        saved = self.live.read_bytes()
        actual = Path.read_bytes

        def damaged(path):
            return b"broken" if path.suffix == ".tmp" else actual(path)

        with patch.object(Path, "read_bytes", damaged), self.assertRaisesRegex(OSError, "Temporary"):
            self.store.snapshot({"status": "running"})
        self.assertEqual(self.live.read_bytes(), saved)
        with patch("os.fsync", side_effect=OSError(errno.EIO, "error")), self.assertRaises(OSError):
            self.open().commit([piece(0)])
        self.assertEqual(self.open().pieces, [])

    def test_destination_changed_during_write(self):
        actual = Path.read_bytes

        def collision(path):
            if path.suffix == ".tmp":
                self.live.write_bytes(b"foreign")
            return actual(path)

        with patch.object(Path, "read_bytes", collision), self.assertRaisesRegex(RuntimeError, "Destination"):
            self.store.snapshot({"status": "ready"})
        self.assertEqual(self.live.read_bytes(), b"foreign")

    def test_damage_after_rename(self):
        replace = os.replace

        def damaged(src, dst):
            replace(src, dst)
            Path(dst).write_bytes(b"broken")

        with patch("os.replace", side_effect=damaged), self.assertRaisesRegex(OSError, "Published"):
            self.store.commit([piece(0)])
        with self.assertRaisesRegex(RuntimeError, "Reopen"):
            self.store.commit([piece(0)])
        with self.assertRaisesRegex(ValueError, "Cannot recover"):
            self.open()

    def test_constant_directory_checks_and_final_recheck(self):
        store = self.open(total=16)
        with patch.object(Path, "iterdir", side_effect=AssertionError("Unneeded directory scan")):
            for i in range(16):
                store.commit([piece(i)])
                if i < 15:
                    store.snapshot({"status": "running"})
        saved = self.live.read_bytes()
        self.parts()[0].write_bytes(b"broken")
        with self.assertRaises(ValueError):
            store.snapshot({"status": "complete"})
        self.assertEqual(self.live.read_bytes(), saved)


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(Recovery)
    tests = [case.id().split(".")[-1] for case in suite]
    result = unittest.TestResult()
    suite.run(result)
    if not result.wasSuccessful():
        for case, message in result.errors + result.failures:
            print(case, message, file=sys.stderr)
        raise SystemExit(1)
    print(json.dumps({"passed": result.testsRun, "checks": tests}, indent=2))
