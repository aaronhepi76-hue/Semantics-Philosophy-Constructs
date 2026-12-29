"""External preparation, admitted inputs, scheduling and delivery changes."""

from dataclasses import asdict

from host import Engine
from parts import first, words, reader, mathematics, shutter, field


class Scene:
    def __init__(self, x, y, use="early", integrated=False, reverse=False):
        self.engine = g = Engine()
        self.events = []
        self.held = None
        # A real earlier registration. B and the command process are absent.
        g.add("A", first())
        g.offer("A", "contact", x)
        self.events.append(g.step("A"))
        assert g.names == ("A",) and g.view("A") == ("hold:" + x, {}, ())
        self.earlier = g.view("A")

        g.add("B", reader(use, integrated))
        g.add("words", words())
        g.add("shutter", shutter())
        g.add("field", field())
        g.wire("words", "one", "A", "order")
        g.wire("words", "two", "B", "order")
        g.wire("A", "set", "shutter", "one")
        g.wire("B", "set", "shutter", "two")
        g.wire("shutter", "site", "field", "address")
        g.wire("field", "return", "B", "reading")
        if not integrated:
            g.add("math", mathematics())
            g.wire("B", "term", "math", "term")
            g.wire("math", "value", "B", "answer")
        assert g.view("A") == self.earlier
        g.offer("B", "contact", y)
        self.events.append(g.step("B"))

        # Either priority, selected before the trials and independent of x.
        priority = (("words", "B", "math", "A", "shutter", "field") if reverse else
                    ("words", "A", "shutter", "B", "math", "field"))
        self.schedule = tuple(p for p in priority if p in g.names)
        self.edits = []

    def act(self, sites, word, force="do", *, changes=None, hold=None):
        """Set a pair outside and utter two words. Even quotations get sites.

        A change maps an outlet (part, port, occurrence within this act)
        to the new delivered value. The sender's result remains intact.
        Holding a send temporarily leaves the outlet free, before the step.
        """
        assert self.held is None
        self.engine.offer("field", "sites", sites)
        self.events.append(self.engine.step("field"))
        self.engine.offer("words", "word", force)
        self.engine.offer("words", "word", word)
        return self._run(dict(changes or {}), hold)

    def _run(self, changes, hold):
        g = self.engine
        counts = {}
        start = len(self.events)
        for _ in range(64):  # examiner's guard, never a report to a part
            who = next((p for p in self.schedule if g.enabled(p)), None)
            if who is None:
                break
            cut = None
            # Arithmetic always sends exactly once on receiving a term.
            if who == "math" and hold == ("math", "value", 1 + counts.get(("math", "value"), 0)):
                cut = g.wires["math", "value"]
                g.unwire("math", "value")
            event = g.step(who)
            self.events.append(event)
            if event.send is None:
                continue
            outlet, raw = event.send
            pair = who, outlet
            counts[pair] = counts.get(pair, 0) + 1
            address = who, outlet, counts[pair]
            if cut is not None:
                assert address == hold and event.to is None and self.held is None
                self.held = (*cut, raw)
                g.wire(who, outlet, *cut)
            if address in changes:
                dst, pin = event.to
                assert g.view(dst)[2] == ((pin, raw),)
                replacement = changes.pop(address)
                g.change(dst, pin, replacement)
                self.edits.append((address, dst, pin, raw, replacement))
        else:
            raise RuntimeError("pending episode exceeded the examiner's bound")
        assert not changes and (self.held is not None) == (hold is not None)
        return self.events[start:]

    def release(self):
        assert self.held is not None
        self.engine.offer(*self.held)
        self.held = None
        return self._run({}, None)

    def pending(self):
        return {who: self.engine.view(who) for who in self.engine.names}

    def record(self):
        return [asdict(event) for event in self.events]


def sent(events, name, outlet):
    return [e.send[1] for e in events if e.part == name and e.send and e.send[0] == outlet]


def site(events):
    values = sent(events, "shutter", "site")
    assert len(values) == 1
    return values[0]
