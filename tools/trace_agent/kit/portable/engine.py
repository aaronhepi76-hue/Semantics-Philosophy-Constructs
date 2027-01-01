"""Literal table comparisons for the Fable reader, with no third-party imports.

make(text, roles) produces a fable-question-1 packet. calculate(packet, mode)
returns the same value and machine evidence as the corresponding reader mode.
Only the literal custom case is supported. No history or model is executed.

The sibling JavaScript sources specify the rules, limits, and witness order.
In particular, f1 is the first field *after* the label and row indices start
at zero. Hiding a value affects the calculation, not the saved source.
"""

from __future__ import annotations

import json
import re
from copy import deepcopy
from functools import lru_cache
from itertools import combinations
from pathlib import Path


_LOGIC = "0a003cdbe862e027a7101d667f6a9ee8982b9dd6ac5448601de254c55bdde07b"
_EDITION = Path(__file__).resolve().parent.parent / "engine" / "edition.json"
_TRIM = (" \t\r\n\v\f\u00a0\u1680\u2028\u2029\u202f\u205f\u3000\ufeff"
         + "".join(chr(i) for i in range(0x2000, 0x200B)))
_CONTROL = re.compile(r"[\x00-\x08\x0b-\x1f\x7f-\x9f\u2028\u2029\u202a-\u202e\u2066-\u2069\ud800-\udfff]")


def _need(ok, why):
    if not ok:
        raise ValueError(why)


@lru_cache(maxsize=1)
def _edition_logic(path, _revision):
    # A memory replay can open many questions against the same edition.
    return json.loads(path.read_text(encoding="utf-8"))["logic"]


def _logic():
    try:
        st = _EDITION.stat()
        logic = _edition_logic(_EDITION, (st.st_dev, st.st_ino, st.st_size, st.st_mtime_ns, st.st_ctime_ns))
    except (OSError, ValueError, TypeError, KeyError) as exc:
        raise ValueError("Cannot read the bundled comparison version.") from exc
    _need(logic == _LOGIC, "The bundled rules differ from this Python reader.")
    return logic


def _json(obj):
    return json.dumps(obj, ensure_ascii=False, allow_nan=False, separators=(",", ":"))


def _size_check(packet):
    try:
        size = len(_json(packet).encode("utf-8"))
    except (TypeError, ValueError, RecursionError) as exc:
        raise ValueError("Supply a valid JSON question.") from exc
    _need(size <= 250000, "Check the saved question size.")


def _length(text):
    # Reader limits count JavaScript UTF-16 code units.
    return len(text.encode("utf-16-le", errors="surrogatepass")) // 2


def _integer(value):
    return type(value) is int or (type(value) is float and value.is_integer())


def _note(text):
    _need(isinstance(text, str) and _length(text) <= 8000,
          "Notes must contain at most 8,000 characters.")


