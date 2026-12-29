"""Finite comparison by successive partitions, from prior raw contacts alone."""
from csv import DictReader
from itertools import product
from math import comb
from pathlib import Path
import sys

def assign(keys):
    labels = {}
    return tuple(labels.setdefault(k, len(labels)) for k in keys)


def refine(triples, successors, observe):
    colours = assign(observe(frozenset.intersection(*x)) for x in triples)
    sizes = [len(set(colours))]
    while True:
        new = assign((colours[i], tuple(colours[j] for j in js))
                     for i, js in enumerate(successors))
        sizes.append(len(set(new)))
        if new == colours:
            break
        assert sizes[-1] > sizes[-2]
        colours = new
    after = assign(tuple(colours[j] for j in js) for js in successors)
    return sizes, len(set(after))


def alphabet(path):
    result = set()
    for row in DictReader((path/"starts.csv").open()):
        # Distances from immediate readings to the first signal received.
        t = next(i for i, v in enumerate(row["received"]) if v != ".")
        result.add(frozenset(t-i for i, c in enumerate(row["immediate"]) if c != "."))
    return tuple(sorted(result, key=sorted))


def check(root):
    pairs = alphabet(root)
    triples = list(product(pairs,repeat=3))
    index = {t:i for i,t in enumerate(triples)}
    successors = [[index[(b,c,x)] for x in pairs] for _,b,c in triples]
    for name, view in [("All", lambda choices: choices), ("Only five",lambda choices: 5 in choices)]:
        sizes, later = refine(triples, successors, view)
        print(name, "distinctions through successive rounds", sizes, "at least one new",later)
        if name == "All":
            assert sizes[0] == 23 and sizes[-1] == 129
        else:
            assert sizes[-1] == 4 and later == 3
    for k,n in product((2,3),range(1,5)):
        addressed = set()
        totals = set()
        for order in product(range(k), repeat=n):
            responses = tuple(tuple(enabled[x] for x in order) for enabled in product((0,1),repeat=k))
            addressed.add(responses)
            totals.add(tuple(map(sum, responses)))
        assert (len(addressed),len(totals)) == (k**n,comb(n+k-1,n))
    print("All subsets of 2 and 3 independently changeable classes, up to 4 destinations, checked.")
    edits = {(row["series"],row["step"]): (row["deposit1"],row["deposit2"])
             for row in DictReader((root/"edits.csv").open())}
    assert [edits["association",step] for step in
            ("before","after C","exchange stored pulse associations",
             "restore associations","restore earlier table entry","restore later table entry")] == [
            ("1","1"),("-","1"),("1","-"),("-","1"),("1","1"),("-","1")]
    print("The saved association intervention reverses the destination and is reversible.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Use assertions.")
    check(Path(sys.argv[1]) if len(sys.argv) == 2 else Path(__file__).resolve().parent)
