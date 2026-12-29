"""The apparatus from the outside. Only named interventions change deliveries."""
from dataclasses import asdict
from arrangement import BITS, LATE, Engine, edge, install, outside, source, look


class Run:
    def __init__(self, order, q, marks, law, separate, colours="01", *,
                 substitute=None, flip_contact=None, one_case=None, change=None, hold=None):
        self.engine = g = Engine()
        self.events = []
        self.steps = []
        self.edits = []
        self.held = None
        self.order = tuple(edge(pair) for pair in order)
        assert law in BITS and len(separate) == 3 and set(separate) <= set(BITS)
        assert q >= 2 and self.order and len(set(marks.values()) | {0, 1}) <= q
        assert len(colours) == 2 and set(colours) <= set(BITS)
        assert set("".join(self.order)) <= set(marks)
        g.add("meter", source(outside(marks, separate), law))
        g.add("look", look(colours))
        self.candidates = install(g, self.order, q)
        self.index = 0
        self.substitute = substitute       # (one-based comparison index, actual pair)
        self.flip_contact = flip_contact   # one-based index
        self.one_case = one_case           # (one-based index, layout, law)
        self.change = change               # which copy of the derived convention
        self.hold = hold
        self.wire = {who: ("cycle", "to"+str(i)) for i, who in enumerate(LATE[:3], 1)}
        if hold:
            g.unwire(*self.wire[hold])
        g.offer("cycle", "trigger", "begin")
        self._run()
        assert self.index == len(self.order)
        assert g.view("cycle") == ("finished", {}, ())
        assert all(not g.view(k)[2] for k in g.names)
        assert len(self.steps) == len(self.order)
        assert (self.held is None) == (hold is None)
        assert sum(e[0] != "restore at next inlet" for e in self.edits) == sum(arg is not None for arg in
                                      (substitute, flip_contact, one_case, change, hold))
        self.before = {who: g.view(who) for who in LATE}
        self.pre_count = len(self.events)

    def _replace(self, who, inlet, old, new):
        g = self.engine
        assert g.view(who)[2] == ((inlet, old),)
        g.change(who, inlet, new)

    def _run(self):
        g = self.engine
        limit = (len(self.order)+1) * (len(self.candidates)+20) + 60
        names = g.names
        # Fixed priority. No private value chooses the order. Sending to
        # an excluded alternative takes the same number of steps.
        for _ in range(limit):
            who = next((k for k in names if g.enabled(k)), None)
            if who is None:
                return
            altered = None
            if who in self.candidates and self.one_case == (self.index, *self.candidates[who]):
                ((pin, was),) = g.view(who)[2]
                assert pin == "in"
                other = was[:2] + str(1-int(was[2])) + was[3:]
                self._replace(who, pin, was, other)
                self.edits.append(("one alternative", who, was, other))
                altered = was[2]
            e = g.step(who)
            assert e
            self.events.append(e)
            if altered is not None and e.to[0] in self.candidates:
                # Restore the forwarded bit on the next inlet. Preserve the
                # altered alternative's contribution to the two sets.
                value = e.send[1]
                restored = value[:2] + altered + value[3:]
                self._replace(*e.to, value, restored)
                self.edits.append(("restore at next inlet", e.to[0], value, restored))
            if who == "cycle":
                if e.before.startswith("seen"):
                    self.index += 1
                if e.incoming and e.incoming[0] == "summary":
                    self.steps.append(e.incoming[1])
                if (e.send and e.send[0] == "aim" and e.after.startswith("seen") and
                        self.substitute and self.substitute[0] == self.index+1):
                    new = edge(self.substitute[1])
                    self._replace(*e.to, e.send[1], new)
                    self.edits.append(("actual endpoints", self.index+1, e.send[1], new))
                if self.change and e.send and (who, e.send[0]) == self.wire[self.change]:
                    new = str(1-int(e.send[1]))
                    self._replace(*e.to, e.send[1], new)
                    self.edits.append(("replace copy", self.change, e.send[1], new))
                if self.hold and e.send and (who, e.send[0]) == self.wire[self.hold]:
                    assert self.held is None and e.to is None
                    self.held = self.hold, "law", e.send[1]
                    self.edits.append(("held outside", *self.held))
            if (who == "meter" and g.view("cycle")[0].startswith("seen") and
                    self.index+1 == self.flip_contact):
                new = str(1-int(e.send[1]))
                self._replace(*e.to, e.send[1], new)
                self.edits.append(("changed return", self.index+1, e.send[1], new))
        raise RuntimeError("examiner limit reached with a step pending")

    def select(self, which):
        assert self.engine.view("directive")[0] == "start"
        self.engine.offer("directive", "directive", which)
        self._run()
        return self.engine.view("look")[0]

    def release(self):
        assert self.held
        self.engine.wire(*self.wire[self.hold], self.hold, "law")
        self.engine.offer(*self.held)
        self.held = None
        self._run()
        return self.engine.view("look")[0]

    def received(self, name, pin):
        return "".join(e.incoming[1] for e in self.events
                       if e.part == name and e.incoming and e.incoming[0] == pin)

    def word(self):
        return "".join(e.incoming[1] for e in self.events
                       if e.part == "cycle" and e.before.startswith("seen"))

    def kept(self):
        return [v for k, v in self.candidates.items() if self.engine.view(k)[0] == "possible"]

    def result(self):
        values = [e.send for e in self.events if e.part == "look"]
        assert len(values) <= 1
        return values[0] if values else None

    def describe(self, detail=False):
        return dict(order=self.order, word=self.word(), prefixes=self.steps,
                    before=self.before, edits=self.edits, selection=self.engine.view("look")[0],
                    output=self.result(), candidates=len(self.candidates), kept=self.kept(),
                    rows=[asdict(e) for e in self.events if detail or e.part not in self.candidates])
