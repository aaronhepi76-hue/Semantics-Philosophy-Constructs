"""Offline replay and append operations for the reader's fable-memory-1 files.

Only the format, original name and events belong in a saved file. The rest of
the information returned by examine() is derived afresh. Nothing here reads or
writes a file, executes saved text or changes an input in place.
"""

from collections import deque
from copy import deepcopy
from datetime import datetime, timezone
import json
import re


VERSION = "fable-memory-1"
MODES = ("Question", "Plan", "Keep")
KINDS = ("Check", "Conclusion", "Clarification", "Note", "Fable check")
CHECKS = ("Check", "Fable check")
_TIME = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}\.[0-9]{3}Z")
_CLAIM = re.compile(r"[a-z][a-z0-9-]{0,100}")
_CONTROL = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]")
# Whitespace removed by JavaScript String.trim(), including a byte order mark.
_SPACE = ("\t\n\v\f\r \xa0\u1680\u2028\u2029\u202f\u205f\u3000\ufeff"
          + "".join(chr(i) for i in range(0x2000, 0x200B)))


def _require(ok, message):
    if not ok:
        raise ValueError(message)


def _fields(obj, names):
    _require(isinstance(obj, dict) and obj.keys() == set(names.split()),
             "Unexpected or missing fields in memory.")


def _string(value, limit=4000, empty=False):
    # Browser field lengths count UTF-16 code units, including surrogate pairs.
    _require(isinstance(value, str) and len(value) <= limit
             and len(value.encode("utf-16-le", "surrogatepass")) <= limit * 2
             and (empty or value.strip(_SPACE)) and not _CONTROL.search(value),
             "Check for a blank, excessively long or invalid entry.")
    return value


def _size(data):
    try:
        raw = json.dumps(data, separators=(",", ":"), ensure_ascii=False, allow_nan=False)
        return len(raw.encode("utf-8", "backslashreplace"))
    except (ValueError, TypeError, RecursionError) as exc:
        raise ValueError("Select a valid JSON record.") from exc


def _now():
    return datetime.now(timezone.utc).isoformat(timespec="milliseconds").replace("+00:00", "Z")


def fresh(name="My project"):
    """Start a memory with no events."""
    return {"format": VERSION, "name": _string(name, 120), "events": []}


def _actual(item):
    if item.get("kind") == "Fable check":
        # The registered checks require the original reader's complete audit.
        raise ValueError("The registered check is unavailable.")
    if item.get("kind") != "Check":
        return ""
    packet, mode = item.get("packet"), item.get("mode")
    _require(mode in MODES, "Unknown comparison.")
    _require(isinstance(packet, dict) and _size(packet) <= 250_000,
             "Check the saved question size.")
    try:
        from .engine import calculate
    except ImportError as exc:
        raise ValueError("The comparison engine is unavailable.") from exc

    return calculate(deepcopy(packet), mode)["value"]


def _known(nodes, key):
    _require(isinstance(key, str) and key in nodes, "Unknown entry " + str(key)[:40])


def _paths(nodes, start):
    """Yield one shortest path per consequence, breaking ties in entry order."""
    _known(nodes, start)
    uses = {}
    for key, item in nodes.items():
        for premise in item["depends"]:
            uses.setdefault(premise, []).append(key)
    reached = {start}
    todo = deque([[start]])
    while todo:
        path = todo.popleft()
        for key in uses.get(path[-1], ()):
            if key not in reached:
                reached.add(key)
                route = [*path, key]
                todo.append(route)
                yield route


