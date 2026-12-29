"""Run a continuing recipient. This uses no examiner's comparison or saved result."""
import argparse
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))

from receiver import Language, Receiver, Reader
import signals


def where(j):
    return "PQR"[j] if type(j) is int else j


def display(reader, publication, label):
    reader.install(publication)
    cells = []
    for i, word in enumerate("WXZ"):
        pos = reader.direct("words", i, "places")
        cells.append(f"{word} {where(pos):8}")
    print(f"{label:31} " + "  ".join(cells))


def arrivals(first, remove, field):
    language = Language(3, (1,), 2)
    w, reader = Receiver(language), Reader()
    w.add("places", language.seal(signals.physical()))
    print("P led to Q. R stayed at R. W led to X. X stayed at X.")
    print("Assume the three sources describe the same movement in their own names.")
    print("Each old source closes before the next one arrives.\n")
    display(reader, w.add("words", language.seal(signals.words())), "After the two old reports")
    settings = ("556", "566")
    labels = ("first", "second")
    for h, k in zip(labels, (first, 1 - first)):
        result = w.add(h, language.seal(signals.numbers(k)))
        display(reader, result, f"Add {h} returns {settings[k]}")
    first_out, last_out = labels if remove == "first" else labels[::-1]
    display(reader, w.drop(first_out), f"Withdraw {first_out}")
    address, reading = reader.expose("words", 1, "places", field)
    print(f"Look at X now. It reaches {where(address)}, where the reading is {reading}.")
    display(reader, w.drop(last_out), f"Withdraw {last_out}")


def same_type():
    print("P led to Q, Q stayed at Q and R stayed at R. We have three names.")
    print("No word arrows. Two further reports give the same kind of movement.")
    print("These reports are entered directly, outside the two calculator settings.\n")
    language = Language(3, (1,), 1)
    w, reader = Receiver(language), Reader()
    w.add("places", language.seal(signals.physical(requests="012")))
    w.add("words", language.seal(()))
    for result in ("556", "446"):
        rows = [(0, (i,), int(x)-4) for i, x in enumerate(result)]
        display(reader, w.add("new", language.seal(rows)), "Add " + result)
        display(reader, w.point("show", "words", 0, "new", 0), "Point W to 4")
        display(reader, w.drop("new"), "Withdraw that report")


def withdrawal():
    print("P led to Q and W led to X. Two parts report v leads to u.")
    print("One adds that u stays put. Only which part adds it changes.\n")
    for extra in ("a", "b"):
        language = Language(2, (1,), 0)
        w, reader = Receiver(language), Reader()
        for h in ("places", "words", "a", "b"):
            rows = [(0, (0,), 1)]
            if h == extra:
                rows.append((0, (1,), 1))
            reader.install(w.add(h, language.seal(rows)))
        before = where(reader.direct("words", 0, "places"))
        reader.install(w.drop("a"))
        after = where(reader.direct("words", 0, "places"))
        print(f"{extra} supplied the extra row. W directed to {before}. After withdrawing a, W is {after}.")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--case", choices=("arrive", "point", "withdraw"), default="arrive")
    p.add_argument("--first", choices=("556", "566"), default="556")
    p.add_argument("--remove", choices=("first", "second"), default="first")
    p.add_argument("--field", default="010", help="readings at P, Q and R")
    a = p.parse_args()
    if len(a.field) != 3 or set(a.field) - set("01"):
        p.error("--field takes three bits")
    if a.case == "arrive":
        arrivals(int(a.first == "566"), a.remove, a.field)
    elif a.case == "point":
        same_type()
    else:
        withdrawal()