class _Table:
    """tables.js and the custom case of Trace.validate."""

    def __init__(self, text):
        _need(isinstance(text, str) and _length(text) <= 30000, "Use at most 30,000 characters.")
        text = text.removeprefix("\ufeff").replace("\r\n", "\n").replace("\r", "\n").strip("\n")
        _need(not _CONTROL.search(text), "Remove control characters and keep each row on one line.")
        lines = text.split("\n")
        _need(3 <= len(lines) <= 145, "Give a heading and 2 to 144 complete rows.")
        sep = "\t" if "\t" in lines[0] else "|"
        _need(sep != "|" or "\t" not in text, "Use one separator. A table headed with vertical bars cannot contain tabs.")
        cells = [[x.strip(_TRIM) for x in line.split(sep)] for line in lines]
        width = len(cells[0])
        _need(3 <= width <= 11, "Use one label column and 2 to 10 fields. Separate them with tabs or vertical bars.")
        for line, row in enumerate(cells, 1):
            _need(len(row) == width, f"Line {line} needs {width} entries.")
            _need(all(1 <= _length(x) <= 120 for x in row),
                  f"Line {line} needs 1 to 120 characters per entry. Include each value and withhold it later if needed.")
        _need(len(set(cells[0])) == width, "Give each column a different heading.")
        _need(len({row[0] for row in cells[1:]}) == len(cells) - 1,
              "Give each row a different label. The label cannot be an input.")
        self.source = "\n".join("\t".join(row) for row in cells)
        self.fields = [f"f{i}" for i in range(1, width)]
        self.columns = dict(zip(self.fields, cells[0][1:]))
        self.rows = [dict(zip(self.fields, row[1:])) for row in cells[1:]]

    def blank(self):
        view, target = self.fields[:-1], self.fields[-1]
        carry = dict(legacy="", before=view[:1], after=view[1:], uses=[target], budget=1, full=False)
        return dict(case="custom", carry=carry, view=view, target=target, hide=[], skip=[],
                    withhold=[], reads=2, early=[], mode="records")

    def select(self, q):
        _need(isinstance(q, dict) and q.keys() == self.blank().keys(), "Unexpected fields in question.")
        _need(q["case"] == "custom" and q["mode"] == "records", "Only custom literal tables are supported.")
        h = q["carry"]
        _need(isinstance(h, dict) and set(h) == {"after", "before", "budget", "full", "legacy", "uses"}
              and isinstance(h["legacy"], str) and _integer(h["budget"]) and h["budget"] in range(4)
              and type(h["full"]) is bool and all(isinstance(h[k], list) for k in ("before", "after", "uses"))
              and 1 <= len(h["uses"]) <= 3, "Invalid message comparison.")
        _need(not h["full"], "The full grid is unavailable for a literal table.")
        roles = h["before"] + h["after"] + h["uses"] + ([h["legacy"]] if h["legacy"] else [])
        _need(all(k in self.fields for k in roles) and len(set(roles)) == len(roles),
              "Each field must have one role.")
        for k in ("view", "hide", "skip", "withhold", "early"):
            vals = q[k]
            _need(isinstance(vals, list)
                  and all(_integer(x) if k == "skip" else isinstance(x, str) for x in vals)
                  and len(vals) == len(set(vals)), f"Invalid {k}.")
        _need(_integer(q["reads"]) and q["reads"] in (1, 2, 3)
              and all(k in self.fields for k in q["early"]), "Invalid consultation grant.")
        _need(q["target"] in self.fields and q["target"] not in q["view"],
              "A result cannot serve as its own input.")
        _need(all(k in self.fields for k in q["view"]), "Unknown field.")
        _need(not q["withhold"], "Unknown extra reading.")
        _need(all(0 <= i < len(self.rows) for i in q["skip"]), "Unknown case row.")
        self.hidden = set(q["hide"])
        if self.hidden:
            _need(self.hidden <= {f"{i}.{k}" for i in range(len(self.rows)) for k in self.fields},
                  "Unknown reading.")
        self.ids = [i for i in range(len(self.rows)) if i not in q["skip"]]
        self.q = q

    def missing(self, i, field):
        return f"{i}.{field}" in self.hidden


def make(text: str, roles: dict) -> dict:
    """Use {} for defaults. A supplied carry object replaces all Keep roles."""
    table = _Table(text)
    _need(isinstance(roles, dict), "Supply a field settings object.")
    allowed = {"view", "target", "carry", "reads", "early", "hide", "skip", "note"}
    for k in roles:
        _need(k in allowed, f"Unknown field setting {k}")
    q = table.blank()
    q.update({k: v for k, v in roles.items() if k != "note"})
    table.select(q)
    note = roles.get("note", "")
    _note(note)
    packet = dict(format="fable-question-1", case="custom", source=table.source,
                  logic=_logic(), question=q, note=note)
    _size_check(packet)
    packet = deepcopy(packet)
    # JSON.stringify normalizes integer-valued numbers, including -0.
    saved = packet["question"]
    saved["reads"] = int(saved["reads"])
    saved["skip"] = [int(i) for i in saved["skip"]]
    saved["carry"]["budget"] = int(saved["carry"]["budget"])
    return packet


def _open(packet):
    _need(isinstance(packet, dict) and set(packet) == {"format", "case", "source", "logic", "question", "note"},
          "Unexpected fields in file.")
    _size_check(packet)
    _need(packet["case"] == "custom" and packet["format"] == "fable-question-1",
          "Only custom literal question packets are supported.")
    table = _Table(packet["source"])
    _need(table.source == packet["source"] and packet["logic"] == _logic(),
          "The comparison or rules changed. Open this question with its original reader.")
    _note(packet["note"])
    table.select(packet["question"])
    return table


