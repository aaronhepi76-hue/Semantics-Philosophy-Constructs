"""External interventions and inspection for the comparison experiment."""
from channels import BITS, RELATIVE, Engine, sources, downstream, cells


class Run:
    def __init__(self, kind, old=None, references=None, contents="01", *,
                 preset=None, intermediate=None):
        self.g = g = Engine()
        self.events = []
        self.edits = []
        self.kind = kind
        self.intermediate = intermediate  # (pair number as a letter, new bit)
        self.forced = None
        self.cells = cells(kind)
        assert len(contents) == 2 and set(contents) <= set(BITS)
        downstream(g, kind, contents)
        self.late = g.names
        if preset is not None:
            assert old is references is intermediate is None
            assert len(self.cells) == len(preset)
            for c, b in zip(self.cells, preset):
                self.give(c, "put", b)
        else:
            assert len(old) == 4 and set(old) <= set(BITS)
            assert (references is not None) == (kind in RELATIVE)
            if references is not None:
                assert len(references) == 2 and set(references) <= set(BITS)
            sources(g, kind)
            for i in BITS:
                self.give("x"+i, "bit", old[2*int(i)])
                self.give("y"+i, "bit", old[2*int(i)+1])
                if references is not None:
                    self.give("r"+i, "bit", references[int(i)])
            # Discontinue every route from the old processes to the later ones.
            for src, dst in g.wires.items():
                if dst[0] in self.late and src[0] not in self.late:
                    assert dst[0] in self.cells and dst[1] == "put"
                    g.unwire(*src)
        assert len(self.edits) == int(intermediate is not None)
        for k in g.names:
            state, tape, queue = g.view(k)
            if k in self.cells:
                assert state in ("full/0", "full/1")
            elif k in self.late:
                assert state == "start"
            else:
                assert state == "done"
            assert not tape and not queue
        assert all((p in self.late) == (r in self.late)
                   for (p, _), (r, _) in g.wires.items())
        self.sealed = {k: g.view(k) for k in g.names}
        self.prepared = self.values()
        self.end = len(self.events)

    def change(self, event, new):
        k, pin = event.to
        old = event.send[1]
        assert self.g.view(k)[2] == ((pin, old),)
        self.g.change(k, pin, new)
        self.edits.append((len(self.events), k, pin, old, new))

    def give(self, who, port, value):
        """Fixed schedule independent of the values. All actions complete locally."""
        assert value in BITS
        g = self.g
        g.offer(who, port, value)
        names = g.names
        for _ in range(100):
            k = next((p for p in names if g.enabled(p)), None)
            if k is None:
                return
            e = g.step(k)
            self.events.append(e)
            if self.intermediate and k == "first" + self.intermediate[0] and e.send:
                assert self.kind in RELATIVE and e.to == ("second"+k[-1], "0")
                self.change(e, self.intermediate[1])
            if self.forced is not None and e.send and (k, e.send[0]) == ("reader", "answer"):
                self.change(e, self.forced)
        raise RuntimeError("unfinished work after the inspection bound")

    def values(self):
        return "".join(self.g.view(c)[0][-1] for c in self.cells)

    def replace(self, index, value):
        assert self.g.view("reader")[0] == "start"
        self.give(self.cells[index], "replace", value)

    def select(self, selector, contact, force=None):
        assert self.g.view("reader")[0] == "start"
        self.used = self.values()
        self.start = len(self.events)
        self.forced = force
        self.give("valve", "contact", contact)
        self.give("reader", "choose", selector)
        self.trial = self.events[self.start:]
        self.reads = [(e.part, e.send[1]) for e in self.trial if e.part in self.cells]
        self.answer, = [e.send[1] for e in self.trial
                        if e.part == "reader" and e.send[0] == "answer"]
        self.taken, = [e.incoming[1] for e in self.trial if e.part == "valve"
                       and e.incoming[0] == "test"]
        self.side = self.g.view("sites")[0]
        self.receipt, = [e.send[1] for e in self.trial if e.part == "sites"]
        assert len(self.edits) == int(self.intermediate is not None) + int(force is not None)
        assert all(e.part in self.late for e in self.trial)
        assert all(self.sealed[p] == self.g.view(p) for p in self.sealed if p not in self.late)
        assert all(not self.g.view(p)[2] for p in self.g.names)
        return self.side

    def report(self):
        def rows(seq):
            return [[e.part, e.before, e.incoming, e.after, e.send, e.to] for e in seq]
        return dict(kind=self.kind, prepared=self.prepared, used=self.used,
                    first=rows(self.events[:self.end]), cut=self.sealed,
                    replacements=rows(self.events[self.end:self.start]), edits=self.edits,
                    use=rows(self.trial), reads=self.reads, given=self.answer,
                    taken=self.taken, side=self.side, receipt=self.receipt)
