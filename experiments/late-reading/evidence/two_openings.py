"""Form common ages from two-opening examples and prepare later acts. No scoring."""
from argparse import ArgumentParser
from itertools import product
from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from apparatus import GAPS, LENGTHS, History, trial
from receiver import Register
from stage import record, signals, refs, acts, manifest, edit_release


class Repeated:
    """Given operation. Each complete example contributes once. Nothing names a source."""
    def __init__(self):
        self.by_return = {}

    def include(self, r):
        assert r.returned and len(r.entries) == 2
        ages = frozenset(e.age for e in r.entries)
        earlier = self.by_return.get(r.elapsed)
        self.by_return[r.elapsed] = ages if earlier is None else earlier & ages

    def inspect(self, pulse):
        return self.by_return.get(pulse)

    def links(self, r):
        ages = self.inspect(r.elapsed)
        if ages is None:
            return None
        return r.attach({(a, r.elapsed) for a in ages})


def receive(h):
    r = Register()
    frames = trial(r, h)
    return r, signals(frames)


def code(ages):
    if ages is None:
        return "unseen"
    return " ".join(map(str, sorted(ages))) or "-"


def future(retained, h):
    r, trace = receive(h)
    link = retained.links(r)
    initial = acts(r.contents(), link)
    edits = []
    for e in r.entries:
        e.value ^= 1
        edits.append(acts(r.contents(), link))
        e.value ^= 1
        assert acts(r.contents(), link) == initial
    changed = tuple(edit_release(h, i)[1] for i in (0, 1))
    return (*trace, refs(link), initial, *edits, *changed)


def witness():
    cases = [("constant", 5, 0, 5, 1, "00", "11", 5, 1),
             ("variable", 4, 1, 6, 0, "01", "10", 6, 0)]
    rows = [("history","extra_gap","extra_d","extra_source","first_trace",
             "second_trace","extra_trace","kept","union","union_links","immediate",
             "received","sent","links","words","edit_E","edit_L","change_B_E","change_B_L")]
    extras = [(0,0,-1), *product((1,2), LENGTHS, (0,1))]
    for name, a, i, b, j, x, y, d, k in cases:
        for gap, travel, source in extras:
            table = Repeated()
            all_ages = set()
            traces = []
            for g, t, s in [(1,a,i), (1,b,j), (gap,travel,source)]:
                if not g:
                    traces.append("-")
                    continue
                r, sig = receive(History("01","11",g,s,t,4,0))
                table.include(r)
                all_ages.update((c.age,r.elapsed) for c in r.entries)
                traces.append("/".join(sig))
            target = History(x,y,1,k,d,4,0)
            r, _ = receive(target)
            kept = code(table.inspect(r.elapsed))
            union = code(age for age,p in all_ages if p == r.elapsed)
            rows.append((name,gap,travel,"EL"[source] if gap else "-",*traces,
                         kept,union,refs(r.attach(all_ages)),*future(table,target)))
    return rows


def stage_pairs():
    earlier = [("episode","gap","source","d","immediate","received","sent")]
    later = [("first","second","kept","gap","source","d","immediate","received",
              "sent","links","words","edit_E","edit_L","change_B_E","change_B_L")]
    grid = list(product(GAPS, (0, 1), LENGTHS))
    starts = [History("01","11",g,s,d,4,0) for g,s,d in grid]
    for i, h in enumerate(starts):
        _, sig = receive(h)
        earlier.append((i,h.gap,"EL"[h.source],h.travel,*sig))
    for i, j in product(range(len(starts)), repeat=2):
        table = Repeated()
        for n in (i,j):
            r, _ = receive(starts[n])
            table.include(r)
        snapshot = table.by_return.copy()
        assert table.inspect(5) is None
        for g,s,d in grid:
            trial_row = History("01","10",g,s,d,4,0)
            prepared = future(table, trial_row)
            assert snapshot == table.by_return
            later.append((i,j,code(snapshot[4]),g,"EL"[s],d,*prepared))
    return {"starts.csv": record(earlier), "later.csv": record(later),
            "witness.csv": record(witness())}


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Keep assertions on.")
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--create", type=Path)
    args = parser.parse_args()
    files = stage_pairs()
    files["prepared.sha256"] = manifest(files)
    if args.create:
        args.create.mkdir(parents=True, exist_ok=False)
        for name, body in files.items():
            (args.create / name).write_bytes(body)
    else:
        for name, body in files.items():
            assert (ROOT / "pairs" / name).read_bytes() == body, name
    print("Prepared the repeated-duration uses.")
    print(files["prepared.sha256"].decode(), end="")