# reason.js. Distinct visible inputs separate a pair even when its outcome is
# withheld. A missing outcome still prevents the whole lookup from closing.
def _infer(t):
    target, view = t.q["target"], t.q["view"]
    pairs, conflicts, gaps = [], [], []
    different = 0
    for i, j in combinations(t.ids, 2):
        a, b = t.rows[i], t.rows[j]
        unknown = [k for k in view if t.missing(i, k) or t.missing(j, k)]
        keys = [k for k in view if k not in unknown and a[k] != b[k]]
        req = None if t.missing(i, target) or t.missing(j, target) else a[target] != b[target]
        if req is False:
            status = "same outcome"
        elif keys:
            status = "separated"
        elif req is None or unknown:
            status = "unresolved"
        else:
            status = "collision"
        different += bool(req)
        pair = dict(i=i, j=j, keys=keys, unknown=unknown, req=req, status=status)
        pairs.append(pair)
        if status == "collision":
            conflicts.append(pair)
        if status == "unresolved":
            gaps.append(pair)
    missing = [i for i in t.ids if t.missing(i, target)]
    state = ("conflict" if conflicts else "empty" if not pairs else "open" if gaps or missing
             else "fits" if different else "constant")
    return dict(state=state, active=t.ids, pairs=pairs, conflicts=conflicts, gaps=gaps,
                different=different, missing=missing)


def _minimal(t, inferred, allowed):
    # Each unequal target pair contributes one set of visible differences.
    # Retain the inclusion-minimal ways to hit all these sets, in reader order.
    if not inferred["pairs"] or inferred["missing"]:
        return []
    keys = [k for k in allowed if k != t.q["target"]]
    constraints = {}
    for pair in inferred["pairs"]:
        if pair["req"]:
            i, j = pair["i"], pair["j"]
            bits = sum(1 << z for z, k in enumerate(keys)
                       if not t.missing(i, k) and not t.missing(j, k) and t.rows[i][k] != t.rows[j][k])
            if not bits:
                return []
            constraints[bits] = None
    keep = [0]
    for bits in constraints:
        choices = {}
        for m in keep:
            if m & bits:
                choices[m] = None
            else:
                left = bits
                while left:
                    choices[m | (left & -left)] = None
                    left &= left - 1
        keep = [m for m in choices if not any(n != m and m & n == n for n in choices)]
    return sorted(([keys[i] for i in _members(m)] for m in keep), key=len)


def _question(t):
    result = _infer(t)
    result["constraints"] = dict(kind="examiner",
                                 note="No recipient is assigned this question. The comparison is retrospective.")
    result["minima"] = _minimal(t, result, t.fields)
    return result


# plan.js. For a negative proof, a hidden input may reveal its row for free.
# Only a block that survives this concession establishes impossibility.
def _tree(rows, goal, ids, fields, budget, early=(), fixed=False, missing=None, gift=False):
    def visit(group, remaining, time):
        i = group[0]
        result = rows[i][goal]
        j = next((x for x in group if rows[x][goal] != result), None)
        if j is None:
            return dict(state="settled", result=result, rows=group)
        if not remaining or time == 0:
            return dict(state="blocked", pair=[i, j], cause="limit" if time == 0 else "expired")
        reasons = []
        for k in (remaining[:1] if fixed else remaining):
            if not gift and missing and any(missing(x, k) for x in group):
                continue
            later = [f for f in remaining if f != k and f not in early]
            branches = {}
            for x in group:
                if not missing or not missing(x, k):
                    branches.setdefault(rows[x][k], []).append(x)
            answers = []
            for value, branch in branches.items():
                step = visit(branch, later, time - 1)
                if step["state"] == "blocked":
                    reasons.append(dict(field=k, value=value, step=step))
                    break
                answers.append(dict(value=value, step=step))
            else:
                return dict(state="read", field=k, answers=answers)
        return dict(state="blocked", reasons=reasons)

    return visit(ids, fields, budget)


