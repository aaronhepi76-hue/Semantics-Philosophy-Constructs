"""Examiner's separating continuations from What would one more reading need?

Only separate() is public. This is a finite, exhaustive construction for small
cuts. Neither the histories nor the assignments here belong to the recipient.
"""
from collections import Counter
from itertools import count, islice, permutations
from typing import NamedTuple


class _Past(NamedTuple):
    moves: Counter
    last: dict
    reserve: dict
    remaining: dict


def _alphabet(events):
    lines, controls = set(), set()
    for event in events:
        match event:
            case "move", str(p) if p:
                controls.add(p)
            case "read", str(i), b if i and type(b) is int and b in (0, 1):
                lines.add(i)
            case _:
                raise ValueError(f"bad event {event!r}")
    return lines, controls


def _past(events, lines, sites, d):
    moves, changes, debt = Counter(), Counter(), Counter()
    last = {}
    for event in events:
        if event[0] == "move":
            moves[event[1]] += 1
        else:
            _, line, bit = event
            if line in last and last[line] != bit:
                changes[line] += 1
                # Only a change can raise a prefix maximum.
                for p in sites:
                    debt[line, p] = max(debt[line, p], changes[line] - moves[p])
            last[line] = bit
    reserve = {(i, p): moves[p] + debt[i, p] - changes[i]
               for i in lines for p in sites}
    remaining = {}
    for mu in permutations(sites, len(lines)):
        cost = sum(debt[edge] for edge in zip(lines, mu))
        if cost <= d:
            remaining[mu] = d - cost
    if not remaining:
        raise ValueError("both pasts must be possible")
    return _Past(moves, last, reserve, remaining)


def _nearest(mu, options):
    return min(options, key=lambda nu: sum(x != y for x, y in zip(mu, nu)),
               default=None)


def _moves(p, n):
    return [("move", p)] * n


def _readings(i, first, n):
    return [("read", i, first ^ (j % 2)) for j in range(n)]


def separate(A, B, d, alarms=False):
    """Return None for equivalent legal pasts, else (case, tuple of events).

    For 'assignment', 'allowance', 'free-count' and 'reserve', both extended
    histories are possible and at least one direction differs. Only 'alarm'
    makes one history impossible, and only when alarms is true and the two
    truthful descriptions agree.
    """
    if type(d) is not int or d < 0:
        raise ValueError("d must be a nonnegative integer")
    A, B = tuple(A), tuple(B)
    lines_a, controls_a = _alphabet(A)
    lines_b, controls_b = _alphabet(B)
    if lines_a != lines_b:
        raise ValueError("registered lines differ")
    lines = tuple(sorted(lines_a))
    controls = tuple(sorted(controls_a | controls_b))
    used = lines_a | controls_a | controls_b
    fresh = (f"probe{j}" for j in count() if f"probe{j}" not in used)
    # Up to m unnamed sites for m lines, plus one substitute. Naming a
    # particular fresh site in a probe must not make it spuriously compulsory.
    sites = controls + tuple(islice(fresh, len(lines) + 1))
    new, costly, spare = islice(fresh, 3)
    a, b = (_past(events, lines, sites, d) for events in (A, B))
    da, db = a.remaining, b.remaining

    def expose(case, mu, nu, prefix=()):
        """mu works on one side only. nu is a closest rival on the other."""
        word = list(prefix)
        upper = a.moves | b.moves
        upper.update(e[1] for e in prefix if e[0] == "move")
        for line, p, q in zip(lines + (new,), mu, nu):
            # A fresh bound at each row includes all earlier probe moves.
            # Outsiders fail even if the first bit repeats. Selected sites
            # pay nothing extra even if it changes.
            n = max(upper.values(), default=0) + d + 2
            for site in dict.fromkeys((p, q)):
                word.extend(_moves(site, n + 1))
                upper[site] += n + 1
            word.extend(_readings(line, 0, n))
        # Any other surviving rival would agree with mu on more rows.
        return case, tuple(word)

    def charge(case, mu, amount, prefix=()):
        # The fresh options cost amount and zero. The spare extension is
        # a closest rival because it differs from the lost one in one row.
        h = d + 1
        word = list(prefix) + [("read", new, 0)]
        word.extend(_moves(costly, h - amount))
        word.extend(_moves(spare, h))
        word.extend(_readings(new, 1, h))
        return expose(case, mu + (costly,), mu + (spare,), word)

    # 1. Compare entire placements before examining any numerical fields.
    for left, right in ((da, db), (db, da)):
        for mu in left:
            if mu not in right:
                return expose("assignment", mu, _nearest(mu, right))

    # 2. Exhaust the larger residual on a fresh line.
    for mu in da:
        if da[mu] != db[mu]:
            return charge("allowance", mu, max(da[mu], db[mu]))

    # 3. Test a count only at a site that some placement leaves free.
    for p in controls:
        if a.moves[p] == b.moves[p]:
            continue
        mu = next((m for m in da if p not in m), None)
        if mu is not None:
            n = min(a.moves[p], b.moves[p]) + da[mu] + 1
            word = [("read", new, 0)] + _moves(spare, n) + _readings(new, 1, n)
            return expose("free-count", mu + (p,), mu + (spare,), word)

    # 4. A differing pair of t values tests either reserve or last bit.
    # Defer an alarm-only distinction until every other row has been tried.
    alarm = None
    for j, line in enumerate(lines):
        for p in sites:
            mu = next((m for m in da if m[j] == p), None)
            if mu is None:
                continue
            for bit in (0, 1):
                ta, tb = (past.reserve[line, p] - (bit != past.last[line])
                          for past in (a, b))
                if ta != tb:
                    break
            else:
                continue
            # One operation and k changes after bit charge exactly one on
            # the smaller-t side at this link, zero on the larger-t side.
            k = min(ta, tb) + 2
            word = _moves(p, 1)
            nu = _nearest(mu, (m for m in da if m[j] != p or da[m] > 0))
            if nu is not None and nu[j] != p:
                word.extend(_moves(nu[j], k + 1))
            word.extend(_readings(line, bit, k + 1))
            if nu is None:
                if alarms and alarm is None:
                    alarm = "alarm", tuple(word)
            elif da[mu]:
                # mu itself survives on both sides with unequal residuals.
                return charge("reserve", mu, da[mu], word)
            else:
                # Every survivor on the smaller-t side was a candidate for
                # nu. Protecting its site above keeps this nearest one legal.
                return expose("reserve", mu, nu, word)
    return alarm
