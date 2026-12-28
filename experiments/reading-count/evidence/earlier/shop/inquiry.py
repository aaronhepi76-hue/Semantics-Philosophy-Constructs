"""Compare the implications of candidate devices for the pending order."""
from collections import deque
from clerk import Reach, as_opened, bind, plan, determined, imagine


def predict(model, start, actions, port, book):
    state = int(start, 2)
    for key in actions:
        state = model[book["keys"].index(key)][state]
    shift = len(book["ports"])-book["ports"].index(port)-1
    return (state >> shift) & 1


def separate(left, right, book):
    """Track pairs from equal starts. A difference in a port is an experiment."""
    q = deque((s, (), int(s, 2), int(s, 2)) for s in book["openings"])
    visited = set()
    while q:
        s, path, i, j = q.popleft()
        if (i, j) in visited:
            continue
        visited.add((i, j))
        if i != j:
            for p in book["ports"]:
                guesses = [predict(m, s, path, p, book) for m in (left, right)]
                if guesses[0] != guesses[1]:
                    return dict(start=s, keys=path, port=p, forecasts=guesses)
        for k, key in enumerate(book["keys"]):
            q.append((s, path+(key,), left[k][i], right[k][j]))
    raise AssertionError("supposed disagreement has no observable difference")


def survivors(pool, question, reply, book):
    if reply not in (0, 1):
        raise ValueError("invalid reply")
    parts = [question[k] for k in ("start", "keys", "port")]
    return [(model, group) for model, group in pool
            if predict(model, *parts, book) == reply]


def combine(pool, book):
    # Rebuild the paths from live hypotheses only. An old witness may no longer work.
    keys = book['keys']
    paths, groups = {}, {}
    for model, group in pool:
        if group in groups:
            continue
        groups[group] = None
        q = deque((int(s, 2), s, ()) for s in book['openings'])
        seen = set()
        while q:
            i, start, path = q.popleft()
            if i in seen:
                continue
            seen.add(i)
            s = format(i, f'0{len(start)}b')
            paths.setdefault(s, (start, path))
            for k, key in enumerate(keys):
                q.append((model[k][i], start, path+(key,)))
        if len(seen) != len(group):
            raise AssertionError("inconsistent reachability record")
    return Reach(tuple(groups), paths, len(pool), {})


class Review:
    def __init__(self, book):
        self.book = book
        self.pool = []
        self.space = imagine(book, "wide", collect=lambda m, g: self.pool.append((m, g)))

    def decide(self, job, ask, retain=False):
        book = self.book
        ports = book["ports"]
        port, bit = job["first"]
        old, = bind(as_opened(book), ports, port, bit)
        draft = determined(old, ports, job["claims"])
        verdicts = {}
        for group in self.space.groups:
            proof = bind(Reach((group,), {}, 1, {}), ports, port, bit)
            if not proof[0]:
                continue
            a = plan(ports, job, proof, draft)
            # A new spelling or a different witness for the same judgement can be left open.
            verdicts[group] = dict(now=a["now"], ask=a["ask"], cases=a["cases"],
                                   standing={k:v["standing"] for k,v in a["assessment"].items()})
        pool = [(m,g) for m,g in self.pool if g in verdicts]
        while pool:
            left, gl = pool[0]
            rival = next(((r,g) for r,g in pool[1:] if verdicts[g] != verdicts[gl]), None)
            if rival is None:
                if retain:
                    self.pool = pool
                return combine(pool, book)
            right, gr = rival
            question = separate(left, right, book)
            question.update(uses=[verdicts[gl], verdicts[gr]], before=len(pool))
            reply = ask(question)
            following = survivors(pool, question, reply, book)
            if len(following) >= len(pool):
                raise AssertionError("new evidence did not exclude either alternative")
            pool = following
        if retain:
            self.pool = []
        return Reach((), {}, 0, {})


def review(book, job, ask):
    return Review(book).decide(job, ask)