def _inspect(t):
    q = t.q
    goal, fields, budget, early = q["target"], q["view"], q["reads"], q["early"]
    known = [i for i in t.ids if not t.missing(i, goal)]
    if not known:
        return dict(state="open")
    if len(known) == len(t.ids):
        good = _tree(t.rows, goal, t.ids, fields, budget, early, missing=t.missing)
        if good["state"] != "blocked" or not any(t.missing(i, k) for k in fields for i in t.ids):
            return good
    easier = _tree(t.rows, goal, known, fields, budget, early, missing=t.missing, gift=True)
    return easier if easier["state"] == "blocked" else dict(state="open")


def _plan(t):
    initial, q = _infer(t), t.q
    if len(t.ids) < 2:
        return dict(state="empty")
    if initial["conflicts"]:
        pair = initial["conflicts"][0]
        return dict(state="conflict", pair=[pair["i"], pair["j"]])
    complete = [k for k in q["view"] if not any(t.missing(i, k) for i in t.ids)]
    masked = len(complete) != len(q["view"]) or bool(initial["missing"])
    ways = _minimal(t, initial, complete)
    early = q["early"]
    eligible = [sorted(s, key=lambda x: x not in early) for s in ways if sum(k in early for k in s) <= 1]
    fixed = next((s for s in eligible if len(s) <= q["reads"]), None)
    # The empty list is a valid fixed plan when the result is constant.
    plan = (_tree(t.rows, q["target"], t.ids, fixed, q["reads"], early, fixed=True)
            if fixed is not None else _inspect(t))
    if plan["state"] == "open":
        return dict(state="open", masked=masked)
    _need(fixed is None or plan["state"] != "blocked", "Fixed strategy was incorrectly ruled out.")
    state = "fixed" if fixed is not None else "blocked" if plan["state"] == "blocked" else "adaptive"
    return dict(state=state, masked=masked, separate=bool(ways), fixed=fixed, plan=plan, ways=ways, eligible=eligible)


# Partitions use one bit per type. Anchor each block at the first unused bit
# to enumerate unlabelled partitions once and break ties as the reader does.
def _members(mask):
    return [i for i in range(mask.bit_length()) if mask & (1 << i)]


def _mask(group):
    return sum(1 << i for i in group)


def _blocks(mask):
    first = mask & -mask
    g = mask
    while g:
        if g & first:
            yield g
        g = (g - 1) & mask


def _counts(can):
    """Minimum number of admissible blocks for every subset."""
    cost = [0]
    for m in range(1, len(can)):
        if can[m]:
            cost.append(1)
            continue
        best = len(can)
        for g in _blocks(m):
            if can[g]:
                best = min(best, 1 + cost[m ^ g])
                if best == 2:
                    break
        _need(best < len(can), "No code for an individually feasible case.")
        cost.append(best)
    return cost


def _optimal(cost, m):
    return (g for g in _blocks(m) if cost[g] == 1 and cost[m ^ g] + 1 == cost[m])


def _parts(cost, m):
    while m:
        g = next(_optimal(cost, m))
        yield g
        m ^= g


def _divide_units(units, can):
    # Each unit is an indivisible group of early types.
    joined = [0]
    for m in range(1, 1 << len(units)):
        first = m & -m
        joined.append(joined[m ^ first] | units[first.bit_length() - 1])
    cost = _counts([can[g] for g in joined])
    return [_members(joined[g]) for g in _parts(cost, len(joined) - 1)]


def _permissions(r):
    if r["method"] == "groups":
        return [v == 1 for v in r["joint"]["counts"]]
    groups = [_mask(g) for g in r["joint"]["parts"]]
    return [bool(m) and any(g & m == m for g in groups) for m in range(1 << len(r["types"]))]


