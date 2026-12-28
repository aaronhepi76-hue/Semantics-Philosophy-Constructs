"""Vary the test items and retain one digest per beginning. No act evaluation."""
from hashlib import sha256
from itertools import product
from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from apparatus import GAPS, ITEMS, LENGTHS, History, trial
from receiver import Register
from two_openings import Repeated, receive
from stage import acts, refs, signals, record


def batches():
    grid = list(product(GAPS, (0,1), LENGTHS))
    for i,j in product(range(len(grid)), repeat=2):
        table = Repeated()
        for k in (i,j):
            r, _ = receive(History("01","11",*grid[k],4,0))
            table.include(r)
        rows = []
        for x,y in product(ITEMS,repeat=2):
            for g,s,d in grid:
                r = Register()
                frames = trial(r, History(x,y,g,s,d,4,0))
                link = table.links(r)
                words = acts(r.contents(),link)
                rows.append((x,y,g,"EL"[s],d,*signals(frames),refs(link),words))
        yield (i,j,sha256(record(rows)).hexdigest()), rows


def manifest():
    return record([("first","second","sha256"),*(entry for entry,_ in batches())])


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Keep assertions on.")
    sys.stdout.buffer.write(manifest())
