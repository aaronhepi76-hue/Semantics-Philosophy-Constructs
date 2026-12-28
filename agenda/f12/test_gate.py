"""Offline operator tests only. No real approvals or agent calls."""
import base64
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
from datetime import datetime
from pathlib import Path

SOURCE = Path(__file__).resolve().parent
ROLES = {letter + digit for letter in "ABCD" for digit in "123"}
COMMIT = "a" * 40


def digest(data):
    return hashlib.sha256(data).hexdigest()


class GateTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.kit = self.root / "kit"
        self.kit.mkdir()
        self.state = self.root / "state"
        self.ready = self.state / "ready.json"
        self.packet = self.state / "dispatch"
        self.permit = self.root / "fixture.json"
        self.key = self.root / "test.pem"
        for row in (SOURCE / "SHA256SUMS").read_text().splitlines():
            check, name = row.split("  ")
            self.assertEqual(Path(name).name, name)
            self.assertEqual(check, digest((SOURCE / name).read_bytes()))
            shutil.copyfile(SOURCE / name, self.kit / name)
        subprocess.run(["openssl", "genpkey", "-algorithm", "ED25519",
                        "-out", self.key], check=True)
        subprocess.run(["openssl", "pkey", "-in", self.key, "-pubout",
                        "-out", self.kit / "approval.pub"], check=True)
        self.repin()

    def repin(self):
        checks = "".join(f"{digest(p.read_bytes())}  {p.name}\n"
                         for p in sorted(self.kit.iterdir()) if p.name != "SHA256SUMS")
        (self.kit / "SHA256SUMS").write_bytes(checks.encode())
        self.pin = digest(checks.encode())

    def call(self, *args, ok=True):
        cmd = [sys.executable, "-ISB", self.kit / "gate.py", *args]
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=10)
        self.assertEqual(result.returncode == 0, ok, result.stdout + result.stderr)
        if not ok:
            self.assertIn("STOP", result.stderr)

    def prepare(self, limit=13, units="total", busy=0, controls="yes", ok=True):
        self.live = ["--units", units, "--controls", controls]
        if limit is not None:
            self.live.extend(["--limit", str(limit)])
        if busy is not None:
            self.live.extend(["--busy", str(busy)])
        self.call("prepare", self.state, COMMIT, self.pin, *self.live, "--basis",
                  "Synthetic capacity for this offline test", ok=ok)
        self.assertFalse(self.packet.exists())
        if ok:
            return json.loads(self.ready.read_bytes())

    def sign_fixture(self, offset=0):
        issued = int(time.time()) + offset
        message = self.root / "message"
        content = ("F12-1/r1\n12 direct first passes and one fixed peer review each, once\n"
                   f"{digest(self.ready.read_bytes())}\n{issued}\n1200\n3600\n")
        message.write_bytes(content.encode())
        sig = subprocess.check_output(["openssl", "pkeyutl", "-sign", "-rawin",
                                       "-in", message, "-inkey", self.key])
        self.permit.write_text(json.dumps(dict(issued=issued,
                              signature=base64.b64encode(sig).decode())))

    def start(self, ok=False):
        self.call("start", self.state, self.permit, *self.live, ok=ok)

    def test_capacity(self):
        for limit, units, busy, controls, free, status in [
                (4, "total", 0, "yes", 3, "BLOCKED"),
                (12, "total", 0, "yes", 11, "BLOCKED"),
                (13, "total", 1, "yes", 11, "BLOCKED"),
                (12, "workers", 0, "yes", 12, "READY"),
                (13, "total", 0, "yes", 12, "READY"),
                (16, "workers", 1, "yes", 15, "READY"),
                (None, "unknown", None, "unknown", None, "UNVERIFIED"),
                (13, "unknown", 0, "yes", None, "UNVERIFIED"),
                (13, "total", None, "yes", None, "UNVERIFIED"),
                (13, "total", 0, "no", 12, "BLOCKED"),
                (13, "total", 0, "unknown", 12, "UNVERIFIED")]:
            with self.subTest(limit=limit, units=units, busy=busy, controls=controls):
                r = self.prepare(limit, units, busy, controls)
                self.assertEqual((r["free_workers"], r["status"], r["launched"]),
                                 (free, status, 0))
                if status != "READY":
                    self.sign_fixture()
                    self.start()
                self.assertEqual(list(self.state.iterdir()), [self.ready])
                self.ready.unlink()
                self.state.rmdir()

    def test_negative_count_and_duplicate_setup(self):
        self.prepare(busy=-1, ok=False)
        first = self.prepare()
        self.prepare(ok=False)
        self.assertEqual(first, json.loads(self.ready.read_bytes()))

    def test_wrong_pin_and_modified_kit(self):
        good = self.pin
        self.pin = "0" * 64
        self.prepare(ok=False)
        self.pin = good
        self.prepare()
        self.sign_fixture()
        (self.kit / "problem.txt").write_text("changed")
        self.start()
        self.assertFalse(self.packet.exists())

    def test_duplicate_role(self):
        path = self.kit / "roles.json"
        rows = json.loads(path.read_bytes())
        rows[1] = rows[0]
        path.write_text(json.dumps(rows))
        self.repin()
        self.prepare(ok=False)

    def test_missing_invalid_and_stale_permissions(self):
        self.prepare()
        self.start()
        self.permit.write_text('{"issued":0,"signature":"invalid!"}')
        self.start()
        for offset in [-2410, 90]:
            self.sign_fixture(offset=offset)
            self.start()
        self.sign_fixture()
        r = json.loads(self.ready.read_bytes())
        for field in ("window", "commit", "basis", "run"):
            changed = dict(r, **{field: "another"})
            self.ready.write_text(json.dumps(changed, sort_keys=True, indent=2) + "\n")
            self.start()
        self.assertFalse(self.packet.exists())

    def test_conditions_change(self):
        self.prepare()
        self.sign_fixture()
        self.live[-1] = "1"
        self.start()
        self.assertFalse(self.packet.exists())

    def test_one_dispatch_and_deadlines(self):
        self.prepare()
        self.sign_fixture()
        self.start(ok=True)
        original = {p.name: p.read_bytes() for p in self.packet.iterdir()}
        self.assertEqual(set(original), {i + ".txt" for i in ROLES} | {"timing.json", "ledger.json"})
        ledger = json.loads(original["ledger.json"])
        self.assertEqual(set(ledger), ROLES)
        self.assertEqual({v["review_of"] for v in ledger.values()}, ROLES)
        for role, entry in ledger.items():
            self.assertEqual(entry["state"], "queued")
            self.assertIsNone(entry["owner"])
            self.assertEqual(entry["review_of"], dict(A="D", B="A", C="B", D="C")[role[0]] + role[1])
        times = {k: datetime.fromisoformat(v) for k, v in
                 json.loads(original["timing.json"]).items()}
        for milestone, minutes in [("overlap_by", 2), ("first_by", 12), ("review_by", 17),
                                   ("stop_workers_by", 18), ("close_by", 20)]:
            self.assertEqual((times[milestone] - times["start"]).total_seconds(), minutes * 60)
        self.assertLessEqual(times["close_by"], times["absolute_limit"])
        jobs = json.loads((self.kit / "roles.json").read_bytes())
        for row in jobs:
            text = original[row["id"] + ".txt"].decode()
            self.assertIn((self.kit / "problem.txt").read_text(), text)
            self.assertEqual([r["id"] for r in jobs if r["job"] in text], [row["id"]])
        self.start()
        self.assertEqual(original, {p.name: p.read_bytes() for p in self.packet.iterdir()})


if __name__ == "__main__":
    unittest.main(verbosity=2)
