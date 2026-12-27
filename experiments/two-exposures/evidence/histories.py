"""A separate recipient for a question about prior experience. No words enter its memory."""
from collections import defaultdict
from itertools import combinations, product

PRIOR = {
    "none": (), "moved": ("moved",), "assigned": ("assigned",),
    "second_token": ("second_token",), "copied_right": ("copied_right",),
    "lamps": ("lamps",), "direct_turn": ("turn",), "direct_verse": ("verse",),
    "conflict": ("moved", "copied_right"), "conflict_back": ("copied_right", "moved"),
}
TARGETS = ("turn", "verse", "quoted")
MEMORIES = ("contacts", "sequence", "literal")
INTERVALS = ("whole", "successive", "every")


def earlier_scene(name):
    # The middle location is available to the investigator, not the end contacts.
    if name in ("moved", "second_token"):
        positions = [0] if name == "moved" else [0, 0]
        frames = []
        for step in range(3):
            frames.append({"positions": list(positions), "ends": (0 in positions, 2 in positions)})
            if step < 2:
                positions[-1] += 1
        return frames
    if name in ("assigned", "copied_right", "gap"):
        owners = {"f"}
        frames = []
        def read():
            frames.append({"names": sorted(owners), "ends": ("f" in owners, "s" in owners)})
        read()
        if name != "copied_right":
            owners.remove("f")
        if name == "gap":
            read()
        owners.add("s")
        read()
        return frames
    if name == "lamps":
        return [{"ends": (True, False)}, {"ends": (False, True)}]
    if name in TARGETS:
        return [practice(name, False), practice(name, True)]
    raise ValueError(name)


def practice(name, after):
    # Consequences of our convention, or of remembering a verse.
    if name in ("turn", "quoted"):
        holder = 1 if after and name == "turn" else 0
        return {"holder": holder, "ends": (holder == 0, holder == 1)}
    if name == "verse":
        know = [0]
        if after:
            know.append(1)
        return {"remember": know, "ends": tuple(k in know for k in range(2))}
    raise ValueError(name)


def deliver(state, labels, alphabet, order):
    return tuple((labels[i], alphabet[int(state["ends"][i])]) for i in order)


def intervals(n, span):
    if span == "whole":
        return [(0, n-1)]
    if span == "successive":
        return [(i, i+1) for i in range(n-1)]
    if span == "every":
        return list(combinations(range(n), 2))
    raise ValueError(span)


class Memory:
    """A fixed method of recording possibilities, with no initial examples or defaults."""
    def __init__(self, kind):
        self.kind = kind
        self.book = defaultdict(set)

    def describe(self):
        return {k: sorted(v) for k,v in sorted(self.book.items())}

    def keep(self, earlier, later):
        if self.kind == "contacts":
            first = dict(earlier)
            d = [int(first[who] != mark) for who,mark in later]
            # Treat the two contact identities symmetrically. No giver or receiver field.
            for i in (0,1):
                self.book[str(d[i])].add(d[1-i])
        elif self.kind == "sequence":
            glyphs = [x[1] for x in earlier + later]
            pattern = "".join(str(int(g != glyphs[0])) for g in glyphs)
            self.book[pattern[:3]].add(int(pattern[-1]))
        elif self.kind == "literal":
            marks = "".join(x[1] for x in earlier + later)
            self.book[marks[:3]].add(marks[-1])
        else:
            raise ValueError(self.kind)

    def prepare(self, earlier, new, waiting, alphabet):
        # Only an earlier pair, one later reading, an address and two available
        # card faces. No scene, practice, earlier outcome label or later answer.
        old = dict(earlier)
        if self.kind == "contacts":
            cell, received = new
            key = str(int(old[cell] != received))
            start = old[waiting]
        elif self.kind == "sequence":
            marks = [x[1] for x in earlier + (new,)]
            start = marks[0]
            key = "".join(str(int(x != start)) for x in marks)
        else:
            start = None
            key = "".join(x[1] for x in earlier + (new,))
        possibilities = self.book.get(key, set())
        mark = None
        if len(possibilities) == 1:
            value = next(iter(possibilities))
            if start is None:
                mark = value
            elif value == 0:
                mark = start
            else:
                mark, = set(alphabet) - {start}
        return key, tuple(sorted(possibilities)), (waiting, mark)

def episode(history, target, kind, order, source_code, target_code, names, blocked,
            span="whole", extension=False, literal_repeat=False):
    memory = Memory(kind)
    log = []
    sources = (history,) if extension else PRIOR[history]
    for i, source in enumerate(sources):
        letters = source_code if i == 0 else "de"
        actors = "hk" if i == 0 else "wx"
        states = earlier_scene(source)
        received = [deliver(s, actors, letters, (0,1) if j == 0 else (1,0))
                    for j,s in enumerate(states)]
        log.append(["prior_readings", received])
        for j,k in intervals(len(states),span):
            memory.keep(received[j],received[k])
            log.append(["remember", j, k, memory.describe()])
    if blocked:
        memory = Memory(kind)
    log.append(["available", memory.describe()])
    before = deliver(practice(target, False), names, target_code,
                     (0,1) if order == "usual" else (1,0))
    log.append(["before", before])
    # The convention is applied by the apparatus. Only the scheduled contact is delivered.
    new, = deliver(practice(target, True), names, target_code, (1,))
    log.append(["one_later", new])
    used, options, card = memory.prepare(before, new, names[0], tuple(sorted(target_code)))
    log.extend([["consult", used, options], ["card", card]])
    last, = deliver(practice(target, True), names, target_code, (0,))
    log.append(["last", last])
    # The following words belong to the investigator. No such labels reach the recipient.
    previous = dict(before)[card[0]]
    def describe(mark):
        if mark is None:
            return "blank"
        return "same" if mark == previous else "different"
    return dict(history=history, target=target, memory=kind, order=order, prior_code=source_code,
                later_code=target_code, names=names, blocked=blocked, span=span,
                extension=extension, literal_repeat=literal_repeat,
                events=log, prepared=describe(card[1]), seen=describe(last[1]))


def history_study():
    trials = [episode(*params) for params in product(
        PRIOR, TARGETS, MEMORIES, ("usual", "reversed"), ("mn","nm"),
        ("uv","vu"), ("QR","RQ"), (False, True))]
    intervals_test = [episode(src,t,"contacts",order,key,new,names,False,span,True)
        for src,t,order,key,new,names,span in product(
            ("moved","gap"), TARGETS, ("usual","reversed"), ("mn","nm"),
            ("uv","vu"), ("QR","RQ"), INTERVALS)]
    repeat = [episode("direct_"+t,t,"literal",order,k,k,"QR",False,literal_repeat=True)
              for t,order,k in product(("turn","verse"), ("usual","reversed"), ("mn","nm"))]
    records = trials + intervals_test + repeat
    summary = []
    for row in records:
        # Only display one spelling in the short index. The .jsonl keeps every case.
        if row["prior_code"] != "mn" or row["later_code"] == "vu" or row["names"] != "QR":
            continue
        start = {k:v for k,v in row.items() if k != "events"}
        summary.append(start)
    scenes = [{"name":name,"frames":earlier_scene(name)}
              for name in ("moved","second_token","assigned","copied_right","gap","lamps",*TARGETS)]
    return {"scenes.jsonl": scenes, "histories.jsonl": trials,
            "intervals.jsonl": intervals_test, "literal.jsonl": repeat, "history_index.csv": summary}
