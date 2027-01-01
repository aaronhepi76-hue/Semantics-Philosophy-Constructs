"""Offline GPT entry point for Python 3.10+. No third-party dependencies.

If Node is available, trace.cjs is the complete January 1 engine. This module
handles supplied finite tables, worksheets and portable project memory directly.
"""
from __future__ import annotations
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from portable import engine, journal
from portable.engine import make, calculate

HELP = """Trace for GPT, Python edition
python3 trace_agent.py version | self-test | demo
python3 trace_agent.py make table.txt roles.json question.json
python3 trace_agent.py run question.json [Question|Plan|Keep]
python3 trace_agent.py detail question.json [Question|Plan|Keep]
python3 trace_agent.py new "Project" project.json
python3 trace_agent.py status|stamp|check project.json [copy.json for check]
python3 trace_agent.py find project.json words
python3 trace_agent.py impact project.json M1
python3 trace_agent.py question project.json M2 saved-question.json
python3 trace_agent.py apply project.json edits.json next.json
python3 trace_agent.py writes 0101 -000
python3 trace_agent.py starts 2 2 0 1 [--stages]
python3 trace_agent.py blanks|unrestricted worksheet.txt [?a ?b]
Use the Node edition for registered archive cases and extended analyses.
Use new output names. Full examples in HANDOVER.md and SKILL.md."""


def need(condition, message):
    if not condition:
        raise ValueError(message)


def raw_file(path, size=6_100_000):
    p = Path(path)
    need(p.is_file() and p.stat().st_size <= size, "Choose a smaller regular file.")
    return p.read_bytes()


def load(path, size=6_100_000):
    return json.loads(raw_file(path, size).decode("utf-8-sig"))


def save(path, obj):
    """Write one new JSON file. Existing files are always preserved."""
    data = (json.dumps(obj, ensure_ascii=False, separators=(",", ":"), allow_nan=False) + "\n").encode()
    need(len(data) <= 6_100_000, "Output file too large.")
    with Path(path).open("xb") as f:
        f.write(data)
    return {"wrote": str(path)}


def version():
    ed = load(ROOT / "engine/edition.json")
    return dict(tool="Trace for GPT", release="2027-01-01", base="6db32fc",
                runtime="Python", logic=ed["logic"], edition=ed["edition"], memory="fable-memory-1")


def report(packet, mode="Question"):
    answer = calculate(packet, mode)
    r = answer["result"]
    t = engine._open(packet)
    q = t.q
    out = dict(answer=answer["value"], state=r["state"], fields=t.columns)
    if mode == "Question":
        out.update(visible=q["view"], target=q["target"], active=len(r["active"]),
                   conflicts=len(r["conflicts"]), unresolved=len(r["gaps"]),
                   minimalWithinView=engine._minimal(t, r, q["view"]))
        if r["conflicts"] or r["gaps"]:
            pair = (r["conflicts"] or r["gaps"])[0]
            names = [line.split("\t")[0] for line in t.source.split("\n")[1:]]
            out["witness"] = [
                dict(row=names[i], values={k: {"unknown": True} if t.missing(i, k) else t.rows[i][k]
                                           for k in q["view"] + [q["target"]]})
                for i in [pair["i"], pair["j"]]]
    elif mode == "Keep":
        out["roles"] = q["carry"]
        if "joint" in r:
            out["messages"] = r["joint"]["count"]
            out["partition"] = [[r["types"][i]["values"] for i in g] for g in r["joint"]["parts"]]
        if "failed" in r:
            out["failure"] = r["failed"]
    else:
        out["detail"] = r
    return out


def revise(data, actions):
    """Make a new in-memory journal. No original event is edited."""
    book = journal.examine(data)
    need(not book["added"], "Save newly detected concerns with check before any change.")
    need(isinstance(actions, list) and 1 <= len(actions) <= 80, "Supply 1 to 80 actions.")
    for act in actions:
        data = journal.apply(data, act)
    return journal.examine(data)


def metadata(b):
    return dict(name=b["name"], at=len(b["journal"]), entries=len(b["nodes"]),
                checks=len(b["results"]), flags=b["flags"], failed=b["bad"],
                detected=b["added"], focus=b["focus"], paused=b["stack"])


def demo():
    from portable.worksheets import writes
    packet = load(ROOT / "examples/repeat.json")
    return dict(question=report(packet), plan=report(packet, "Plan")["state"],
                keep=report(packet, "Keep"), writes=writes("0101", "-000"),
                scope="These are finite requirements. No Ada experiment runs.")


