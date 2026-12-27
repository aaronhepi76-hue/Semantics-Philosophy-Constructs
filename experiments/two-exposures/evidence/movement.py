"""An investigator's follow-up. Endpoint contacts are unchanged between scenes."""
from dataclasses import dataclass
from itertools import product, combinations
from histories import deliver

MECHANISMS = ("carry", "independent", "presence", "replacement")
ACTIONS = ("allow", "remove", "hold")


@dataclass(frozen=True)
class Token:
    label: str


def crossing(mode, action):
    original = Token("one")
    middle = None
    frames = []
    def sense(left, centre, right):
        state = {"ends": (left is not None, right is not None)}
        raw = deliver(state, "hk", "01", (0,1))
        frames.append({"end_contacts": "".join(v for _,v in raw),
            "extra_middle_reading": int(centre is not None),
            "examiner": [piece.label if piece is not None else None
                         for piece in (left,centre,right)]})
    sense(original,None,None)
    middle = original
    sense(None,middle,None)
    if action == "remove":
        middle = None
    fixed = action == "hold"
    sense(None,middle,None)
    right = None
    if mode == "carry":
        if middle and not fixed:
            right = middle
    elif mode == "independent":
        right = Token("two")
    elif mode == "presence":
        if middle:
            right = Token("two")
    elif mode == "replacement":
        if middle and not fixed:
            right = Token("two")
    else:
        raise ValueError(mode)
    if not fixed:
        middle = None
    sense(None,middle,right)
    return dict(mechanism=mode, intervention=action, frames=frames)


def movement_study():
    records = [crossing(mode,a) for mode,a in product(MECHANISMS,ACTIONS)]
    # Examine all nonempty subsets of the permitted tests.
    def view(record, middle):
        return tuple(f["end_contacts"] + (str(f["extra_middle_reading"]) if middle else "")
                     for f in record["frames"])
    results = []
    for middle in (False,True):
        for n in (1,2,3):
            for trials in combinations(ACTIONS,n):
                by_case = {m:tuple(view(r,middle) for r in records
                    if r["mechanism"]==m and r["intervention"] in trials) for m in MECHANISMS}
                for m in MECHANISMS:
                    matches=[k for k in MECHANISMS if by_case[m]==by_case[k]]
                    results.append(dict(include_middle=middle,tests=" ".join(trials),actual=m,
                                        compatible=" ".join(matches)))
    return {"movement.jsonl":records, "movement_tests.csv":results}