class _Keep:
    """carry.js. Group identical early records before considering any use."""

    def __init__(self, t):
        self.t = t
        self.h = t.q["carry"]
        self.before = self.h["before"]
        self.uses = self.h["uses"]
        self.budget = self.h["budget"]
        self.after = self.h["after"] if self.budget else []
        self.types = []

    def record(self, i, keys):
        return tuple(self.t.rows[i][k] for k in keys)

    def tree(self, group, use):
        ids = [row for i in group for row in self.types[i]["rows"]]
        return _tree(self.t.rows, use, ids, self.after, self.budget)

    def readers(self, group):
        result = []
        for use in self.uses:
            plan = self.tree(group, use)
            _need(plan["state"] != "blocked", "Invalid common procedure.")
            result.append(dict(use=use, plan=plan))
        return result

    def solve(self):
        if not self.t.ids:
            return dict(state="empty")
        keys = self.before + self.after + self.uses
        if any(self.t.missing(i, k) for i in self.t.ids for k in keys):
            return dict(state="open")
        by_early = {}
        for i in self.t.ids:
            values = self.record(i, self.before)
            by_early.setdefault(values, []).append(i)
        self.types = [dict(values=list(v), rows=ids) for v, ids in by_early.items()]
        n = len(self.types)
        r = dict(types=self.types, records=len(self.t.ids), lines=len(self.t.ids))
        for i in range(n):
            for use in self.uses:
                plan = self.tree([i], use)
                if plan["state"] == "blocked":
                    return dict(state="impossible", **r, failed=plan, type=i, use=use)

        by_late = [{self.record(i, self.after): i for i in t["rows"]} for t in self.types]
        if all(x.keys() == by_late[0].keys() for x in by_late):
            # Array.sort in the reader compares the UTF-16 JSON spellings.
            common = sorted(by_late[0], key=lambda x: _json(x).encode("utf-16-be"))
            joint = self.aligned(by_late, common, self.uses)
            separate = [dict(use=k, **self.aligned(by_late, common, [k])) for k in self.uses]
            r = dict(state="fits", **r, method="common", contexts=len(common), separate=separate, joint=joint)
        else:
            if n > 9 or len(self.after) > 6:
                return dict(state="limit", **r)
            r = dict(state="fits", method="groups", **r)
            self.irregular(r)
        r["messages"] = [dict(group=g, readers=self.readers(g)) for g in r["joint"]["parts"]]
        r["refinement"] = _refinement(r)
        r["stages"] = self.stages(r)
        if self.h["legacy"]:
            r["old"] = self.legacy(r)
        return r

    def aligned(self, by_late, common, goals):
        # With identical late domains, the answer table is the unique
        # least partition up to renaming. Exhibit a difference for each pair.
        grouped = {}
        for i, rows in enumerate(by_late):
            key = tuple(self.record(rows[late], goals) for late in common)
            grouped.setdefault(key, []).append(i)
        parts, differences = list(grouped.values()), []
        for j, g in enumerate(parts):
            for h in parts[:j]:
                for late in common:
                    a, b = by_late[g[0]][late], by_late[h[0]][late]
                    use = next((k for k in goals if self.t.rows[a][k] != self.t.rows[b][k]), None)
                    if use is not None:
                        differences.append(dict(types=[g[0], h[0]], pair=[a, b], use=use))
                        break
        return dict(count=len(parts), parts=parts, differences=differences)

    def irregular(self, r):
        # Feasibility is downward closed. It suffices to retain the minimal
        # groups for which no reader works, separately for each requested use.
        limit, bad = 1 << len(self.types), []
        for use in self.uses:
            forbidden = []
            for m in range(1, limit):
                if not m & (m - 1) or any(f & m == f for f in forbidden):
                    continue
                group = _members(m)
                failure = self.tree(group, use)
                if failure["state"] == "blocked":
                    forbidden.append(m)
                    bad.append(dict(use=use, mask=m, group=group, failure=failure))

        def divide(goals):
            masks = [item["mask"] for item in bad if item["use"] in goals]
            can = [False] + [not any(f & m == f for f in masks) for m in range(1, limit)]
            cost = _counts(can)
            parts = [_members(g) for g in _parts(cost, limit - 1)]
            return dict(count=cost[-1], parts=parts, counts=cost)

        r.update(bad=bad, separate=[dict(use=k, **divide([k])) for k in self.uses],
                 joint=divide(self.uses))

    def stages(self, r):
        if len(self.before) < 2:
            return dict(state="one")
        if len(self.types) > 9:
            return dict(state="limit")
        can = _permissions(r)
        return dict(state="checked", orders=[self.order(r, can, k) for k in self.before])

    def order(self, r, can, field):
        # stages.js. Enumerate partitions of the first input. The second
        # process has only the first message and the remaining early values.
        slot = self.before.index(field)
        later = [k for k in self.before if k != field]
        xs, pairs = [], []
        for t in self.types:
            v = t["values"]
            if v[slot] not in xs:
                xs.append(v[slot])
            pairs.append((xs.index(v[slot]), tuple(v[:slot] + v[slot + 1:])))
        count, goal = len(xs), r["joint"]["count"]
        rows = [dict(firstCount=i + 1, tried=0, possible=0, least=None, forced=0, example=None)
                for i in range(count)]
        if count <= 3:
            for row in rows:
                row["trials"] = []
        pieces = [[]]
        for m in range(1, 1 << count):
            keyed = {}
            for i, (x, y) in enumerate(pairs):
                if m & (1 << x):
                    keyed[y] = keyed.get(y, 0) | (1 << i)
            pieces.append(list(keyed.values()))

        def cost(groups):
            row = rows[len(groups) - 1]
            row["tried"] += 1
            units, owners = [], []
            for j, group in enumerate(groups):
                for m in pieces[group]:
                    if not can[m]:
                        if "trials" in row:
                            trial = dict(first=[_members(g) for g in groups], blocked=_members(m))
                            if "bad" in r:
                                trial["reason"] = next((i for i, b in enumerate(r["bad"])
                                                        if b["mask"] & m == b["mask"]), -1)
                            row["trials"].append(trial)
                        return
                    units.append(m)
                    owners.append(j)
            row["possible"] += 1
            forced = not any(owners[i] != owners[j] and can[units[i] | units[j]]
                             for i in range(len(units)) for j in range(i))
            row["forced"] += int(forced)
            if "trials" not in row and row["least"] == goal:
                return
            division = _divide_units(units, can)
            example = dict(first=[_members(g) for g in groups], second=division, forced=forced)
            if "trials" in row:
                row["trials"].append(example)
            if row["least"] is None or len(division) < row["least"]:
                row.update(least=len(division), example=example)

        def visit(left, groups):
            if not left:
                cost(groups)
            else:
                for g in _blocks(left):
                    visit(left ^ g, groups + [g])

        visit((1 << count) - 1, [])
        first = next(row for row in rows if row["possible"])
        _need(rows[-1]["least"] == goal, "Keeping the first field must allow joint access.")
        for row in rows:
            for e in row.get("trials", [row["example"]]):
                if not e or "blocked" in e:
                    continue
                mapping = {}
                for i, (x, y) in enumerate(pairs):
                    a = next(j for j, g in enumerate(e["first"]) if x in g)
                    b = next(j for j, g in enumerate(e["second"]) if i in g)
                    step = mapping.setdefault((a, y), dict(first=a, y=list(y), second=b, types=[]))
                    _need(step["second"] == b, "The second process looked back.")
                    step["types"].append(i)
                e["update"] = list(mapping.values())
                e["readers"] = [self.readers(g) for g in e["second"]]
        return dict(field=field, later=later, xs=xs, rows=rows, first=first["firstCount"], second=goal,
                    together=first["least"] == goal, secondAtFirst=first["least"],
                    firstAtSecond=next(row["firstCount"] for row in rows if row["least"] == goal))

    def legacy(self, r):
        field = self.h["legacy"]
        if any(self.t.missing(i, field) for i in self.t.ids):
            return dict(state="open")
        labels = {}
        for i, t in enumerate(self.types):
            first = t["rows"][0]
            label = self.t.rows[first][field]
            diff = next((j for j in t["rows"] if self.t.rows[j][field] != label), None)
            if diff is not None:
                return dict(state="invalid", pair=[first, diff])
            labels.setdefault(label, []).append(i)
        parts = [dict(old=g, label=label, sub=_split(g, r["joint"])) for label, g in labels.items()]
        lost = [s["use"] for s in r["separate"] if any(len(_split(p["old"], s)) > 1 for p in parts)]
        old = dict(state="checked", count=sum(len(p["sub"]) for p in parts), parts=parts, lost=lost)
        z = old["redesign"] = _redesign(r, old)
        z["readers"] = [[self.readers(g) for g in v["parts"]] for v in z["examples"]]
        z["oldReaders"] = [self.readers(g) for g in z["fromOld"]] if z["fromOld"] else None
        old["passage"] = _passage(r, old, self.readers)
        return old