def self_test():
    d = demo()
    need(d["question"]["conflicts"] == 4 and d["keep"]["messages"] == 3, "Unexpected comparison.")
    need(d["writes"]["latest"] == [2, 4], "Unexpected write history.")
    need(report(load(ROOT / "examples/plan.json"), "Plan")["state"] == "fixed", "Unexpected plan.")
    base = load(ROOT / "memory/Ada.json")
    b = journal.examine(base)
    need(len(b["results"]) == 5 and not b["flags"], "The example project changed.")
    b = revise(base, load(ROOT / "examples/flag-copy.json")["actions"])
    need(set(b["flags"]) == {"M2", "M5", "M10"}, "Wrong linked entries.")
    try:
        revise(b["data"], [dict(action="resolve", id="M5", reason="Earlier review still open.")])
    except ValueError:
        pass
    else:
        raise ValueError("Review order violated.")
    return dict(passed=True, version=version(), projectChecks=5,
                examples=["conflict", "3 summaries", "last write at 2 or 4", "fixed plan",
                          "M2, M5 and M10 flagged", "review order enforced"],
                archivedChecks="Use Node for the 68 checks in the original archive.")


def dispatch(args):
    """Return (output, exit code). A conflict is a result. Pending reviews use code 2."""
    if not args or args[0] in ("help", "--help", "-h"):
        return HELP, 0
    cmd, *rest = args
    if cmd in ("version", "self-test", "demo"):
        need(not rest, HELP)
        return {"version": version, "self-test": self_test, "demo": demo}[cmd](), 0
    sizes = dict(make=(3,), run=(1, 2), detail=(1, 2), new=(2,), check=(1, 2),
                 status=(1,), stamp=(1,), impact=(2,), question=(3,), apply=(3,),
                 writes=(2,), starts=(4, 5), blanks=(1, 3), unrestricted=(1, 3))
    need((cmd == "find" and len(rest) >= 2) or len(rest) in sizes.get(cmd, ()), HELP)
    f, x, y = (rest + [None] * 3)[:3]
    if cmd in ("writes", "starts", "blanks", "unrestricted"):
        from portable import worksheets
        if cmd == "writes":
            return worksheets.writes(f, x), 0
        if cmd == "starts":
            need(len(rest) == 4 or rest[-1] == "--stages", HELP)
            need(all(n.isascii() and n.isdigit() for n in rest[:4]), "Supply integers.")
            return worksheets.starts(*map(int, rest[:4]), staged=len(rest) == 5), 0
        result = worksheets.blanks(raw_file(f, 120000).decode(), cmd == "unrestricted", [x, y] if x else None)
        return dict(logic=version()["logic"], **result), 0
    if cmd == "new":
        return save(x, journal.fresh(f)), 0
    if cmd == "make":
        return save(y, make(raw_file(f, 120000).decode(), load(x, 120000))), 0
    if cmd in ("run", "detail"):
        return (report if cmd == "run" else calculate)(load(f, 250000), x or "Question"), 0
    raw = raw_file(f)
    stamp = hashlib.sha256(raw).hexdigest()
    data = json.loads(raw.decode("utf-8-sig"))
    b = journal.examine(data)
    n = len(b["journal"])
    if cmd == "stamp":
        return dict(at=n, source=stamp, actions=[]), 0
    if cmd == "status":
        return (journal.status(data) + "Source ID " + stamp +
                ("\nPreserve new warnings with check and a new file." if b["added"] else "")), 0
    if cmd == "check":
        msg = {**metadata(b), "archived": "Use Node for registered archive checks."}
        if x:
            msg.update(save(x, b["data"]))
        return msg, 2 if b["flags"] else 0
    if cmd == "find":
        pattern = " ".join(rest[1:]).lower()
        fields = ("id", "title", "text", "expected", "replaced")
        return [{**{k: d[k] for k in fields if k in d}, "review": d["id"] in b["flags"]}
                for d in b["nodes"].values()
                if pattern in " ".join(d[k] for k in ("id", "title", "text", "expected", "kind")).lower()], 0
    if cmd == "impact":
        return [{k: r[k] for k in ("id", "title", "path")} for r in journal.impact(data, x)], 0
    if cmd == "question":
        packet = b["nodes"].get(x, {}).get("packet")
        need(packet, "Choose a saved check.")
        return save(y, packet), 0
    edits = load(x)
    need(type(edits.get("at")) is int and edits["at"] == n and edits.get("source") == stamp,
         "Edits refer to another revision. Get a fresh stamp.")
    changed = revise(data, edits["actions"])
    need(raw_file(f) == raw, "The project changed during review.")
    return {**metadata(changed), **save(y, changed["data"])}, 0


if __name__ == "__main__":
    try:
        result, code = dispatch(sys.argv[1:])
        print(result if isinstance(result, str) else json.dumps(result, ensure_ascii=False, indent=2))
        raise SystemExit(code)
    except (ValueError, OSError, KeyError, IndexError, TypeError, AttributeError, RecursionError) as exc:
        print("Could not complete the operation.", str(exc), file=sys.stderr)
        raise SystemExit(1)
