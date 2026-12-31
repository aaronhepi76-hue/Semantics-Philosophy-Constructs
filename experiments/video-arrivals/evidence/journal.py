"""One-writer restart journal for the detailed movie study. Adapted from video-grid."""

import errno as _detail_errno
import hashlib as _detail_hash
import json as _detail_json
import os as _detail_os
import stat as _detail_stat
import tempfile as _detail_temp
from datetime import datetime as _detail_date, timezone as _detail_zone
from pathlib import Path as _detail_path


def _detail_bytes(doc):
    return (_detail_json.dumps(doc, allow_nan=False, indent=2) + "\n").encode("utf-8")


def _detail_seal(doc, live=False):
    meta = doc["journal"] if live else doc
    meta["sha256"] = _detail_hash.sha256(_detail_bytes(doc)).hexdigest()
    return _detail_bytes(doc)


def _detail_read(path):
    try:
        mode = path.lstat().st_mode
    except FileNotFoundError:
        return None
    if not _detail_stat.S_ISREG(mode):
        raise ValueError(f"Expected a regular journal file at {path}")
    return path.read_bytes()


def _detail_decode(data, study_id, total, live=False):
    if data is None:
        raise ValueError("Missing journal document. Check Drive sync.")
    doc = _detail_json.loads(data)
    if type(doc) is not dict:
        raise ValueError("Expected a journal dictionary")
    meta = doc.get("journal") if live else doc
    common = {"format", "study_id", "total", "device", "utc", "pieces", "sha256"}
    fields = common | ({"head", "parts"} if live else {"previous", "part"})
    if type(meta) is not dict or set(meta) != fields:
        raise ValueError("Unrecognised journal document")
    digest = meta.pop("sha256")
    if _detail_seal(doc, live) != data or meta["sha256"] != digest:
        raise ValueError("Damaged journal document or wrong checksum")
    if (meta["format"] != "ada-arrivals-1" or meta["study_id"] != study_id
            or type(meta["total"]) is not int or meta["total"] != total):
        raise ValueError("Different study, format or total. Check the run folder.")
    if type(meta["device"]) is not dict or type(meta["utc"]) is not str:
        raise ValueError("Missing device or time")
    stamp = _detail_date.fromisoformat(meta["utc"])
    if stamp.tzinfo != _detail_zone.utc or stamp.isoformat(timespec="seconds") != meta["utc"]:
        raise ValueError("Expected a UTC timestamp")
    if live:
        n, k, head = meta["pieces"], meta["parts"], meta["head"]
        if (type(n) is not int or type(k) is not int or not 0 <= k <= n <= total
                or (k == 0 and (n or head is not None))
                or (k and (type(head) is not str or len(head) != 64
                           or any(c not in "0123456789abcdef" for c in head)))):
            raise ValueError("Invalid snapshot coverage or head")
    return doc


def read_detail_snapshot(path, study_id, total):
    """Check a standalone live file's integrity and identity. Use the folder to check continuity."""
    data = _detail_read(_detail_path(path))
    if data is None:
        raise FileNotFoundError(path)
    return _detail_decode(data, study_id, total, live=True)


