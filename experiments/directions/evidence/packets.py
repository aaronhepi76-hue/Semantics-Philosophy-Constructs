"""The receiver for two indistinguishable marks and consistent signed turns.

A directed wire 2*i+b leaves contact i's end with time role b, early=0.
Indices name connections in the simulation only. Each arrival is offered
(outgoing wire, signed turn) for each distinct other contact at that meeting.
"""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from local import incidence, permissions


IMPOSSIBLE, VARIABLE, COMPULSORY, SIGNAL = 1, 0, 2, 4


class Routing:
    def __init__(self, size, links, turns, opened, K):
        """Begin after permissions. Retain every original wire for communication."""
        self.K = K
        self.links = links
        self.size = size
        self.at = tuple(v for u, w in links for v in (w, u))
        graph = incidence(size, links, opened)
        self.status = []
        self.next = {}
        for i, (u, v) in enumerate(links):
            if not opened >> i & 1:
                self.status.append(IMPOSSIBLE)
            elif len(graph[u]) == 1:
                assert len(graph[v]) == 1
                self.status.append(COMPULSORY)
            else:
                self.status.append(VARIABLE)
                for d in (2*i, 2*i+1):
                    # The sign is the sole preference. No two exits can tie.
                    exits = {s: e for e, s in turns[d] if opened >> (e//2) & 1}
                    assert len(exits) == len(graph[self.at[d]])-1
                    turn = max(exits)
                    self.next[d] = (exits[turn], turn)

    def launch(self, marks):
        """One status at each meeting and at most one state per directed wire."""
        flags = [0]*self.size
        active = {}
        for i in marks:
            status = self.status[i]
            for b in (0, 1):
                d = 2*i+b
                if status == VARIABLE:
                    active[d] = (b, 0, None)
                else:
                    flags[self.at[d]] |= status
        return flags, active

    def advance(self, marks, flags, active, *, use_role=True):
        """One synchronous transition. Only the examiner reads the stops."""
        moving, stops = {}, {}
        for d, (start, total, opposite) in active.items():
            e, turn = self.next[d]
            assert e not in moving and e not in stops
            total = (total+turn) % 8
            if e//2 in marks:
                if opposite is not None:
                    raised = total == 0 or (use_role and opposite)
                    if raised:
                        flags[self.at[e]] |= SIGNAL
                    stops[e] = (start, total, opposite, raised)
                    continue
                opposite = (e % 2 != start)
            moving[e] = (start, total, opposite)
        return moving, stops

    def collect(self, flags, *, use_fixed=True):
        """Broadcast the three bits over the original graph, in parallel."""
        for _ in range(2*self.K):
            after = flags.copy()
            for u, v in self.links:
                after[u] |= flags[v]
                after[v] |= flags[u]
            if after == flags:
                break  # examiner omits the fixed tail
            flags = after
        fixed = IMPOSSIBLE | COMPULSORY
        return tuple(bool(f & SIGNAL or (use_fixed and f & fixed == fixed))
                     for f in flags)

    def form(self, marks, *, use_role=True, use_fixed=True):
        flags, active = self.launch(marks)
        for _ in range(4*self.K):
            if not active:
                break  # no subsequent packet can start
            active, _ = self.advance(marks, flags, active, use_role=use_role)
        assert not active
        return self.collect(flags, use_fixed=use_fixed)


def prepare(size, links, turns, K):
    """No movement list or examiner permission mask enters this route."""
    opened, log = permissions(size, links, K, D=4)
    return Routing(size, links, turns, opened, K), log


def read(retained, pulse):
    """Each wire is read separately before any pooling. All earlier inputs are gone."""
    return tuple(gate and pulse for gate in retained)
