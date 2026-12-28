"""Actions and observations at a repeatable contact. Each replay starts at
the opening. No list of states or transition table enters the process."""
from collections import deque
from itertools import product


class Reach:
    def __init__(self,contacts,available,extend=True):
        self.acts=tuple(product(contacts,available))
        self.extend=extend
        self.routes={}
        self.after={}
        self.receipts=[]
        self.collisions=[]

    def activity(self):
        waiting=deque([()])
        while waiting:
            route=waiting.popleft()
            display=yield None
            frames=[display]
            for move in route:
                before=display
                display=yield move
                frames.append(display)
                v=self.after.setdefault((before,move),set())
                if v and display not in v:
                    self.collisions.append((before,move,tuple(sorted(v)),display))
                v.add(display)
            self.receipts.append((route,tuple(frames)))
            if display not in self.routes:
                self.routes[display]=route
                if self.extend or not route:
                    waiting.extend(route+(a,) for a in self.acts)


def engage(process,device):
    flow=process.activity()
    move=next(flow)
    while True:
        frame=device(move)
        try:move=flow.send(frame)
        except StopIteration:return