class DetailStore:
    """Open one dedicated folder with DetailStore(folder, study_id, total, validate, device).

    Treat .pieces as read-only. It contains consecutive records starting at id 0.
    The pure callback validate(piece) raises for an unacceptable record.
    commit(pending) publishes one nonempty list as an immutable numbered part.
    snapshot(info) writes Ada-arrivals-live.json and returns info with added journal
    metadata. The full SHA-256 head identifies the last part, or None if empty.
    Each checksum covers the indented JSON with final newline, omitting the
    checksum field itself. The next part cites that checksum as its previous.

    Only parts advance progress. A snapshot may lag by any intact prefix. A
    snapshot beyond the chain indicates loss or incomplete Drive sync. Reopen
    after an interrupted write. Never run two writers or edit this directory.
    Checksums detect damage. External retention is needed to detect rollback
    of both the parts and all witnesses to their former extent.
    """

    def __init__(self, folder, study_id, total, validate, device):
        if (type(study_id) is not str or not study_id.strip() or type(total) is not int
                or total <= 0 or not callable(validate) or type(device) is not dict):
            raise ValueError("Expected a study ID, positive total, validator and device dictionary")
        self._study, self._total, self._validate = study_id, total, validate
        self._device = _detail_json.loads(_detail_bytes(device))
        self.folder = _detail_path(folder)
        self.folder.mkdir(parents=True, exist_ok=True)
        self._live = self.folder / "Ada-arrivals-live.json"
        self._stamp = self._directory()
        self._uncertain = False
        self.pieces, self._prefix = [], [(0, None)]
        for path in self._parts():
            if path != self._slot(self._count):
                raise ValueError(f"Gap, fork or foreign file at {path}. Check Drive sync.")
            try:
                self._accept(self._check(_detail_read(path)))
            except ValueError as exc:
                raise ValueError(f"Cannot recover {path.name}. {exc}") from exc
        self._live_data = _detail_read(self._live)
        if self._live_data is not None:
            try:
                meta = _detail_decode(self._live_data, study_id, total, live=True)["journal"]
            except ValueError as exc:
                raise ValueError(f"Cannot verify {self._live.name}. {exc}") from exc
            if meta["parts"] > self._count or meta["pieces"] > len(self.pieces):
                raise ValueError("Snapshot is ahead. Missing parts or incomplete Drive sync.")
            if (meta["pieces"], meta["head"]) != self._prefix[meta["parts"]]:
                raise ValueError("Snapshot refers to a different history. Check for a fork.")

    @property
    def head(self):
        return self._prefix[-1][1]

    @property
    def _count(self):
        return len(self._prefix) - 1

    def _directory(self):
        s = self.folder.lstat()
        if not _detail_stat.S_ISDIR(s.st_mode):
            raise ValueError("Expected a dedicated directory without a symbolic link")
        return s.st_dev, s.st_ino, s.st_mtime_ns

    def _slot(self, number):
        width = max(8, len(str(self._total - 1)))
        return self.folder / f"part-{number:0{width}d}-v1.json"

    def _parts(self):
        return sorted(p for p in self.folder.iterdir() if p != self._live
                      and not (p.name.endswith(".tmp") and not p.is_symlink() and p.is_file()))

    def _check(self, data):
        part = _detail_decode(data, self._study, self._total)
        if type(part["part"]) is not int or part["part"] != self._count or part["previous"] != self.head:
            raise ValueError("Broken part sequence or previous checksum")
        batch = part["pieces"]
        if type(batch) is not list or not batch:
            raise ValueError("A part needs a nonempty list of pieces")
        for i, p in enumerate(batch, self._prefix[-1][0]):
            if (i >= self._total or type(p) is not dict or type(p.get("id")) is not int
                    or p["id"] != i):
                raise ValueError(f"Expected consecutive piece {i} in range 0..{self._total - 1}")
            self._validate(p)
        if _detail_bytes(part) != data:
            raise ValueError("Validator changed the part")
        return part

    def _accept(self, part):
        self.pieces.extend(part["pieces"])
        self._prefix.append((len(self.pieces), part["sha256"]))

    def _guard(self, full):
        changed = "Journal changed. Stop other writers, check Drive sync and reopen."
        if self._uncertain:
            raise RuntimeError("Uncertain write. Reopen the journal before continuing.")
        stamp = self._directory()
        if (stamp[:2] != self._stamp[:2] or len(self.pieces) != self._prefix[-1][0]
                or _detail_read(self._live) != self._live_data
                or _detail_read(self._slot(self._count)) is not None):
            raise RuntimeError(changed)
        # Fixed next slot, current tip and live bytes in the ordinary case.
        # Recheck every part on directory changes and at the final report.
        if full or stamp != self._stamp:
            if self._parts() != [self._slot(i) for i in range(self._count)]:
                raise RuntimeError(changed)
            start = 0
        else:
            start = max(0, self._count - 1)
        for i in range(start, self._count):
            data = _detail_read(self._slot(i))
            if data is None or _detail_decode(data, self._study, self._total)["sha256"] != self._prefix[i+1][1]:
                raise RuntimeError(changed)

    def _publish(self, path, data):
        self._guard(path == self._live and len(self.pieces) == self._total)
        self._uncertain = True
        with _detail_temp.NamedTemporaryFile(dir=self.folder, suffix=".tmp", delete=False) as out:
            tmp = _detail_path(out.name)
            out.write(data)
            out.flush()
            try:
                _detail_os.fsync(out.fileno())
            except OSError as exc:
                # Some Drive mounts do not implement fsync. Verify both writes below.
                if exc.errno not in (_detail_errno.EINVAL, _detail_errno.ENOSYS, _detail_errno.ENOTSUP):
                    raise
        if tmp.read_bytes() != data:
            raise OSError(f"Temporary write failed verification at {tmp}")
        if _detail_read(path) != (self._live_data if path == self._live else None):
            raise RuntimeError(f"Destination changed at {path}. Reopen the journal.")
        _detail_os.replace(tmp, path)
        if _detail_read(path) != data:
            raise OSError(f"Published write failed verification at {path}. Reopen the journal.")
        self._stamp = self._directory()

    def _metadata(self):
        now = _detail_date.now(_detail_zone.utc).isoformat(timespec="seconds")
        return dict(format="ada-arrivals-1", study_id=self._study, total=self._total,
                    utc=now, device=self._device)

    def commit(self, pending):
        if type(pending) is not list:
            raise ValueError("Expected a list of pieces")
        data = _detail_seal(dict(self._metadata(), part=self._count, previous=self.head, pieces=pending))
        part = self._check(data)
        self._publish(self._slot(self._count), data)
        self._accept(part)
        self._uncertain = False

    def snapshot(self, info):
        if type(info) is not dict or "journal" in info:
            raise ValueError("Expected a report dictionary without a reserved journal key")
        meta = dict(self._metadata(), parts=self._count, pieces=len(self.pieces), head=self.head)
        data = _detail_seal(dict(info, journal=meta), live=True)
        report = _detail_decode(data, self._study, self._total, live=True)
        self._publish(self._live, data)
        self._live_data = data
        self._uncertain = False
        return report
