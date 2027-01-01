"""Logical worksheets from ada_trace, in Python 3.10+ with no dependencies.

These functions examine supplied requirements. They never run Ada. Row
indices in proofs start at zero. Positions in a write record start at one.
Invalid premises raise ValueError. A search limit or an unknown range is
reported in the result and does not imply impossibility.
"""

from itertools import product
from math import prod
import re


def writes(deliveries: str, contents: str) -> dict:
    """Recover the possible write positions from a complete store record.

    A change offers the old reading. An accepted offer equal to the old
    contents leaves no visible trace, so each such position is optional.
    """
    if (not isinstance(deliveries, str) or not isinstance(contents, str)
            or len(deliveries) != len(contents)
            or not re.fullmatch(r"[0-9]{1,256}", deliveries)
            or not re.fullmatch(r"[0-9-]{1,256}", contents)):
        raise ValueError("Give one digit per reading and one digit or dash per stored value. "
                         "Use the same length, from 1 to 256.")
    base = dict(deliveries=deliveries, contents=contents)

    def fail(position, why):
        return dict(base, possible=False, position=position, why=why)

    if contents[0] != "-":
        return fail(1, "The first reading sets up the comparison. The store must be empty.")
    forced, free = [], []
    for i in range(1, len(deliveries)):
        prior, old, now = deliveries[i-1], contents[i-1], contents[i]
        if deliveries[i] == prior:
            if now != old:
                return fail(i+1, "An unchanged reading cannot offer a write.")
        elif now != old:
            if now != prior:
                return fail(i+1, "A change can enter only the value just left.")
            forced.append(i+1)
        elif prior == old:
            free.append(i+1)
    latest = []
    if forced:
        latest = [forced[-1]] + [p for p in free if p > forced[-1]]
    return dict(base, possible=True, forced=forced, free=free,
                latest=latest, histories=str(2 ** len(free)))


