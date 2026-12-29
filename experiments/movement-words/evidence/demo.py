"""Human-readable demonstration using the actual earlier emitter and the reader."""
import argparse
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from delivery import TRIO, TEST, one, register


def describe(reader):
    answer = reader.answer()
    return answer[1] if len(answer) > 1 else answer[0]


def demonstrate(word="bba"):
    if set(word) - set("ab"):
        raise ValueError("Use a or b for each movement")
    for permitted in (TRIO, TRIO[:2]):
        bench = one(TRIO, permitted, "0")
        print("   ".join(e[1] if e[0] == "move" else "W=" + str(e[2]) for e in bench.contacts))
        donor, _ = register(bench)
        entry = donor.hand_over(True)["W"]
        print("The first part leaves positions", ", ".join(sorted(entry.known)))
        packet = TEST.deliver(entry)
        del donor, entry, bench
        reader = TEST.receive(packet)
        print("Before moving  ", describe(reader))
        for command in word:
            reader = reader.advance("ab".index(command))
            print("After", command, "       ", describe(reader))
        print()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Full set and one earlier delivery, true driver 0.")
    parser.add_argument("word", nargs="?", default="bba",
                        help="a takes 0,1,3 to 0,3,3. b takes them to 3,0,1.")
    demonstrate(parser.parse_args().word)