def _split(group, goal):
    if "counts" in goal:
        return [_members(g) for g in _parts(goal["counts"], _mask(group))]
    return [[i for i in g if i in group] for g in goal["parts"] if any(i in group for i in g)]


def _refinement(r):
    # refine.js. Across every smallest single-use code, find the best and
    # worst cost of preserving it while supporting every use.
    if len(r["separate"]) < 2:
        return []
    result = []
    for s in r["separate"]:
        if r["method"] == "common":
            parts = [dict(old=old, sub=[g for g in r["joint"]["parts"] if g[0] in old]) for old in s["parts"]]
            best = worst = dict(parts=parts, count=r["joint"]["count"])
        else:
            joint = r["joint"]["counts"]
            low, high, first, last = [0], [0], [0], [0]
            for m in range(1, len(joint)):
                choices = list(_optimal(s["counts"], m))
                a = min(choices, key=lambda g: joint[g] + low[m ^ g])
                b = max(choices, key=lambda g: joint[g] + high[m ^ g])
                first.append(a)
                last.append(b)
                low.append(joint[a] + low[m ^ a])
                high.append(joint[b] + high[m ^ b])

            def exhibit(cost, steps):
                m, parts = len(steps) - 1, []
                while m:
                    g = steps[m]
                    parts.append(dict(old=_members(g), sub=[_members(k) for k in _parts(joint, g)]))
                    m ^= g
                return dict(count=cost[-1], parts=parts)

            best, worst = exhibit(low, first), exhibit(high, last)
        result.append(dict(use=s["use"], oldCount=s["count"], best=best, worst=worst))
    return result


