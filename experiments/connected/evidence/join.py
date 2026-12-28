"""Compare uses at two ends. No rules for tokens or hidden states."""
from itertools import product


def strings(alphabet, cap, empty=False):
    return [''.join(xs) for n in range(int(not empty), cap+1)
            for xs in product(alphabet, repeat=n)]


def record_uses(stream, contact, short=2):
    letters = []
    for event in stream:
        if len(event) != 1:
            raise ValueError("single mark expected")
        if event not in letters:
            letters.append(event)
    pieces = strings(letters, short)
    wider = list(dict.fromkeys(pieces + [x+y for x in pieces for y in pieces]))
    settings = strings(letters, short, empty=True)
    arrivals = {}
    for size in range(2*short+1):
        for a, b in product(settings, repeat=2):
            if len(a)+len(b) == size:
                for x in wider:
                    act = a+x+b
                    if act not in arrivals:
                        reply = contact(act)
                        if reply not in (0, 1):
                            raise ValueError("missing ordinary delivery")
                        arrivals[act] = reply
    return letters, pieces, settings, arrivals


def group(data, mode):
    letters, pieces, settings, log = data
    admitted = {
        "alone": lambda a,b: not a and not b,
        "left": lambda a,b: not b,
        "right": lambda a,b: not a,
        "one_side": lambda a,b: not a or not b,
        "both_short": lambda a,b: len(a)<=1 and len(b)<=1,
        "both": lambda a,b: True,
    }
    cuts = [(a,b) for a,b in product(settings, repeat=2) if admitted[mode](a,b)]
    assert cuts[0] == ('', '')

    def signature(u):
        return tuple(log[a+u+b] for a,b in cuts)

    classes = {}
    references = {}
    for word in pieces:
        row = signature(word)
        references[word] = classes.setdefault(row, len(classes))
    outputs = [row[0] for row in classes]
    n = len(outputs)
    table = [[None]*n for _ in range(n)]
    difficulties = []
    for u,v in product(pieces, repeat=2):
        i, j = references[u], references[v]
        to = classes.get(signature(u+v))
        if to is None:
            difficulties.append(("unrepresented", u, v))
        elif table[i][j] is None:
            table[i][j] = to
        elif table[i][j] != to:
            difficulties.append(("conflict", u, v, table[i][j], to))
    ready = None if difficulties else dict(
        inputs={x: references[x] for x in letters}, operation=table, outlet=outputs)
    return dict(mode=mode, count=n, pieces=references, issues=difficulties, ready=ready)


def apply(table, refs):
    refs = iter(refs)
    state = next(refs)
    for element in refs:
        state = table[state][element]
    return state


def admit(packet, letters):
    return apply(packet['operation'], (packet['inputs'][c] for c in letters))


def route(packet, parts):
    """Only the learned table, outlet map and three integer references."""
    result = apply(packet['operation'], parts)
    return packet['outlet'][result]
