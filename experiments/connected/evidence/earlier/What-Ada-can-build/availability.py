"""A return may reach a record, an action, both or neither.
The first two replies exist before a new mark has become usable."""
from acts import Expressions,Registrations,encode
from itertools import product


class Opening(Expressions):
    def __init__(self,seed,wait=False):
        super().__init__(seed)
        self.wait=wait
        self.buffer=[]
        self.after=[]

    def arrive_at(self,ticks,report_ticks=None,admit=True):
        op,refs,values=self.pending
        self.pending=None
        mark=self.reader.receive(ticks)
        self.events.append((op,refs,mark))
        reading=mark if report_ticks is None else self.reader.receive(report_ticks)
        self.log.observe(op,values,reading)
        if mark is not None and admit:self.buffer.append((mark,len(self.events)-1))
        if not self.wait or len(self.events)>2:
            for m,t in self.buffer:self.available(m,t)
            self.buffer=[]
        self.after.append((int(len(self.marks)>1),tuple(self.queue)))


class Deadline:
    """An automatic early signal can be used before the next reply.
    No source identity or history of the named versions is available."""
    def __init__(self,book):
        self.store=dict(book)

    def enter(self,seed,value):
        registered=self.store.get(('availability',(seed,value)),())
        if len(registered)!=1:return None
        return (value,seed) if registered[0] else ()


def opening_record(reports):
    ledger=Registrations()
    for seed,value,status in reports:
        ledger.observe('availability',(seed,value),status)
    return ledger.carry(),ledger.effects()
