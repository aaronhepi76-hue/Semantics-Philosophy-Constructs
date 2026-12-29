"""Ordinary sharing since reset, via site trials and separate matchings."""
from collections import Counter, defaultdict
from heapq import nsmallest
from itertools import accumulate, product
from operator import xor

from matching import costs


def _admits(link, trial):
    a, first, tight = link
    h, initial = trial
    return a < h or (a == h and (not tight or initial in (None, first)))


def _trials(sites, d, common):
    """Choose the sites that need joint decisions, then fund positive counts."""
    base = {}
    disputed = set()
    paid = []
    for site, links in sites.items():
        # Free anonymous links can always use separate, untouched sites.
        positive = {i[0] for i, (a, _, _) in links.items() if a}
        votes = defaultdict(lambda: (set(), set()))
        for (part, _), (a, first, tight) in links.items():
            if common and tight and (a or site is not None):
                votes[a][first].add(part)
        # At h only the ties a=h can constrain the initial bit. Opposing
        # demands within just one part cannot both be selected there.
        split = {h for h, (lo, hi) in votes.items() if lo and hi and len(lo | hi) > 1}
        if len(positive) < 2 and not split:
            continue  # at most one selected line pays, at its local charge
        if site is not None:
            base[site] = (0, None)
            if 0 in split:
                disputed.add(site)

        # A least sufficient count is the largest selected a, plus one
        # exactly when its tight ties disagree.
        levels = {a for a, _, _ in links.values() if a} | {a + 1 for a in split if a < d}
        for h in sorted(levels):
            for b in ((0, 1) if h in split else (None,)):
                limit = 1
                if site is None:
                    users = Counter(i[0] for i, link in links.items()
                                    if link[0] and _admits(link, (h, b)))
                    if len(users) < 2:
                        continue
                    # Indistinguishable copies can be numbered from one
                    # afresh within each part. More copies are redundant.
                    limit = max(users.values())
                paid.append((site, (h, b), limit))

    # Enumerate only affordable multisets. Zero-count sites do not add
    # depth, and only disputed zero-count sites need two settings.
    pending = [(0, d, (), ())]
    while pending:
        start, left, chosen, anonymous = pending.pop()
        funded = dict(chosen)
        free = sorted(disputed - funded.keys())
        named = base | funded
        if not free:
            yield left, named, anonymous
        else:
            # A first bit and successive changes enumerate all settings.
            # Try complementary alternating settings first so wide, open
            # displays can finish as soon as every link has been seen.
            for changes in product((1, 0), repeat=len(free) - 1):
                for first in (0, 1):
                    bits = accumulate(changes, xor, initial=first)
                    settings = {p: (0, b) for p, b in zip(free, bits)}
                    yield left, named | settings, anonymous
        if left:
            for k in range(start, len(paid)):
                site, trial, limit = paid[k]
                h = trial[0]
                if site in funded or h > left:
                    continue
                if site is None:
                    for n in range(1, min(limit, left // h) + 1):
                        copies = anonymous + (trial,) * n
                        pending.append((k + 1, left - n * h, chosen, copies))
                else:
                    pending.append((k + 1, left - h, chosen + ((site, trial),), anonymous))


def _weights(i, links, named, anonymous):
    # Strings are named sites, integers shared anonymous copies, and
    # each row's own tuple a private anonymous site of its choice.
    row = {}
    for p, link in links.items():
        if p is None:
            row[i] = link[0]
            if link[0]:
                for j, trial in enumerate(anonymous):
                    if _admits(link, trial):
                        row[j] = 0
        elif p not in named:
            row[p] = link[0]
        elif _admits(link, named[p]):
            row[p] = 0
    return row


def _match(rows):
    """Minimum in one part, and the extra cost of requiring each link."""
    m = len(rows)
    # Keep m cheapest columns per row. Even with one link forced, each
    # other row has at most m-1 blocked columns and can leave the rest
    # unused. One spare column can thus stand for any omitted forced link.
    columns = dict.fromkeys(p for row in rows.values()
                            for p in nsmallest(m, row, key=row.get))
    if len(columns) < m:
        return None
    index = {p: j for j, p in enumerate(columns)}
    square = []
    for row in rows.values():
        spare = min((w for p, w in row.items() if p not in columns), default=None)
        square.append([row.get(p) for p in columns] + [spare])
    width = len(columns) + 1
    square.extend([[0] * width] * (width - m))
    total, pins = costs(square)
    if total is None:
        return None
    extra = {}
    for r, (i, row) in enumerate(rows.items()):
        for p, w in row.items():
            j = index.get(p, -1)
            if pins[r][j] is not None:
                # For an omitted column replace the cheapest spare cost
                # by its actual weight. The other rows use kept columns.
                delta = pins[r][j] - total + w - square[r][j]
                name = p if isinstance(p, str) else None
                key = i, name
                extra[key] = min(extra.get(key, delta), delta)
    return total, extra


def solve(rows, d, common=True):
    """All possible sites per (part, line), or None for joint conflict.

    Each row maps a name or None (any unoperated site) to (minimum charge,
    first bit, tight). Tight means a positive charge or a delivery at
    equality. With independent inversions the bit and tightness are ignored.
    """
    parts = defaultdict(dict)
    sites = defaultdict(dict)
    for i, links in rows.items():
        allowed = {p: link for p, link in links.items() if link[0] <= d}
        if not allowed:
            return None
        parts[i[0]][i] = allowed
        for p, link in allowed.items():
            sites[p][i] = link

    possible = {i: set() for i in rows}
    missing = sum(map(len, sites.values()))
    for left, named, anonymous in _trials(sites, d, common):
        extra = {}
        for part in parts.values():
            result = _match({i: _weights(i, links, named, anonymous)
                             for i, links in part.items()})
            if result is None or result[0] > left:
                break
            minimum, penalties = result
            left -= minimum
            extra.update(penalties)
        else:
            # The other parts can stay at their own minima for any one pin.
            for (i, p), delta in extra.items():
                if delta <= left and p not in possible[i]:
                    possible[i].add(p)
                    missing -= 1
            if not missing:
                break
    if any(not row for row in possible.values()):
        return None
    return {i: frozenset(row) for i, row in possible.items()}
