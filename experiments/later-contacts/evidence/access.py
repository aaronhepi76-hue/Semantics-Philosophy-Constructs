"""Follow-ups. Allow the extra view to participate in points and directions."""
import json
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))

from checking import Comparison, unary
from receiver import Language, OPEN, CONFLICT


def moves():
    mover = (1, 1, 2, 3, 4, 5)
    lang = Language(6, (1,), 4, (mover,))
    outputs = []
    for record in ("012---", "01----"):
        c = Comparison(lang)
        # We put the complete table first so the examiner's unrestricted
        # calculation contains it at every multi-part comparison.
        c.add("L", unary(mover))
        c.add("P", unary("---345"))
        c.add("W", unary(record))
        one = c.point("one", "W", 2, "L", 0)
        c.release("one")
        c.point("left", "W", 3, "P", 3)
        two = c.point("right", "W", 4, "P", 4)
        three = c.point("where", "L", 0, "P", 2)
        outputs.append(dict(one=one["W", 5, "P"], two=two["L", 0, "W"],
                            two_reverse=two["W", 5, "L"],
                            three=three["W", 5, "P"]))
    assert outputs == [dict(one=CONFLICT, two=5, two_reverse=0, three=2),
                       dict.fromkeys(("one", "two", "two_reverse", "three"), OPEN)]
    return outputs


def blank():
    law = (4, 4, 2, 3, 4)
    results = []
    for words in (law, (0, 1, 4, 4, 4)):
        c = Comparison(Language(5, (1,), 2, (law,)))
        c.add("P", unary(law))
        c.add("W", unary(words))
        start = c.add("B", ())
        mid = c.point("w", "W", 0, "B", 0)
        after = c.point("p", "P", 0, "B", 1)
        end = c.release("w")
        results.append([d["W", 0, "P"] for d in (start, mid, after, end)])
    assert results == [[OPEN, OPEN, 1, OPEN], [OPEN] * 4]
    return results


if __name__ == "__main__":
    print(json.dumps(dict(mover=moves(), blank=blank()), indent=2))