def _redesign(r, old):
    # stages.js. Count actual joint minima by the number of split labels
    # and the largest number of pieces required inside one old label.
    groups = [g["old"] for g in old["parts"]]
    common = r["method"] == "common"
    from_old = None
    if not old["lost"]:
        from_old = (r["joint"]["parts"] if common
                    else _divide_units([_mask(g) for g in groups], _permissions(r)))
    forced = list(range(len(groups)))
    variants = {}

    def assess(parts):
        ids = {i: j for j, g in enumerate(parts) for i in g}
        counts = [len({ids[i] for i in g}) for g in groups]
        changed = [i for i, x in enumerate(counts) if x > 1]
        side = max(counts)
        forced[:] = [i for i in forced if counts[i] > 1]
        v = variants.setdefault((len(changed), side), dict(parts=parts, split=changed, labels=side, ways=0))
        v["ways"] += 1

    def visit(left, parts):
        if not left:
            assess(parts)
        else:
            for g in _optimal(r["joint"]["counts"], left):
                visit(left ^ g, parts + [_members(g)])

    if common:
        assess(r["joint"]["parts"])
    else:
        visit((1 << len(r["types"])) - 1, [])
    costs = [variants[key] for key in sorted(variants)]
    alternatives = [v for i, v in enumerate(costs) if all(w["labels"] > v["labels"] for w in costs[:i])]
    return dict(fromOld=from_old, smallest=r["joint"]["count"], number=sum(v["ways"] for v in costs),
                minimal=alternatives[0], extra=alternatives[-1], forced=forced, alternatives=alternatives,
                examples=costs, costs=[[len(v["split"]), v["labels"], v["ways"]] for v in costs])


# transition.js. The search works with unordered groups. Replay its moves on
# actual slots so that the displayed rule never silently renames a message.
def _seek(root, goal, neighbors):
    previous, queue = {root: None}, [root]
    for current in queue:
        if goal(current):
            path = []
            while current != root:
                source, via = previous[current]
                path.append((current, via))
                current = source
            return list(reversed(path)), []
        for dest, via in neighbors(current):
            if dest not in previous:
                previous[dest] = (current, via)
                queue.append(dest)
    return None, queue


def _overlap(initial, chosen):
    table = [[int(any(x in old for x in new)) for new in chosen] for old in initial]
    rows, cols = len(initial), len(chosen)
    touched = [_mask(i for i, val in enumerate(row) if val) for row in table]
    entries = []
    for m in range(1 << rows):
        seen = 0
        for i in _members(m):
            seen |= touched[i]
        entries.append(dict(rows=m, cols=seen, cost=rows - m.bit_count() + seen.bit_count()))

    def neighbors(current):
        for i in range(rows):
            dest = current ^ (1 << i)
            if entries[dest]["cost"] <= capacity:
                yield dest, i

    closed = []
    for capacity in range(max(rows, cols), rows + cols):
        route, other = _seek(0, lambda x: x == len(entries) - 1, neighbors)
        if route is not None:
            return dict(capacity=capacity, table=table, old=rows, end=cols,
                        path=[0] + [x for x, _ in route], entries=entries, closed=closed)
        closed = other
    raise ValueError("No admissible order for the intersections.")