def _build(data):
    """Validate the event stream and reconstruct its state in event order."""
    _fields(data, "format name events")
    name = _string(data["name"], 120)
    events = data["events"]
    _require(data["format"] == VERSION and isinstance(events, list) and len(events) <= 600,
             "Select a memory file with at most 600 events.")
    _require(_size(data) <= 6_000_000,
             "This memory exceeds 6 MB. Use a new project for additional work.")
    nodes, flags = {}, {}
    stack, reviews = [], []
    focus = None

    def links(ids):
        _require(isinstance(ids, list) and len(ids) <= 160
                 and all(isinstance(key, str) for key in ids) and len(set(ids)) == len(ids),
                 "Check the list of earlier entries.")
        for key in ids:
            _known(nodes, key)

    def flag(source, reason, include_source, number):
        paths = [[source]] if include_source else []
        paths.extend(_paths(nodes, source))
        for path in paths:
            notices = flags.setdefault(path[-1], [])
            if not any(x["source"] == source and x["reason"] == reason for x in notices):
                notices.append({"source": source, "path": path, "reason": reason, "at": number})

    def latest(key):
        while "replaced" in nodes[key]:
            key = nodes[key]["replaced"]
        return key

    for n, event in enumerate(events, start=1):
        _require(isinstance(event, dict) and type(event.get("n")) in (int, float)
                 and event["n"] == n, "The event numbers are out of order.")
        _require(_TIME.fullmatch(_string(event.get("time"), 36)), "Invalid event date.")
        action, key = event.get("action"), event.get("id")

        if action in ("add", "revise"):
            _fields(event, "action n time id item reason")
            item = event["item"]
            _fields(item, "kind title text depends packet mode claim expected")
            kind, deps = item["kind"], item["depends"]
            _require(kind in KINDS, "Invalid record type.")
            _string(item["title"], 160)
            _string(item["text"], empty=kind in CHECKS)
            links(deps)
            if kind == "Check":
                valid = item["mode"] in MODES and isinstance(item["packet"], dict)
            else:
                valid = item["packet"] is None and item["mode"] == ""
            _require(valid, "Invalid question record.")
            claim = item["claim"]
            _require(isinstance(claim, str) and
                     (_CLAIM.fullmatch(claim) if kind == "Fable check" else claim == ""),
                     "Invalid registered check.")
            expected = _string(item["expected"], 800, empty=kind not in CHECKS)
            if action == "add":
                _require(key == f"M{n}" and key not in nodes and event["reason"] == "",
                         "Unexpected entry number.")
            else:
                _known(nodes, key)
                reason = _string(event["reason"])
                old = nodes[key]
                _require(kind == old["kind"], "Add a new entry to change the type.")
                _require("replaced" not in old, "This entry has already been replaced.")
                after = {key}
                after.update(path[-1] for path in _paths(nodes, key))
                _require(after.isdisjoint(deps), "That link would make a circular argument.")
                if old["expected"] != expected:
                    msg = f"Answer changed from {old['expected']} to {expected}. {reason}"
                    flag(key, msg, True, n)
                else:
                    flag(key, "Revised. " + reason, False, n)
            _require(not any("replaced" in nodes[p] for p in deps),
                     "Choose the replacement for a superseded entry.")
            nodes[key] = {**item, "id": key, "revision": n}
            if any(p in flags for p in deps):
                flag(key, "A linked premise was already under review when this was recorded.", True, n)

        elif action in ("flag", "detected"):
            _fields(event, "action n time id reason")
            reason = _string(event["reason"])
            _known(nodes, key)
            _require("replaced" not in nodes[key], "Use the current replacement.")
            flag(key, reason, True, n)

        elif action == "resolve":
            _fields(event, "action n time id reason")
            _known(nodes, key)
            _string(event["reason"])
            _require(key in flags, "This entry has no open warning.")
            deps = nodes[key]["depends"]
            _require(not any(p in flags for p in deps), "Review the earlier flagged entries first.")
            _require(not any("replaced" in nodes[p] for p in deps),
                     "Update the link to the superseded entry first.")
            reviews.append(event)
            del flags[key]

        elif action == "replace":
            _fields(event, "action n time id by reason")
            by = event["by"]
            _known(nodes, key)
            _known(nodes, by)
            reason = _string(event["reason"])
            _require(key != by and "replaced" not in nodes[key] and "replaced" not in nodes[by]
                     and by not in flags, "Choose a different, current and reviewed replacement.")
            _require(not any(path[-1] == by for path in _paths(nodes, key)),
                     "A replacement cannot rely on the entry it replaces.")
            flag(key, f"Superseded by {by}. {reason}", False, n)
            nodes[key]["replaced"] = by
            flags.pop(key, None)

        elif action in ("checkpoint", "pause"):
            _fields(event, "action n time step")
            step = event["step"]
            _fields(step, "title last next why depends")
            _string(step["title"], 160)
            _string(step["last"])
            _string(step["next"])
            _string(step["why"], empty=True)
            links(step["depends"])
            if action == "pause":
                _require(focus, "Record a stopping point before pausing.")
                stack.append(focus)
            focus = step

        elif action == "resume":
            _fields(event, "action n time reason")
            _string(event["reason"])
            _require(stack, "No interruption to return from.")
            linked = focus["depends"] + stack[-1]["depends"]
            _require(not any(latest(p) in flags for p in linked),
                     "Inspect the changed work before returning.")
            earlier = stack.pop()
            focus = {**earlier, "depends": list(dict.fromkeys(map(latest, earlier["depends"])))}

        elif action == "rename":
            _fields(event, "action n time name")
            name = _string(event["name"], 120)
        else:
            raise ValueError("Unrecognised memory action.")

        _require(len(nodes) <= 160 and len(stack) <= 24,
                 "This project is full. Keep this file and begin another.")

    return {"data": data, "name": name, "nodes": nodes, "flags": flags, "stack": stack,
            "focus": focus, "journal": events, "reviews": reviews}


