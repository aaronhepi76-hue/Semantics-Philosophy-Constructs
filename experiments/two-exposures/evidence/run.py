"""Reproduce the finite records without changing the supplied copies."""
from pathlib import Path
from evidence import study
from histories import history_study
from movement import movement_study
from recording import save
from verify import verify

ROOT = Path(__file__).resolve().parent


def main():
    out = ROOT / "replay"
    records = {**study(), **history_study(), **movement_study()}
    save(records, out)
    verify(out)
    original = ROOT / "records"
    for name in records:
        if (original / name).read_bytes() != (out / name).read_bytes():
            raise ValueError("Mismatch in " + name)
    print("All", len(records), "files agree byte for byte with the supplied records.")


if __name__ == "__main__":
    main()
