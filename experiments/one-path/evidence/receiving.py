"""Two later activities. Their only input is the value on one port per cycle.

A missed frame gets an empty position from an independent local schedule.
There is no external time, history name or lower state in either recipient.
"""


class Strip:
    def __init__(self, keep=True):
        self.keep = keep
        self.past = []

    def accept(self, frame):
        mark = "?" if frame is None else self.place(frame)
        if self.keep:
            self.past.append(mark)
        return mark

    def repeat(self):
        return tuple(self.past)


class Comparison(Strip):
    def place(self, result):
        if result not in ((), (0,), (1,)):
            raise ValueError(result)
        return str(result[0]) if result else "-"


class Intervals(Strip):
    def place(self, ages):
        if any(type(n) is not int or not 1 <= n <= 9 for n in ages):
            raise ValueError(ages)
        # Report values set new local timers, every cycle with a common start.
        remaining = list(ages)
        row = []
        for _ in range(9):
            remaining = [t - 1 for t in remaining if t > 0]
            row.append("*" if 0 in remaining else ".")
        return "".join(row)


def ports(lower, acts):
    # Full age report is an added output, explicitly read from this group.
    # In these trials the first comparison was started in that group.
    assert lower.pulses == [4, 5] and acts[1] == ((1,), (1,), 5)
    assert acts[0].tick == 5
    return acts[0].deposits, tuple(sorted(lower.table.current(4)))
