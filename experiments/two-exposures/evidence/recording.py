"""Deterministic, line-oriented records for this small study."""
import csv
import io
import json
from pathlib import Path


def serialise(name, rows):
    if name.endswith(".jsonl"):
        return "".join(json.dumps(row, separators=(",", ":")) + "\n" for row in rows)
    if name.endswith(".csv"):
        data = io.StringIO()
        writer = csv.DictWriter(data, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
        return data.getvalue()
    raise ValueError(name)


def save(files, folder):
    path = Path(folder)
    path.mkdir(exist_ok=True)
    for name, rows in files.items():
        data = serialise(name, rows).encode("utf-8")
        target = path / name
        if target.exists() and target.read_bytes() != data:
            raise ValueError(f"Records differ. Preserved {target}.")
        if not target.exists():
            target.write_bytes(data)
        print(name, len(rows))
