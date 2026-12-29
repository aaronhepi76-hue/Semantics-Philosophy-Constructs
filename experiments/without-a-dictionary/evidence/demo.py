"""Try a word, a movement and a symbolic calculation in one receiver."""
from pathlib import Path
import argparse
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))

from episode import Episode, options


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--calculator", type=int, choices=(0, 1), default=0,
                   help="private increment of the arithmetic instrument")
    p.add_argument("--actual", type=int, choices=(0, 1),
                   help="0 makes Q stay, 1 sends Q to R. By default agree with the calculator.")
    p.add_argument("--omit", choices=tuple("456"), help="never request that calculation")
    p.add_argument("--colours", default="010", help="bits at P, Q and R")
    p.add_argument("--cut", choices=("math", "write", "replace", "aim"),
                   help="detach numerical evidence, withhold X, replace X's entry by R, or aim at R only")
    a = p.parse_args()
    if len(a.colours) != 3 or set(a.colours) - set("01"):
        p.error("--colours expects three bits")
    truth = a.calculator if a.actual is None else a.actual
    r = Episode(("112", "122")[truth], a.calculator, colours=a.colours,
                terms="456".replace(a.omit or "-", ""), detached=a.cut == "math",
                omit="1" if a.cut == "write" else None,
                put=("1", "001") if a.cut == "replace" else None)
    numbers = []
    for e in r.events:
        if e.part == "calculate" and e.after.startswith("await:"):
            numbers.append(e.after[-1])
        if e.part == "calculate" and e.incoming and e.incoming[0] == "answer":
            numbers[-1] += " gives " + e.incoming[1]
    spell = lambda s: "".join("PQR"[int(i)] for i in s)
    print("Movements   P to Q. R to R.")
    print("Words       W to X. X to X.")
    print("Numbers    ", ", ".join(numbers))
    print("Placements of W X Z before installation")
    for candidate in options(r.result):
        print("           ", *spell(candidate))
    print("What the receiver does after installation")
    for i, name in enumerate("WXZ"):
        target = "2" if i == 1 and a.cut == "aim" else None
        reply = r.act("look", str(i), target=target)
        if reply[0] == "status":
            note = " (no exposure to redirect)" if target is not None and not r.redirected else ""
            print(f"  Look at {name}    {reply[1]}{note}")
        else:
            print(f"  Look at {name}    {spell(reply[2])}, with reading {reply[1]}")
    for key, label in (("01", "W to X"), ("11", "X to X")):
        signal, bit = r.act("check", key)
        print(f"  {label}       {signal} {bit}")
    print("Outside check only. From Q the movement reaches", "QR"[truth])


if __name__ == "__main__":
    main()
