"""Make presentations, isolate the stored results and inspect actual uses."""
from dataclasses import asdict

from parts import D, ORDERS, MASKS, Engine
import contacts
import placement
import readers


def options(mask):
    assert mask in MASKS
    return tuple(p for p, bit in zip(ORDERS, mask) if bit == "1")


def entries(mask):
    return tuple("".join("1" if any(p[i] == j for p in options(mask)) else "0"
                         for j in D) for i in range(3))


class Episode:
    """Only the examiner may offer directives or inspect and replace letters."""

    def __init__(self, physical, k, *, colours="010", moves="02", words=("01", "11"),
                 terms="456", order="PWM", extra=(), number=None, movement=None,
                 detached=False, omit=None, put=None, joint=None, proposal=None, term=None):
        self.g = g = Engine()
        self.events = []
        self.changes = []
        self.bypass = None
        self.held = None
        self.number = number           # (term index '4','5' or '6', new response)
        self.term = term               # (requested number, replacement in expression)
        self.movement = movement       # (old physical starting place, new result)
        self.omit = omit               # word index failing to receive its entry
        self.put = put                 # (word index, replacement membership bits)
        self.joint = joint             # replacement for only the joint mask
        self.proposal = proposal       # (1-based proposal index, replacement or skip)
        self.count = 0
        self.sent = {}
        self.phase = "before"
        self.target = None
        self.current = None
        assert sorted(order) == list("MPW")
        placement.install(g)
        contacts.install(g, physical, k)
        self.old = set(g.names) - {"motor"}
        readers.install(g, colours)
        self.initial = {k: g.view(k) for k in ("cell0", "cell1", "cell2", "joint")}
        if omit is not None:
            assert omit in D
            g.unwire("publish", omit)
        if detached:
            outlet, = [src for src, dst in g.wires.items() if dst == ("M", "edge")]
            self.bypass = outlet
            g.unwire(*outlet)
        for view in order:
            if view == "P":
                for place in moves:
                    self.current = place
                    self.offer("sense", "start", place)
            elif view == "W":
                for a, b in words:
                    for token in ("WXZ"[int(a)], "to", "WXZ"[int(b)]):
                        self.offer("utterance", "token", token)
            else:
                for name in terms:
                    self.current = name
                    self.offer("calculate", "start", name)
                # Direct local edges are for the separate structural controls.
                for pair in extra:
                    assert not detached
                    self.offer("M", "edge", pair)
        self.collected = len(self.events)
        self.local = {label: g.view(label)[0] for label in "PWM"}
        self.phase = "placement"
        self.offer("words", "next", "+")
        self.result, = [e.send[1] for e in self.events if e.part == "keep" and e.send
                        and e.send[0] == "result"]
        assert self.count == len(ORDERS) and set(self.sent) == set(D) | {"joint"}
        assert tuple(self.sent[i] for i in D) == entries(self.result)
        assert self.sent["joint"] == self.result
        assert (self.held is not None) == (omit is not None)
        assert len(self.changes) == sum(x is not None for x in
                                        (put, joint, movement, number, proposal, term))
        # The motor remains. No old procedure has an available path to the later use.
        self.cuts = []
        for src, dst in g.wires.items():
            if (src[0] in self.old) != (dst[0] in self.old):
                self.cuts.append((src, dst))
                g.unwire(*src)
        self.before = {k: g.view(k) for k in g.names}
        self.late = {k: v for k, v in self.before.items() if k not in self.old}
        self.end = len(self.events)
        self.phase = "later"
        assert all(not v[2] for v in self.before.values())
        assert all((s in self.old) == (d in self.old)
                   for (s, _), (d, _) in g.wires.items())

    def edit(self, e, new):
        who, pin = e.to
        old = e.send[1]
        assert self.g.view(who)[2] == ((pin, old),)
        self.g.change(who, pin, new)
        self.changes.append((len(self.events), e.part, who, pin, old, new))

    def after_send(self, e):
        port, bit = e.send
        if self.phase == "before":
            for rule, part, outlet in ((self.movement, "motor", "result"),
                                       (self.number, "evaluator", "result")):
                if rule and (e.part, port, self.current) == (part, outlet, rule[0]):
                    self.edit(e, rule[1])
        elif self.phase == "placement":
            if e.part == "pending":
                self.count += 1
                if self.proposal and self.count == self.proposal[0]:
                    self.edit(e, self.proposal[1])
            if e.part == "publish":
                self.sent[port] = bit
                if port == self.omit:
                    assert e.to is None
                    self.held = port, bit
                elif self.put and self.put[0] == port:
                    self.edit(e, self.put[1])
                elif self.joint is not None and port == "joint":
                    self.edit(e, self.joint)
        elif self.target is not None and e.to == ("expose", "aim"):
            self.edit(e, self.target)

    def offer(self, who, port, value):
        g = self.g
        names = g.names
        g.offer(who, port, value)
        for _ in range(1500):
            k = next((p for p in names if g.enabled(p)), None)
            if k is None:
                assert all(not g.view(p)[2] for p in names)
                return
            # A whole term can arrive before its first token is consumed.
            # Only the current front may be replaced. Preserve the tail.
            if self.term and k == "structure":
                q = g.view(k)[2]
                if q[0] == ("term", self.term[0]):
                    g.change(k, "term", self.term[1])
                    assert g.view(k)[2] == (("term", self.term[1]),) + q[1:]
                    self.changes.append((len(self.events), "calculate", k, "term", *self.term))
            e = g.step(k)
            self.events.append(e)
            if e.send:
                self.after_send(e)
        raise RuntimeError("uncompleted after examination limit")

    def act(self, command, value, *, target=None):
        n = len(self.events)
        old = len(self.changes)
        self.target = target
        self.offer("service", command, value)
        self.target = None
        self.last = self.events[n:]
        assert all(e.part not in self.old for e in self.last)
        assert all(self.g.view(k) == v for k, v in self.before.items())
        applicable = any(e.to == ("expose", "aim") for e in self.last)
        self.redirected = target is not None and applicable
        assert len(self.changes) == old + int(self.redirected)
        out, = [e.send for e in self.last if e.send and not e.to]
        used = [e.incoming[1] for e in self.last if e.part == "expose"]
        assert len(used) == int(out[0] == "contact")
        return (*out, *used)

    def details(self, full=False):
        def rows(events):
            return [asdict(e) for e in events]
        middle = self.events[self.collected:self.end]
        if not full:
            middle = [e for e in middle if e.part in ("pending", "keep", "publish")]
        return dict(local=self.local, mask=self.result, options=options(self.result),
                    sent=self.sent, installed=self.late, edits=self.changes,
                    cuts=self.cuts, held=self.held, contacts=rows(self.events[:self.collected]),
                    matching=rows(middle), contains_all_matching_steps=full,
                    later=rows(self.events[self.end:]))
