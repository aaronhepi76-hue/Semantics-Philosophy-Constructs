"""Two continuing one-bit receivers. The rule has no access to earlier marks.

Table index (incoming level, own previous level, outside mark).
Everything below Receiver is wiring and examination.
"""

TABLES = {
    "adjacent": ("01110001", "01110000"),
    "position": ("11010111", "11010101"),
    "runs":     ("01101111", "01101101"),
}


class Receiver:
    __slots__ = ("level", "_rule")

    def __init__(self, digits):
        if len(digits) != 8 or set(digits) - set("01"):
            raise ValueError("eight binary update entries required")
        self._rule = tuple(map(int, digits))
        self.level = 0

    def act(self, levels):
        return levels[self.level]

    def register(self, mark, incoming):
        # Return the address actually read to the observer, never to the peer.
        row = 4 * incoming + 2 * self.level + mark
        self.level = self._rule[row]
        return row


class Values:
    """Probe of the actual indexed access. Fresh at every act."""

    __slots__ = ("_values", "touched")

    def __init__(self, left, right):
        self._values = left, right
        self.touched = []

    def __getitem__(self, index):
        self.touched.append(index)
        return self._values[index]


# Incoming levels in order A, B. A wire to B carries A's OLD state.
WIRES = {"both": (1, 1), "apart": (0, 0), "AtoB": (0, 1), "BtoA": (1, 0)}


def digits(bits):
    return "".join(map(str, bits))


def start(job, kind="AB"):
    return tuple(Receiver(TABLES[job]["AB".index(k)]) for k in kind)


def state(pair):
    return digits(u.level for u in pair)


def contact(pair, mark, values=(0, 1), wiring="both", force=(None, None),
            reverse=False, sequential=False):
    """Supply one contact. 'sequential' deliberately violates old-level sampling.

    force[i] replaces one delivered input at recipient i. The examiner
    keeps the observations. There is no queue at the next contact.
    """
    if any(x not in (0, 1) for x in (mark, *values)):
        raise ValueError("binary contacts only")
    old = tuple(u.level for u in pair)
    wires = WIRES[wiring]
    order = (1, 0) if reverse else (0, 1)
    probes = [Values(*values), Values(*values)]
    pulse, got, row = [None]*2, [None]*2, [None]*2
    for i in order:
        pulse[i] = pair[i].act(probes[i])
    for i in order:
        other = pair[1-i].level if sequential else old[1-i]
        incoming = other if wires[i] else 0
        if force[i] is not None:
            incoming = force[i]
        if incoming not in (0, 1):
            raise ValueError("binary delivery only")
        got[i] = incoming
        row[i] = pair[i].register(mark, incoming)
    (a,), (b,) = [v.touched for v in probes]
    return dict(x=mark, levels=digits(values), old=digits(old),
                fetched="LR"[a]+"LR"[b], pulse=digits(pulse),
                incoming=digits(got), row=row, after=state(pair))