def _changes(groups, capacity, can):
    for a, src in enumerate(groups):
        for i in _members(src):
            bit = 1 << i
            for b in range(len(groups) + int(len(groups) < capacity)):
                if a == b:
                    continue
                dest = groups[b] if b < len(groups) else 0
                if (not dest and src == bit) or not can[dest | bit]:
                    continue
                result = list(groups) + [0]
                result[a] ^= bit
                result[b] = dest | bit
                partner = (dest & -dest).bit_length() - 1 if dest else None
                yield tuple(sorted(g for g in result if g)), (i, partner)


def _passage(r, old, reader):
    if old["lost"]:
        return dict(state="no start", lost=old["lost"])
    initial = [p["old"] for p in old["parts"]]
    n, k, goal = len(r["types"]), len(initial), r["joint"]["count"]
    _need(k >= goal, "Old labels insufficient.")

    def finish(capacity, route, closed):
        slots = [g[:] for g in initial] + [[] for _ in range(capacity - k)]
        start = [reader(g) if g else [] for g in slots]
        moves = []
        for i, partner in route:
            src = next(j for j, g in enumerate(slots) if i in g)
            dest = next(j for j, g in enumerate(slots) if (not g if partner is None else partner in g))
            joined = sorted(slots[dest] + [i])
            ready = reader(joined)
            slots[src] = [x for x in slots[src] if x != i]
            slots[dest] = joined
            moves.append({"type": i, "from": src, "to": dest, "joined": joined, "ready": ready})
        chosen = [g for g in slots if g]
        _need(len(chosen) == goal, "Unexpected end count.")
        intersections = _overlap(initial, chosen) if k <= 12 else None
        _need(intersections is None or intersections["capacity"] >= capacity, "Inconsistent capacities.")
        return dict(state="path", old=k, goal=goal, capacity=capacity, initial=initial, closed=closed,
                    start=start, moves=moves, end=slots, intersections=intersections)

    intact = old["redesign"]["fromOld"]
    if intact and len(intact) == goal:
        moves = []
        for g in intact:
            dest = next(h for h in initial if g[0] in h)
            _need(all(i in g for i in dest), "Invalid intact target.")
            moves.extend((i, g[0]) for i in g if i not in dest)
        return finish(k, moves, [])

    _need(n <= 9, "Irregular table outside exact limit.")
    can = _permissions(r)
    root = tuple(sorted(_mask(g) for g in initial))
    closed = []
    for capacity in range(k, min(n, k + goal - 1) + 1):
        route, other = _seek(root, lambda x: len(x) == goal, lambda x: _changes(x, capacity, can))
        if route is not None:
            return finish(capacity, [via for _, via in route], closed)
        closed = [list(g) for g in other]
    raise ValueError("Failed to reach a known sufficient bound.")


def calculate(packet: dict, mode: str) -> dict:
    """Recompute a custom Question, Plan or Keep. No saved verdict is read."""
    _need(mode in ("Question", "Plan", "Keep"), "Unknown comparison.")
    table = _open(packet)
    if mode == "Question":
        result = _question(table)
    elif mode == "Plan":
        result = _plan(table)
    else:
        result = _Keep(table).solve()
    value = f'{mode} · {result["state"]}'
    if mode == "Question":
        n = len(result["conflicts"])
        value += f" · {n} conflicting " + ("pair" if n == 1 else "pairs")
    if mode == "Keep" and "joint" in result:
        n = result["joint"]["count"]
        value += f" · {n} possible " + ("message" if n == 1 else "messages") + " needed"
    if mode == "Keep" and "old" in result:
        old = result["old"]
        status = old["state"]
        if status == "checked":
            status = "loses " + ", ".join(table.columns[k] for k in old["lost"]) if old["lost"] else "suffices"
        value += " · old summary " + status
    return {"value": value, "result": result}