def examine(data):
    """Recheck current entries, recording each newly detected problem once.

    Save the returned 'data' to preserve any new warnings. 'added' counts new
    events, 'bad' holds failures and 'results' contains actual replay results.
    """
    book = _build(data)
    bad, results, extra = {}, {}, []
    for key, item in book["nodes"].items():
        if "replaced" in item or item["kind"] not in CHECKS:
            continue
        try:
            value = results[key] = _actual(item)
            if value == item["expected"]:
                continue
            reason = f"Expected {item['expected']}. Now {value}."
        except Exception as exc:
            reason = "Cannot confirm this check. " + str(exc)[:450]
        bad[key] = reason
        notices = book["flags"].get(key, ())
        if not any(x["source"] == key and x["reason"] == reason for x in notices):
            n = len(book["journal"]) + len(extra) + 1
            extra.append({"action": "detected", "id": key, "reason": reason, "n": n, "time": _now()})
    if extra:
        book = _build({**data, "events": [*book["journal"], *extra]})
    return {**book, "bad": bad, "results": results, "added": len(extra)}


def apply(data, action):
    """Return a new memory with a validated action and any detected warnings."""
    _require(isinstance(action, dict) and isinstance(action.get("action"), str),
             "Supply a memory action.")
    kind = action["action"]
    _require(kind != "detected", "The reader alone records a failed calculation.")
    book = examine(data)
    n = len(book["journal"]) + 1
    event = {**action, "n": n, "time": _now()}
    if kind in ("add", "revise"):
        if kind == "add":
            _require(not action.get("id"), "The reader assigns an entry number.")
            event.update(id=f"M{n}", reason="")
        _require(isinstance(action.get("item"), dict), "Unexpected or missing fields in memory.")
        item = {"text": "", "depends": [], "packet": None, "mode": "", "claim": "", **action["item"]}
        item["expected"] = _actual(item)
        event["item"] = item
    elif kind == "resolve":
        key = action.get("id")
        _require(not isinstance(key, str) or key not in book["bad"],
                 "The calculation still disagrees. Inspect the question before closing this review.")
    updated = {**book["data"], "events": [*book["journal"], event]}
    # Every existing check was replayed above. An added or revised check now
    # carries its computed answer. Validate the append without solving twice.
    _build(updated)
    return deepcopy(updated)


def impact(data, id):
    """List entries relying on id, each with one shortest explicit link path."""
    nodes = _build(data)["nodes"]
    return [{**nodes[path[-1]], "path": path} for path in _paths(nodes, id)]


def status(data):
    """Return the reader's plain-text account, including new replay warnings."""
    book = examine(data)
    flags, nodes = book["flags"], book["nodes"]
    lines = [book["name"], f"Revision {len(book['journal'])} · {len(flags)} entries to review", ""]

    def step(s, label):
        lines.extend([label + " · " + s["title"], "Last completed — " + s["last"],
                      "Next — " + s["next"]])
        if s["why"]:
            lines.append("Reason — " + s["why"])
        if s["depends"]:
            lines.append("Uses " + ", ".join(s["depends"]))
        if any(k in flags or "replaced" in nodes[k] for k in s["depends"]):
            lines.append("Check the linked entries before continuing.")
        lines.append("")

    if book["focus"]:
        step(book["focus"], "Current work")
    for earlier in reversed(book["stack"]):
        step(earlier, "Return to")
    for notices in flags.values():
        for notice in notices:
            lines.append("REVIEW · " + " → ".join(notice["path"]) + " · " + notice["reason"])
    for key, item in nodes.items():
        title = f"{key} · {item['kind']} · {item['title']}"
        if "replaced" in item:
            title += " · Superseded by " + item["replaced"]
        lines.extend(["", title])
        if item["depends"]:
            lines.append("Depends on " + ", ".join(item["depends"]))
        if item["expected"]:
            lines.append("Saved result — " + item["expected"])
        if key in book["bad"]:
            lines.append("Check failed — " + book["bad"][key])
        if item["text"]:
            lines.append(item["text"])
    completed = [e["reason"] for e in book["journal"] if e["action"] == "resume"]
    if completed:
        lines.extend(["", "Completed interruptions", *completed])
    if book["reviews"]:
        lines.extend(["", "Review decisions"])
        lines.extend(e["id"] + " · " + e["reason"] for e in book["reviews"])
    return "\n".join(lines) + "\n"
