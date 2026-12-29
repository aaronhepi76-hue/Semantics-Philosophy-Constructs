"""After transfer, only the reference register connects a release to a slot.

The four tables below are fixed before any readings arrive. Each installed
slot gets the same cell table. The examiner supplies writes and releases,
can change a queued seek, and keeps the observations outside the apparatus.
"""

from host import Engine, Program, Row


RAIL = tuple(map(str, range(32)))
SLOTS = tuple(map(str, range(1, 9)))
TOTALS = tuple(map(str, range(25)))
PHASES = ("out", "back")
EMPTY = "none"


def _register(symbols, pin):
    return {("ready", old, (pin, new)): Row("ready", new, 0)
            for old in symbols for new in symbols}


def _reference():
    rows = _register((*SLOTS, EMPTY), "bind")
    for slot in (*SLOTS, EMPTY):
        outlet = "hold" if slot == EMPTY else "slot " + slot
        for phase in PHASES:
            rows["ready", slot, ("release", phase)] = Row("ready", slot, 0, (outlet, phase))
    return Program("ready", {"ready"}, rows)


def _cell():
    rows = _register(RAIL, "store")
    for here in RAIL:
        for phase in PHASES:
            rows["ready", here, ("read", phase)] = Row("ready", here, 0, (phase, here))
    return Program("ready", {"ready"}, rows)


def _offset():
    rows = {}
    for sign in ("1", "-1"):
        rows["start", "", ("sign", sign)] = Row(sign, "0", 0)
        for total in TOTALS:
            for new in TOTALS:
                rows[sign, total, ("total", new)] = Row(sign, new, 0)
            for here in RAIL:
                target = str(int(here) + int(sign) * int(total))
                outlet = "seek" if target in RAIL else "outside"
                rows[sign, total, ("coordinate", here)] = Row(sign, total, 0, (outlet, target))
    return Program("start", {"start", "1", "-1"}, rows)


def _motor():
    rows = {}
    for i, here in enumerate(RAIL):
        for phase in PHASES:
            rows["ready", here, ("hold", phase)] = Row("ready", here, 0, ("held", here))
        for j, target in enumerate(RAIL):
            state = "seek " + target
            rows["ready", here, ("seek", target)] = Row(state, here, 0)
            if i == j:
                rows[state, here, None] = Row("ready", here, 0, ("contact", here))
            else:
                rows[state, here, None] = Row(state, here, 1 if i < j else -1)
    return Program("ready", {"ready"}, rows)


REFERENCE, CELL, OFFSET, MOTOR = _reference(), _cell(), _offset(), _motor()


def _letter(value, domain):
    if type(value) is not int or str(value) not in domain:
        raise ValueError(f"out of range or noninteger: {value!r}")
    return str(value)


def _record(event):
    return {key: list(value) if isinstance(value, tuple) else value
            for key, value in vars(event).items()}


class Rail:
    """The motor head starts at zero. All external writes occur between acts."""

    def __init__(self, positions, sign, total, reference):
        if not isinstance(positions, tuple) or not 2 <= len(positions) <= len(SLOTS):
            raise ValueError("supply two to eight coordinates")
        self._slots = SLOTS[:len(positions)]
        g = self._engine = Engine()
        g.add("reference", REFERENCE, (EMPTY,))
        g.add("offset", OFFSET)
        g.add("motor", MOTOR, RAIL)
        g.wire("reference", "hold", "motor", "hold")
        g.wire("offset", "seek", "motor", "seek")
        for index, coordinate in enumerate(positions, 1):
            cell = f"slot {index}"
            g.add(cell, CELL, ("0",))
            g.wire("reference", cell, cell, "read")
            g.wire(cell, "out", "offset", "coordinate")
            g.wire(cell, "back", "motor", "seek")
            self.store(index, coordinate)
        self._write("offset", "sign", _letter(sign, ("1", "-1")))
        self.set_total(total)
        self.bind(reference)

    def _step(self, part):
        event = self._engine.step(part)
        if event is None:
            raise RuntimeError(f"no row for {part}")
        return event

    def _write(self, part, pin, letter):
        self._engine.offer(part, pin, letter)
        return _record(self._step(part))

    def bind(self, reference):
        slot = EMPTY if reference is None else _letter(reference, self._slots)
        return self._write("reference", "bind", slot)

    def store(self, slot, value):
        cell = "slot " + _letter(slot, self._slots)
        return self._write(cell, "store", _letter(value, RAIL))

    def set_total(self, total):
        return self._write("offset", "total", _letter(total, TOTALS))

    def move(self, phase, redirect=None):
        """Release once. A redirect replaces only a pending motor destination."""
        if phase not in PHASES:
            raise ValueError("expected out or back")
        if redirect is not None:
            redirect = _letter(redirect, RAIL)
        g = self._engine
        part = "reference"
        g.offer(part, "release", phase)
        events = []
        # Follow the one active wire. A silent step continues in the same part.
        # At most four deliveries, then one motor read per visited coordinate.
        for _ in range(4 + len(RAIL)):
            event = self._step(part)
            events.append(event)
            if event.to is not None:
                if redirect is not None and event.to == ("motor", "seek"):
                    g.change("motor", "seek", redirect)
                part = event.to[0]
            elif event.send is not None:
                break
        else:
            raise RuntimeError("no terminal signal within rail bound")

        # Examiner only. The route records the original emission and the
        # actual delivery. The path lists head readings including contact.
        signal, position = events[-1].send
        if signal == "outside":
            raise ValueError(f"destination {position} is outside the rail")
        if signal not in ("contact", "held"):
            raise RuntimeError("undelivered internal signal")
        reads = [e for e in events if e.incoming]
        pin, delivery = reads[-1].incoming
        return {
            "phase": phase,
            "reference": None if reads[0].symbol == EMPTY else int(reads[0].symbol),
            "value": int(reads[1].symbol) if pin == "seek" else None,
            "destination": int(delivery) if pin == "seek" else None,
            "position": int(position),
            "contact": signal == "contact",
            "route": [_record(e) for e in events if e.incoming or e.send],
            "path": [int(e.symbol) for e in events if e.part == "motor" and not e.incoming],
        }
