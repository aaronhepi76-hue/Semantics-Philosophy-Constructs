"""Freeze both transmissions and earlier activity before any further example."""
from hashlib import sha256
import json
from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from prepare import present, read, further, encode
from receiving import Comparison, Intervals, ports

TAILS = ("CBCA", "CCBA")
MEMORY = ("three", "runs")


def state(lower):
    # Examiner only. There are no reads of these descriptions by the recipients.
    if lower.table.memory == "three":
        return [sorted(s) for s in lower.table.state[4]]
    n, counts = lower.table.state[4]
    assert n == 3
    return {str(k): v for k, v in sorted(counts.items())}


def before(tail, kind, keep=True):
    m, first, raw = present("JJ", (4, 5), kind)
    c, a = Comparison(keep), Intervals(keep)
    contacts = list(raw)
    messages = []
    for letter in "." + tail:
        if letter == ".":
            acts = first
        else:
            r, sig = read(further(4, letter))
            contacts.append(sig)
            m.example(r)
            acts = m.cycle()
        primary, extra = ports(m, acts)
        messages.append(dict(delivered=[primary, extra], marks=[c.accept(primary), a.accept(extra)],
                             control=[acts[1].deposits, acts[0].tick, acts[1].tick]))
    snapshot = dict(contacts=contacts, cycles=messages, private_table=state(m),
                    later_stores=[c.repeat(), a.repeat()])
    return m, c, a, snapshot


def freeze():
    records = {kind+"-"+tail: before(tail, kind)[-1] for tail in TAILS for kind in MEMORY}
    for name in ("cycles", "later_stores"):
        assert len({encode(r[name]) for r in records.values()}) == 1
    assert records["three-CBCA"]["contacts"] != records["three-CCBA"]["contacts"]
    for kind in MEMORY:
        assert records[kind+"-CBCA"]["private_table"] != records[kind+"-CCBA"]["private_table"]
    return encode(records)


def check():
    data = (ROOT/"before.json").read_bytes()
    assert sha256(data).hexdigest() == (ROOT/"before.sha256").read_text().split()[0]
    assert data == freeze()
    return json.loads(data)


if __name__ == "__main__":
    if not __debug__ or sys.argv[1:] not in ([], ["--record"]):
        raise SystemExit("Use assertions and no arguments to repeat.")
    if sys.argv[1:]:
        data = freeze()
        with (ROOT/"before.json").open("xb") as f:
            f.write(data)
        with (ROOT/"before.sha256").open("x") as f:
            f.write(sha256(data).hexdigest()+"  before.json\n")
    frozen = check()
    print("All four paths agree on the previous messages and later marks.")
    print(frozen["three-CBCA"]["later_stores"])
    print("Earlier lower records differ in both implementations.")
