import hashlib as store_hashlib
import json as store_json
import os as store_os
import tempfile as store_tempfile
from datetime import datetime as store_datetime, timezone as store_timezone
from pathlib import Path as store_path


def store_now():
    return store_datetime.now(store_timezone.utc).isoformat(timespec="seconds")


def store_bytes(obj):
    return store_json.dumps(obj, allow_nan=False, separators=(",", ":")).encode("utf-8")


def store_publish(path, data):
    # The rename is the commit point. A stranded .tmp is never a part.
    with store_tempfile.NamedTemporaryFile(dir=path.parent, suffix=".tmp", delete=False) as f:
        temp = store_path(f.name)
        f.write(data)
        f.flush()
        store_os.fsync(f.fileno())
    if temp.read_bytes() != data:
        raise OSError(f"Temporary write failed verification: {temp}")
    store_os.replace(temp, path)
    if path.read_bytes() != data:
        raise OSError(f"Published write failed verification: {path}. Reopen the store.")


class VideoStore:
    """One writer per dedicated folder. Only verified parts determine recovery."""

    def __init__(self, folder, study_id, validate, device):
        if type(study_id) is not str or not study_id.strip() or type(device) is not dict:
            raise ValueError("Expected a study ID and device dictionary")
        self.folder = store_path(folder)
        self.folder.mkdir(parents=True, exist_ok=True)
        self._live = self.folder / "Ada-video-live.json"
        self._study, self._validate, self._device = study_id, validate, device
        self.pieces, self._parts, self._digest = [], [], None
        for path in self._files():
            if path.is_symlink() or not path.is_file():
                raise ValueError(f"Unexpected journal entry: {path}")
            data = path.read_bytes()
            expected, digest = self._name(data)
            if path != expected:
                raise ValueError(f"Gap, fork, damage or foreign file: {path}")
            self._accept(path, digest, self._check(data))

    @property
    def head(self):
        return self._digest and self._digest[:16]

    def _files(self):
        return sorted(p for p in self.folder.iterdir() if p != self._live and p.suffix != ".tmp")

    def _name(self, data):
        digest = store_hashlib.sha256(data).hexdigest()
        return self.folder / f"part-{len(self._parts):03d}-{digest}.json", digest

    def _check(self, data):
        part = store_json.loads(data)
        if (type(part) is not dict or set(part) != {"format", "study_id", "previous", "utc", "device", "pieces"}
                or part["format"] != "ada-video-1" or part["study_id"] != self._study
                or part["previous"] != self._digest or type(part["device"]) is not dict
                or type(part["utc"]) is not str or store_bytes(part) != data):
            raise ValueError("Incompatible study, format or journal chain")
        batch = part["pieces"]
        if type(batch) is not list or not batch:
            raise ValueError("A part needs at least one piece")
        for i, piece in enumerate(batch, len(self.pieces)):
            if (i >= 256 or type(piece) is not dict or type(piece.get("id")) is not int
                    or piece["id"] != i):
                raise ValueError(f"Expected consecutive piece {i} in range 0..255")
            self._validate(piece)
        return batch

    def _accept(self, path, digest, batch):
        self._parts.append(path)
        self._digest = digest
        self.pieces.extend(batch)

    def _publish(self, path, data):
        if self._files() != self._parts:
            raise RuntimeError("Journal changed. Stop other writers and reopen the store.")
        store_publish(path, data)

    def commit(self, pending):
        if type(pending) is not list:
            raise ValueError("Expected a list of pieces")
        data = store_bytes(dict(format="ada-video-1", study_id=self._study, previous=self._digest,
                                utc=store_now(), device=self._device, pieces=pending))
        batch = self._check(data)
        path, digest = self._name(data)
        self._publish(path, data)
        self._accept(path, digest, batch)

    def snapshot(self, info):
        journal = dict(study_id=self._study, head=self.head, pieces=len(self.pieces),
                       utc=store_now(), device=self._device)
        report = dict(info, journal=journal)
        self._publish(self._live, store_bytes(report))
        return report