def starts(n: int, k: int, a: int, b: int, staged: bool = False) -> dict:
    """Can a and b reach 0 and 1 respectively after k applications?

    A successful construction gives a complete map on range(n) and both
    paths. With distinct stages, one initial map and then identities suffice.
    """
    if type(n) is not int or not 2 <= n <= 64 or type(k) is not int or not 1 <= k <= 128:
        raise ValueError("Choose 2 to 64 symbols and 1 to 128 applications.")
    if type(staged) is not bool or any(type(x) is not int or not 0 <= x < n for x in (a, b)):
        raise ValueError("Give two starting symbols from this alphabet.")
    if a == b:
        reason = "same"
    elif (a, b) == (1, 0):
        reason = "reversed"
    elif a == 1 or b == 0:
        reason = "chain"
    else:
        reason = "direct"
    base = dict(n=n, k=k, a=a, b=b, staged=staged, possible=False, reason=reason)
    first = list(range(n))
    if reason == "same":
        return base
    if staged or reason == "direct":
        first[a], first[b] = 0, 1
    else:
        if reason == "reversed":
            # The least cycle length dividing 2k but not k.
            d = 2 * (k & -k)
            base["minimumCycle"] = d
            if d > n:
                return base
            placed = {0: 0, d // 2: 1}
            spare = iter(range(2, n))
        else:
            # The k-step map must take x to t and t to z. Feed x into
            # a shorter cycle, or place all three on a cycle of size n.
            d = next((j for j in range(2, n) if k % j), n)
            if d == n and (2*k) % n == 0:
                return base
            base["cycle"] = d
            x, t, z = (b, 1, 0) if a == 1 else (a, 0, 1)
            entry = (-k) % d
            placed = {0: t, k % d: z}
            if d == n:
                placed[entry] = x
            spare = (i for i in range(n) if i not in (t, z, x))
        ring = [placed[j] if j in placed else next(spare) for j in range(d)]
        for j, value in enumerate(ring):
            first[value] = ring[(j+1) % d]
        if reason == "chain" and d < n:
            first[x] = first[ring[entry]]
    rest = list(range(n)) if staged else first.copy()
    paths = []
    for end, start in enumerate((a, b)):
        path = [start, first[start]]
        while len(path) <= k:
            path.append(rest[path[-1]])
        if path[-1] != end:
            raise RuntimeError("Constructed rule failed the requested replies")
        paths.append(path)
    return dict(base, possible=True, first=first, rest=rest, paths=paths)


# Use the same string limits and trim characters as the JavaScript reader.
_SPACE = "\t\n\v\f\r \xa0\u1680\u2028\u2029\u202f\u205f\u3000\ufeff" + "".join(
    chr(i) for i in range(0x2000, 0x200b))
_CONTROL = re.compile(r"[\x00-\x08\x0b-\x1f\x7f-\x9f\u2028\u2029\u202a-\u202e\u2066-\u2069\ud800-\udfff]")
_BLANK = re.compile(r"\?[A-Za-z][A-Za-z0-9_]*")


def _units(s):
    return len(s.encode("utf-16-le", "surrogatepass")) // 2


def _cell(s):
    return {"gap": s} if s.startswith("?") else {"value": s}


def _read(text):
    if not isinstance(text, str) or len(text) > 30000 or _units(text) > 30000:
        raise ValueError("Use at most 30,000 characters.")
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    clean = re.sub(r"\A(?: *\n)+|(?:\n *)+\Z", "", text)
    parts = re.split(r"\n *\n", clean)
    if len(parts) > 2:
        raise ValueError("Use just one blank line before the optional ranges.")
    body = parts[0].removeprefix("\ufeff").strip("\n")
    if _CONTROL.search(body):
        raise ValueError("Remove control characters and keep each row on one line.")
    lines = body.split("\n")
    if not 3 <= len(lines) <= 145:
        raise ValueError("Give a heading and 2 to 144 complete rows.")
    sep = "\t" if "\t" in lines[0] else "|"
    if sep == "|" and "\t" in body:
        raise ValueError("Use one separator. A table headed with vertical bars cannot contain tabs.")
    cells = [[s.strip(_SPACE) for s in line.split(sep)] for line in lines]
    header = cells[0]
    if not 3 <= len(header) <= 11:
        raise ValueError("Use one label column and 2 to 10 fields. Separate them with tabs or vertical bars.")
    for line, row in enumerate(cells, 1):
        if len(row) != len(header):
            raise ValueError(f"Line {line} needs {len(header)} entries.")
        if any(not s or _units(s) > 120 for s in row):
            raise ValueError(f"Line {line} needs 1 to 120 characters per entry. "
                             "Include each value and withhold it later if needed.")
    if len(set(header)) != len(header):
        raise ValueError("Give each column a different heading.")
    if len({row[0] for row in cells[1:]}) != len(cells)-1:
        raise ValueError("Give each row a different label. The label cannot be an input.")
    fields = [f"f{i}" for i in range(1, len(header))]
    rows, table, names, domains = [], [], {}, {}
    for i, (label, *terms) in enumerate(cells[1:]):
        for s in terms:
            if s.startswith("?"):
                if not _BLANK.fullmatch(s):
                    raise ValueError("Start each blank with ? and a letter. Use letters, digits and underscores.")
                names[s] = None
        rows.append(dict(i=i, name=label, cells={f: _cell(s) for f, s in zip(fields, terms)}))
        table.append((tuple(terms[:-1]), terms[-1]))
    if not names:
        raise ValueError("Give a blank a name such as ?x, or use the ordinary reader for a completed table.")
    if len(parts) == 2:
        sep = "\t" if "\t" in parts[0].split("\n", 1)[0] else "|"
        for line in parts[1].split("\n"):
            if sep == "|" and "\t" in line:
                raise ValueError("Use the same separator in the rows and the ranges.")
            name, *values = [s.strip(_SPACE) for s in line.split(sep)]
            if name not in names or name in domains:
                raise ValueError("Each range must name a different blank from this table.")
            if (not 1 <= len(values) <= 24 or len(set(values)) != len(values)
                    or any(not v or _units(v) > 120 or v.startswith("?") or _CONTROL.search(v)
                           for v in values)):
                raise ValueError("Give each range 1 to 24 different literal values of up to 120 characters.")
            domains[name] = values
    data = dict(rows=rows, view=fields[:-1], target=fields[-1], columns=dict(zip(fields, header[1:])),
                domains=domains, names=list(names))
    return data, table


def _meet(a, b):
    if a is None or b is None:
        return b if a is None else a
    return [x for x in a if x in b]


def _filled(table, fill):
    for inputs, out in table:
        yield tuple(fill.get(s, s) for s in inputs), fill.get(out, out)


def _force(table, domains, fresh=False):
    """Equal inputs force equal replies. A reply may reappear as an input."""
    if fresh and domains:
        raise ValueError("Remove the ranges before granting unrestricted fresh labels.")
    parent = {s: s for inputs, out in table for s in (*inputs, out)}
    ranges = {s: domains.get(s) if s.startswith("?") else [s] for s in parent}
    missing = [s for s in parent if ranges[s] is None]

    def root(s):
        while parent[s] != s:
            parent[s] = parent[parent[s]]
            s = parent[s]
        return s

    def sign(s):
        r = root(s)
        values = ranges[r]
        # Literal values cannot start with '?', so a lone value and an
        # unresolved class name are always distinguishable.
        return values[0] if values and len(values) == 1 else r

    steps = []
    while True:
        first = {}
        for j, (inputs, out) in enumerate(table):
            key = tuple(map(sign, inputs))
            i = first.setdefault(key, j)
            earlier, other = table[i]
            if i == j or sign(other) == sign(out):
                continue
            left, right = root(other), root(out)
            before = [ranges[left], ranges[right]]
            common = _meet(*before)
            steps.append(dict(pair=[i, j], inputs=[list(map(_cell, row)) for row in (earlier, inputs)],
                              outputs=[_cell(other), _cell(out)], before=before, common=common))
            if common == []:
                return dict(refuted=True, steps=steps, unspecified=missing)
            parent[right] = left
            ranges[left] = common
            break  # Recompute input equality after each merge.
        else:
            break
    proof = dict(refuted=False, steps=steps, unspecified=missing)
    if fresh:
        fill, assigned, number = {}, {}, 0
        for s in missing:
            r = root(s)
            if ranges[r] is not None:
                fill[s] = ranges[r][0]
            else:
                if r not in assigned:
                    number += 1
                    while f"fresh{number}" in parent:
                        number += 1
                    assigned[r] = f"fresh{number}"
                fill[s] = assigned[r]
        rule = {}
        for inputs, out in _filled(table, fill):
            if rule.setdefault(inputs, out) != out:
                raise RuntimeError("An unrestricted witness does not fit")
        proof["witness"] = fill
    return proof


def _assignments(domains):
    # In the source the first range advances fastest.
    for values in product(*reversed(domains.values())):
        yield dict(zip(domains, reversed(values)))


def _solve(table, domains, visit):
    """Enumerate complete finite ranges. Keep within-fill and across-fill conflicts separate."""
    count = prod(map(len, domains.values()))
    if count > 4096 or count * len(table)**2 > 1_600_000:
        return dict(state="limit", why="Too many combinations to check here. Restore some cells or restrict the rows.")
    overall, targets, failures = {}, set(), {}
    prescribed = {out for _, out in table if not out.startswith("?")}
    possible = 0
    success = failure = common = across = None
    for fill in _assignments(domains):
        rows = list(_filled(table, fill))
        bad = []
        for j, (inputs, out) in enumerate(rows):
            targets.add(out)
            record = dict(i=j, input=list(inputs), out=out, fill=fill)
            first = overall.setdefault(inputs, record)
            if across is None and first["out"] != out:
                across = [first, record]
            for i in range(j):
                if rows[i][0] == inputs and rows[i][1] != out:
                    bad.append((i, j))
        if common is None:
            common = bad
        elif common:
            current = set(bad)
            common = [p for p in common if p in current]
        clash = None
        if bad:
            i, j = bad[0]
            clash = f"{i},{j}"
            failures[clash] = failures.get(clash, 0) + 1
            if failure is None:
                failure = dict(fill=fill, pair=[i, j])
        else:
            possible += 1
            if success is None:
                success = fill
        if visit:
            visit(fill, clash)
    if possible == 0:
        state = "none"
    elif possible < count:
        state = "mixed"
    else:
        state = "fixed" if across is None else "varies"
    return dict(state=state, count=count, possible=possible, fixed=across is None,
                firstSuccess=success, firstFailure=failure, across=across, possibleInputs=len(overall),
                prescribedOutputs=len(prescribed), differentOutputs=len(targets),
                unavoidables=[list(p) for p in common], failures=failures)


def _evaluate(table, domains, fresh, visit=None):
    proof = _force(table, domains, fresh)
    if fresh:
        return dict(state="none" if proof["refuted"] else "possible", proof=proof)
    missing = proof["unspecified"]
    if missing:
        result = dict(state="unknown", why="No range was supplied for " + ", ".join(missing) + ".")
    else:
        result = _solve(table, domains, visit)
    if proof["refuted"]:
        if result["state"] in ("unknown", "limit"):
            why = ("The number of possible fillings is unknown." if missing else
                   "The comparison exceeds the search limit.")
            return dict(state="none", possible=0, count=None, method="equality", proof=proof,
                        why=why + " Every filling fails.")
        if result["state"] != "none":
            raise RuntimeError("Equality proof disagrees with enumeration")
    if missing:
        # Try each finite choice. A surviving branch cannot establish that
        # any of its values are available to an unspecified blank.
        choices = {s: values for s, values in domains.items() if len(values) > 1}
        count = prod(map(len, choices.values()))
        if 1 < count <= 64 and count * len(table)**2 * (len(table[0][0])+1) <= 1_600_000:
            branches = []
            for fill in _assignments(choices):
                restricted = {s: [value] for s, value in fill.items()}
                branch = _force(table, domains | restricted)
                if not branch["refuted"]:
                    break
                branches.append(dict(fill=fill, proof=branch))
            else:
                return dict(state="none", possible=0, count=None, method="cases", branches=branches,
                            why="Every choice of the listed values leads to a contradiction. "
                                "The remaining blanks have no specified range.")
    if proof["steps"]:
        result["proof"] = proof
    return result


def _joined(table, domains, fresh, pair):
    """Identify two blanks, keeping all restrictions and any missing permission."""
    left, right = pair
    common = _meet(domains.get(left), domains.get(right))
    if common == []:
        return dict(state="none", why="Their two ranges have no value in common.")
    reduced = domains.copy()
    if common is not None:
        reduced[left] = common
    reduced.pop(right, None)
    result = _evaluate(list(_filled(table, {right: left})), reduced, fresh)
    missing = [s for s in pair if s not in domains]
    if common is None or not missing:
        return result
    # One known range bounds the search but grants no values to the other.
    why = ("The range for " + ", ".join(missing) + " is unknown. "
           "The other restrictions can only limit the candidates.")
    if result["state"] != "none":
        return dict(state="unknown", missing=missing, why=why)
    bound = {}
    if result.get("count") is not None:
        bound = dict(tested=result["count"], failures=result["failures"])
    evidence = {k: result[k] for k in ("proof", "branches") if k in result}
    return dict(state="none", possible=0, count=None, method="upper bound", **evidence,
                missing=missing, bound=bound, why=why + " Even allowing every remaining candidate, no assignment works.")


def blanks(text: str, unrestricted: bool = False, pair: list[str] | None = None) -> dict:
    """Examine one deterministic input-to-reply rule on a worksheet.

    Use tabs or vertical bars. The left column labels rows, the right column
    gives replies, and the remaining columns are inputs. Each ?name denotes
    one value everywhere. After an empty line, a range such as ?name|0|1
    permits exactly the two stated strings. Only unrestricted=True grants
    arbitrary fresh labels, and that option excludes explicit ranges.
    """
    if type(unrestricted) is not bool:
        raise ValueError("Choose whether to permit unrestricted fresh labels with True or False.")
    data, table = _read(text)
    names, domains = data["names"], data["domains"]
    if pair is not None and (not isinstance(pair, list) or len(pair) != 2 or pair[0] == pair[1]
                             or any(s not in names for s in pair)):
        raise ValueError("Select two different blank names present in the table.")
    singles = {s: set() for s in names}
    entries = {}

    def collect(fill, clash):
        if not clash:
            for s in names:
                singles[s].add(fill[s])
        if pair is None:
            return
        key = tuple(fill[s] for s in pair)
        if key not in entries:
            entries[key] = dict(values=list(key), tried=0, working=0, failures={}, example=None)
        entry = entries[key]
        entry["tried"] += 1
        if clash:
            failures = entry["failures"]
            failures[clash] = failures.get(clash, 0) + 1
        else:
            entry["working"] += 1
            if entry["example"] is None:
                entry["example"] = fill

    result = _evaluate(table, domains, unrestricted, collect)
    base = dict(data=data, allowFresh=unrestricted, result=result)
    if result.get("count") is not None and result["possible"]:
        base["values"] = {s: [v for v in domains[s] if v in singles[s]] for s in names}
        if pair is not None:
            keys = product(domains[pair[0]], domains[pair[1]])
            base["joint"] = dict(names=pair, entries=[entries[key] for key in keys])
    if pair is None:
        return base

    def witnessed(r):
        return r.get("firstSuccess") is not None or "witness" in r.get("proof", {})

    joined = _joined(table, domains, unrestricted, pair)
    if result["state"] == "none":
        status = "impossible"
    elif witnessed(joined):
        status = "compatible"
    elif joined["state"] != "none":
        status = "open"
    else:
        status = "different" if witnessed(result) else "conditional"
    base["comparison"] = dict(pair=pair, status=status, joined=joined)
    return base
