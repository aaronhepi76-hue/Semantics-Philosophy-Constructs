"""Read, check and maintain the public Fable handover. No network or background jobs."""
import argparse
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import re
import importlib.util
import subprocess
import sys
from uuid import uuid4

ROOT = Path(__file__).resolve().parents[1]
MEM = ROOT / "memory"
GROUPS = ("clarifications", "studies", "changes")
STATES = {"active", "proposed", "paused", "deferred", "waiting", "superseded", "done"}
ID = re.compile(r"[a-z0-9][a-z0-9-]{0,63}")
INVENTORY = importlib.util.spec_from_file_location("inventory", ROOT / "tools/check.py")
inventory = importlib.util.module_from_spec(INVENTORY)
INVENTORY.loader.exec_module(inventory)
TRACE = importlib.util.spec_from_file_location("trace_memory", ROOT / "tools/trace_memory.py")
trace_memory = importlib.util.module_from_spec(TRACE)
TRACE.loader.exec_module(trace_memory)


def need(test, message):
    if not test:
        raise ValueError(message)


def unique(pairs):
    result = {}
    for key, value in pairs:
        need(key not in result, f"Repeated key {key}")
        result[key] = value
    return result


def read(path):
    return json.loads(path.read_text(encoding="utf8"), object_pairs_hook=unique)


def pretty(value):
    return json.dumps(value, ensure_ascii=False, indent=2) + "\n"


def body_hash(value):
    return sha256(json.dumps(value, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def source(name):
    need(not name.startswith("memory/"),
         "Cite the underlying evidence outside memory/. Use --uses for register IDs.")
    path = ROOT / name
    need(path.resolve().is_relative_to(ROOT) and not path.is_symlink()
         and path.is_file() and path.relative_to(ROOT).as_posix() == name
         and not set(Path(name).parts) & {"local", "scratch", ".git", "notebooks"},
         "Missing or non-public reference " + name)
    return path


def words(obj, fields, label):
    for key in fields.split():
        need(isinstance(obj.get(key), str) and obj[key].strip(), f"{label} needs {key}")


def outstanding(task):
    return task.get("hold") or []


def state_label(node):
    label = node.get("state") or node.get("kind") or node.get("origin") or "prior work"
    if node.get("replacement"):
        label += " → " + node["replacement"]
    if outstanding(node):
        label += " · on hold for " + ", ".join(outstanding(node))
    return label


def current_use(task):
    if outstanding(task):
        return "Review " + ", ".join(outstanding(task)) + " before continuing."
    if task["state"] == "done":
        return task["last"]
    if task["state"] == "superseded":
        return "Use " + task["replacement"] + ". " + task["why"]
    return task["next"]


def handoff(events):
    """Rebuild the latest recorded work. A merge must resolve every divergent task."""
    need(events, "Missing checkpoints")
    parents = set()
    for key, event in events.items():
        need(ID.fullmatch(key) and event["id"] == key, "Bad checkpoint ID " + key)
        words(event, "note action focus", key)
        ps = event["parents"]
        need(isinstance(ps, list) and len(set(ps)) == len(ps), "Bad parents " + key)
        need(set(ps) <= events.keys(), f"Missing parent of {key}: {set(ps)-events.keys()}")
        parents.update(ps)
    heads = events.keys() - parents
    need(len(heads) == 1, "Conflicting or missing heads " + str(sorted(heads)) +
         ". Retain both histories and merge explicitly. Do not use the clock.")
    head = next(iter(heads))
    pending = set(events)
    states, told, order = {}, {}, []
    while pending:
        ready = sorted(k for k in pending if set(events[k]["parents"]) <= states.keys())
        need(ready, "Cycle in handoffs " + str(sorted(pending)))
        for key in ready:
            e = events[key]
            ps, delta = e["parents"], e["updates"]
            need((len(ps) < 2 or e["action"] == "merge") and
                 (ps or e["action"] == "start"), "Specify start or merge at " + key)
            tasks = {}
            for job in dict.fromkeys(k for p in ps for k in states[p]):
                variants = [states[p][job] for p in ps if job in states[p]]
                conflict = any(v != variants[0] for v in variants[1:])
                if conflict:
                    need(job in delta and set().union(*(v.keys() for v in variants)) <= delta[job].keys(),
                         "Explicitly resolve all fields of " + job)
                tasks[job] = variants[0]
            for job, update in delta.items():
                need(ID.fullmatch(job) and isinstance(update, dict), "Bad update for " + job)
                tasks[job] = {**tasks.get(job, {}), **update}
                item = tasks[job]
                words(item, "title state why last next test", job)
                need(item["state"] in STATES, "Bad work state " + job)
                holds = outstanding(item)
                need(isinstance(holds, list) and len(holds) == len(set(holds)) and
                     (not holds or item["state"] not in ("done", "superseded")),
                     "Unresolved or repeated changes on " + job)
                if item["state"] == "paused":
                    need(item.get("return_state") in ("active", "proposed"),
                         "Record the paused state explicitly for " + job)
                else:
                    item.pop("return_state", None)
                if item["state"] == "superseded":
                    words(item, "replacement why", job)
                else:
                    need(not item.get("replacement"), "Unexpected replacement for " + job)
            focus, stack = e["focus"], e["returns"]
            need(focus in tasks and tasks[focus]["state"] in ("active", "proposed"),
                 "Stale or missing focus at " + key)
            need(all(k == focus or v["state"] != "active" for k, v in tasks.items()),
                 "Multiple active lines at " + key)
            need(isinstance(stack, list) and len(stack) == len(set(stack)) and
                 set(stack) == {j for j, t in tasks.items() if t["state"] == "paused"},
                 "Check return order at " + key)
            for start, item in tasks.items():
                chain = set()
                while item["state"] == "superseded":
                    dest = item["replacement"]
                    need(dest in tasks and dest not in chain, "Missing or circular replacement for " + start)
                    chain.add(dest)
                    item = tasks[dest]
            if len(ps) == 1:
                old = events[ps[0]]
                prior = old["returns"]
                if e["action"] == "pause":
                    need(stack == prior + [old["focus"]] and
                         tasks[old["focus"]]["return_state"] == states[ps[0]][old["focus"]]["state"],
                         "Lost interrupted task or changed return state at " + key)
                elif e["action"] == "resume":
                    need(prior and focus == prior[-1] and stack == prior[:-1] and
                         states[ps[0]][focus]["return_state"] == tasks[focus]["state"]
                         and not outstanding(states[ps[0]][focus])
                         and not outstanding(states[ps[0]][old["focus"]])
                         and tasks[old["focus"]]["state"] == "done",
                         "Wrong return at " + key)
                elif e["action"] in {"save", "review", "tell", "resolve"}:
                    need(stack == prior and focus == old["focus"], "Unexpected focus change at " + key)
                elif e["action"] == "advance":
                    need(stack == prior, "Unresolved interruption at " + key)
                else:
                    need(e["action"] == "redirect", "Unknown action at " + key)
                    src, dest = e["route"]
                    before = states[ps[0]]
                    need(before[src]["state"] not in {"done", "superseded"} and
                         before[dest]["state"] == "proposed" and not before[dest].get("hold")
                         and tasks[src].get("replacement") == dest and
                         stack == [dest if k == src else k for k in prior]
                         and focus == (dest if old["focus"] == src else old["focus"]),
                         "Invalid redirect " + key)
            for parent in ps:
                for job, before in states[parent].items():
                    removed = set(outstanding(before)) - set(outstanding(tasks[job]))
                    if removed:
                        need(e["action"] in ("resolve", "redirect") and
                             removed == {e["change"]} and job in delta and
                             (e["action"] != "redirect" or job == e["route"][0]),
                             "Resolve outstanding changes explicitly on " + job)
                    if before["state"] == "superseded":
                        need(tasks[job]["state"] == "superseded",
                             "Do not revive superseded task " + job + ". Open a new line.")
            states[key] = tasks
            told[key] = set(e.get("told", [])).union(*(told[p] for p in ps))
            pending.remove(key)
            order.append(key)
    return events[head], states[head], told[head], order


def downstream(nodes, seeds):
    reached = set(seeds)
    while True:
        more = {k for k, v in nodes.items() if reached.intersection(v["depends"])}
        if more <= reached:
            return reached
        reached.update(more)


def check_nodes(nodes):
    for key, node in nodes.items():
        need(ID.fullmatch(key), "Bad record name " + key)
        words(node, "title", key)
        refs, deps = node["refs"], node["depends"]
        need(isinstance(refs, list) and refs, "Cite a source for " + key)
        for ref in refs:
            source(ref)
        need(isinstance(deps, list) and set(deps) <= nodes.keys(),
             f"Check dependencies for {key}: {set(deps)-nodes.keys()}")
        need(not set(deps) & downstream(nodes, [key]),
             "Dependency cycle through " + key)


def locate(book, token):
    if token in book.nodes:
        return {token}
    path = token.removeprefix("./").rstrip("/")
    hits = {k for k, node in book.nodes.items()
            if any(f == path or f.startswith(path + "/") for f in node["refs"])}
    parts = path.split("/")
    if len(parts) >= 2 and parts[0] == "experiments" and parts[1] in book.studies:
        hits.add(parts[1])
    need(hits, f"Unindexed reference {token}. Check the source register and prior paths.")
    return hits


class Book:
    def __init__(self, extra=None):
        self.rules, self.studies, self.changes = [read(MEM / (kind + ".json")) for kind in GROUPS]
        self.events = {f.stem: read(f) for f in sorted((MEM / "checkpoints").glob("*.json"))}
        if extra:
            need(extra["id"] not in self.events, "Checkpoint already exists")
            self.events[extra["id"]] = extra
        self.head, self.tasks, self.told, self.order = handoff(self.events)
        self.key = self.head["id"]
        self.nodes = {}
        for entries, required in ((self.rules, "origin statement apply"),
                                  (self.studies, "comparison"), (self.changes, "kind before now why survives"),
                                  (self.tasks, "state last next test why")):
            for k, obj in entries.items():
                need(k not in self.nodes, "Duplicate record " + k)
                words(obj, required, k)
                self.nodes[k] = obj
        for event in self.events.values():
            need(set(event["updates"]) <= self.tasks.keys(), "Missing work history")
            if event["action"] == "redirect":
                change = self.changes[event["change"]]
                need(change.get("route") == event["route"] and change["kind"] == "superseded",
                     "Missing the recorded supersession for " + event["id"])
            if event["action"] == "review":
                need(event["review"]["change"] in self.changes, "Missing review reason")
            need(set(event.get("told", [])) <= self.changes.keys(), "Missing reported change")
        for key, obj in self.rules.items():
            need(obj["origin"] in ("Project clarification", "Working interpretation"),
                 "Indicate the origin of " + key)
        for key, obj in self.studies.items():
            need(isinstance(obj["aliases"], list) and obj["aliases"], "Need earlier wording " + key)
        for key, obj in self.tasks.items():
            need(set(outstanding(obj)) <= self.changes.keys(), "Missing change for " + key)
        for change, obj in self.changes.items():
            if "route" in obj:
                route = obj["route"]
                need(obj["kind"] == "superseded" and isinstance(route, list)
                     and len(route) == len(set(route)) == 2 and set(route) <= self.tasks.keys(),
                     "Invalid replacement in " + change)
                src, dest = route
                if any(e.get("review", {}).get("change") == change for e in self.events.values()):
                    need(change in outstanding(self.tasks[src]) or self.tasks[src].get("replacement") == dest,
                         "Carry through the recorded replacement of " + src)
        self.folders = {p.name for p in (ROOT / "experiments").iterdir()
                        if p.is_dir() and (p / "evidence").is_dir()}
        for name in self.folders:
            need(name in self.studies and f"experiments/{name}/README.md" in self.studies[name]["refs"],
                 "Unindexed study " + name)
        check_nodes(self.nodes)
        self.pending = [k for k in self.changes if k not in self.told]

    def fingerprints(self):
        # The study manifest covers all records. tools/check.py verifies its contents.
        # For other sources check cited files directly. Do not pin generated pages.
        hashes = {}
        result = {}
        for k, node in self.nodes.items():
            refs = node["refs"] + ([f"experiments/{k}/SHA256SUMS"] if k in self.folders else [])
            for path in refs:
                if path not in hashes:
                    hashes[path] = sha256(source(path).read_bytes()).hexdigest()
            # Task edits have their own append-only history. Watch their sources.
            item = {} if k in self.tasks else node
            result[k] = body_hash([item, {f: hashes[f] for f in refs}])
        return result

    def changed(self, new=None):
        ledger = read(MEM / "reviewed.json")
        stored = ledger["inputs"]
        for key, digest in ledger["changes"].items():
            need(key in self.changes and body_hash(self.changes[key]) == digest,
                 "Keep the historical change " + key + " intact and give the correction a fresh ID.")
        for key, digest in ledger["checkpoints"].items():
            need(key in self.events and body_hash(self.events[key]) == digest,
                 "Missing or rewritten handover " + key + ". Preserve its history.")
        if new is None:
            new = self.fingerprints()
        missing = stored.keys() - new.keys()
        need(not missing, "Keep earlier IDs and narrow their use. Missing " + str(sorted(missing)))
        return {k for k in new if stored.get(k) != new[k]}

    def review_record(self, fingerprints):
        return {"inputs": fingerprints,
                "changes": {k: body_hash(r) for k, r in self.changes.items()},
                "checkpoints": {k: body_hash(e) for k, e in self.events.items()}}

    def confirm_sources(self):
        for name in sorted(self.folders):
            folder = ROOT / "experiments" / name
            need(inventory.manifest(folder).encode() == (folder / "SHA256SUMS").read_bytes(),
                 "Study changed outside its inventory. Inspect " + name + " and run impact " + name)

    def show_impact(self, seeds):
        for k in sorted(downstream(self.nodes, seeds)):
            node = self.nodes[k]
            print(("* " if k in seeds else "  ") + k + " — [" + state_label(node) + "] " + node["title"])
            print("   ", node.get("survives") or node.get("apply") or
                  node.get("comparison") or current_use(node))
        print("Review these uses. An edge alone does not invalidate a result.")

    def status(self):
        current = self.head["focus"]
        item = self.tasks[current]
        print("Recorded checkpoint", self.key, "|", current, "|", state_label(item))
        print(item["title"])
        if item.get("reason"):
            print("Last decision —", item["reason"])
        for k, task in self.tasks.items():
            if task.get("hold"):
                print("Review before using", k, "— see", ", ".join(outstanding(task)))
        for field in ("why", "last", "next", "test"):
            print(field.title(), "—", current_use(item) if field == "next" else item[field])
        if "circularity" in self.rules:
            print("Before investigating —", self.rules["circularity"]["title"],
                  "See memory/clarifications.md#circularity.")
        print("Return order", " → ".join(reversed(self.head["returns"])) or "empty")
        for status in ("waiting", "deferred", "superseded"):
            for k, v in self.tasks.items():
                if v["state"] == status:
                    print(status, k, "→", v.get("replacement", current_use(v)))
        for k in self.pending:
            print("Tell before relying on", k, "—", self.changes[k]["now"])
        print("See memory/README.md. This describes the local copy only.")



IGNORE = set("a an and any are be by can could did does for from had has have her how in into is "
             "it of on or our that the this to was were what when where which with would ada".split())
SAME = {"math": "mathematical", "maths": "mathematical", "mathematics": "mathematical",
        "epistemology": "epistemological", "logical": "logic", "colour": "color",
        "sensing": "sense", "senses": "sense", "readings": "reading", "sensors": "sensor",
        "counts": "count", "acknowledgment": "acknowledge", "acknowledgement": "acknowledge",
        "observing": "observation", "perceiving": "perception", "occasions": "occasion"}


def tokens(s):
    return [SAME.get(x, x) for x in re.findall(r"\w+", s.lower().replace("_", " ")) if x not in IGNORE]


def search_paths():
    for group in ("agenda", "glossary", "reports", "experiments", "sources", "papers"):
        for p in sorted((ROOT / group).rglob("*")):
            if p.is_symlink() or not p.is_file():
                continue
            if (p.suffix in (".txt", ".md") or p.name in ("editions.csv", "inventory.csv")):
                yield p


def find(book, phrase, limit):
    """Rank candidates for a human comparison. Search registers and archive text too."""
    q = tokens(phrase)
    need(q and limit > 0, "Give a distinctive term and positive limit.")
    query = set(q)

    def score(s):
        terms = tokens(s)
        n = len(query.intersection(terms))
        return (n, int(" ".join(q) in " ".join(terms)), -len(terms))

    matches = []
    for key, item in book.nodes.items():
        names = [key, item["title"], *item.get("aliases", [])]
        exact_file = any(phrase.casefold() in (p.casefold(), Path(p).name.casefold()) for p in item["refs"])
        primary = max(score(s) for s in names)
        values = [str(v) for k, v in item.items() if k not in ("refs", "depends")]
        rank = (int(exact_file), score(" ".join(values + [key]))[0], *primary)
        if rank[0] or rank[1]:
            matches.append((rank, key))
    for rank, key in sorted(matches, reverse=True)[:limit]:
        node = book.nodes[key]
        page = ("clarifications" if key in book.rules else "studies" if key in book.studies
                else "changes" if key in book.changes else "README")
        state = state_label(node)
        print(f"{key} — [{state}] {node['title']}  (memory/{page}.md#{key})")
        print(" ", node.get("comparison") or node.get("now") or
              node.get("statement") or node.get("why"))
        if key in book.rules:
            print(" ", node["apply"])
        if key in book.tasks:
            print(" ", current_use(node))
        print(" ", " | ".join(node["refs"][:3]))
    if not matches:
        print("No indexed candidate for", phrase)
    found = []
    for path in search_paths():
        best = None
        for no, line in enumerate(path.read_text(encoding="utf8").splitlines(), 1):
            rank = score(line)
            if rank[0] and (not best or rank > best[0]):
                best = (rank, no, line.strip())
        if best:
            rank, no, line = best
            found.append((rank, path.relative_to(ROOT).as_posix(), no, line))
    print("Text leads in guides, plans, archive texts and inventories")
    for rank, path, no, line in sorted(found, reverse=True)[:limit]:
        print(f"  {path} line {no} ({rank[0]}/{len(query)}) {line[:130]}")
    print("Prior-work check — memory/guide.md and memory/studies.md.")
    print("Compare recipient, time, grants, possible histories, intervention, actual use and result.")
    print("This is a local text search. A miss cannot establish novelty. Inspect linked records and editions.")


def links(refs):
    return " · ".join(f"[{Path(r).parent.name if r.endswith('/README.md') else Path(r).name}](../{r})"
                      for r in refs)


def pages(b):
    destinations = {k: file for file, group in
                    zip(["clarifications.md", "studies.md", "changes.md", "README.md"],
                        [b.rules, b.studies, b.changes, b.tasks]) for k in group}

    def link(k):
        return f"[{k}]({destinations[k]}#{k})"

    def basis(item):
        related = ", ".join(link(k) for k in item["depends"])
        return (("Review if these change — " + related + ". ") if related else "") + links(item["refs"])

    def contents(group):
        return "\n".join(f"- [{r['title']}](#{k})" for k, r in group.items())

    def details(k, item):
        return [f"## {k}", f"**{item['title']}** · {item['state']}", item["why"],
                *(["**Review before resuming** — " + ", ".join(map(link, outstanding(item)))]
                  if outstanding(item) else []),
                *(["**Last decision** — " + item["reason"]] if item.get("reason") else []),
                "**Last checked** — " + item["last"],
                ("**Superseded by** — " + link(item["replacement"]) if item.get("replacement")
                 else "**Next** — " + current_use(item)),
                "**What would change this** — " + item["test"], basis(item)]

    nav = ("[Home](../README.md) · [Resume](README.md) · [Clarifications](clarifications.md) · "
           "[Prior work](studies.md) · [What changed](changes.md) · [How to maintain this](guide.md)")
    footer = "*Generated from the [working records](guide.md). Change the records first.*"
    focus = b.head["focus"]
    returns = b.head["returns"]
    now = ["# Where we stopped", nav,
           "**Before reusing a result** · [Conclusions flagged by Trace](trace/README.md)",
           "Latest recorded in this copy · [" + b.key + "](checkpoints/" + b.key + ".json)",
           *details(focus, b.tasks[focus])]
    if returns:
        now += ["**Return in this order** — " + " → ".join(link(k) for k in reversed(returns))]
    now += ["## Before continuing",
            "Check the [distinction between deduction and criticism](clarifications.md#logic), "
            "[who did what](clarifications.md#credit) and [the place of questions](clarifications.md#automatic). "
            "The [comparison of earlier titles](../sources/path-guide.md) helps identify reused work."]
    if "circularity" in b.rules:
        now.append(f"[{b.rules['circularity']['title']}](clarifications.md#circularity) "
                   "Use the [check before and after a study](../agenda/episode.md#could-the-setup-already-settle-the-claim).")
    if b.pending:
        now += ["**Changes to mention before relying on them** — " + ", ".join(link(k) for k in b.pending)]
    visible = [k for k, v in b.tasks.items() if k != focus and v["state"] != "done"]
    if visible:
        rows = ["| Line | Status | Reason or return condition |", "| --- | --- | --- |"]
        for k in visible:
            item = b.tasks[k]
            why = "Use " + link(item["replacement"]) + ". " + item["why"] if item.get("replacement") else current_use(item)
            rows += [f"| {link(k)} | {item['state']} | " + why.replace("|", "\\|") + " |"]
        now.append("\n".join(rows))
    now.append("## Return history")
    now.append("The opening sequence reconstructs the publication and two interruptions. "
               "Each handover names its parent. The order of siblings conveys no priority.")
    rows = []
    for key in b.order:
        e = b.events[key]
        rows.append(f"- [{key}](checkpoints/{key}.json) → {link(e['focus'])}. {e['note']}")
    now.append("\n".join(rows))
    for k in visible:
        now += details(k, b.tasks[k])
    for k, v in b.tasks.items():
        if v["state"] == "done":
            now += [f"## {k}", "**Completed** · " + v["title"] + ". " + v["last"], basis(v)]

    rules = ["# Clarifications and working interpretations", nav,
             "These are public paraphrases. A project clarification sets the scope of our work. "
             "A working interpretation remains open to criticism. Links point to applications, "
             "which may predate a clarification. They do not purport to quote its author.",
             contents(b.rules)]
    changes = ["# What changed and what still stands", nav,
               "Use the change that affects the claim at hand. A new reading can leave the old record intact. "
               "A change in priority is not a failed experiment.", contents(b.changes)]
    studies = ["# Have we done this before?", nav,
               "Compare the recipient, time, available inputs, possible histories, intervention and use. "
               "Different titles can describe the same evidence. Matching titles can hide different procedures. "
               "See the [source map](../sources/path-guide.md) for the editions and omissions.",
               "### Registered experiments", contents({k: r for k, r in b.studies.items() if k in b.folders}),
               "### Related plans, texts and earlier cases",
               contents({k: r for k, r in b.studies.items() if k not in b.folders})]
    for k, r in b.rules.items():
        rules += ["## " + k, f"**{r['title']}** · {r['origin']}", r["statement"], r["apply"], basis(r)]
    for k, r in b.changes.items():
        changes += ["## " + k, f"**{r['title']}** · {r['kind']}", "**Earlier** — " + r["before"],
                    "**Current reading** — " + r["now"], "**Why** — " + r["why"],
                    "**Keep** — " + r["survives"], basis(r)]
    for k, r in b.studies.items():
        studies += ["## " + k, f"**{r['title']}**", " · ".join(r["aliases"]), r["comparison"], basis(r)]
    return {MEM / name: "\n\n".join(content + [footer]) + "\n"
            for name, content in [("README.md", now), ("clarifications.md", rules),
                                  ("studies.md", studies), ("changes.md", changes)]}


def render(book, write=False):
    for path, contents in pages(book).items():
        if write:
            path.write_text(contents, encoding="utf8")
        else:
            need(path.exists() and path.read_text(encoding="utf8") == contents,
                 "Outdated " + path.name + ". Rebuild the views after reviewing changes.")



def edit(book, args):
    need(args.at == book.key, "Stale handover. Current head is " + book.key)
    old = book.head["focus"]
    stack = book.head["returns"].copy()
    mode, action = args.command, args.command
    updates, told, focus = {}, [], old
    book.confirm_sources()
    ledger = read(MEM / "reviewed.json")
    initial = book.fingerprints()
    drift = book.changed(initial)
    need(mode == "review" or not drift, "Review changes first " + str(sorted(drift)))

    if mode == "pause":
        focus = args.task
        need(focus not in book.nodes, "Use a new interruption ID")
        need(set(args.uses) <= book.nodes.keys(), "Unknown dependency")
        updates[old] = {"state": "paused", "return_state": book.tasks[old]["state"]}
        if args.return_to:
            updates[old]["next"] = args.return_to
        stack.append(old)
        updates[focus] = dict(title=args.title, why=args.reason, state="active",
                              last=args.last, next=args.next, test=args.test,
                              depends=args.uses, refs=args.ref)
    elif mode == "resume":
        need(stack, "There is no interrupted task")
        focus = stack.pop()
        task = book.tasks[focus]
        for k in (old, focus):
            need(not outstanding(book.tasks[k]), "Resolve the changes affecting " + k + " before resuming")
        updates[old] = {"state": "done", "last": args.reason}
        updates[focus] = {"state": task["return_state"]}
    elif mode in ("save", "resolve"):
        target = old if mode == "save" else args.task
        need(target in book.tasks, "Unknown line " + target)
        need(bool(book.tasks[target].get("hold")) == (mode == "resolve"),
             "Use resolve only for a held task, save for an open task")
        holds = outstanding(book.tasks[target]).copy()
        if mode == "resolve":
            cited = args.change or (holds[0] if len(holds) == 1 else None)
            need(cited in holds, "Name one outstanding --change from " + ", ".join(holds))
            need(book.changes[cited].get("route", [None])[0] != target,
                 "Use redirect to carry out this supersession")
            holds.remove(cited)
        updates[target] = dict(last=args.last, next=args.next, reason=args.reason, hold=holds)
    elif mode == "redirect":
        src, dest = args.task, args.by
        need(src in book.tasks and dest in book.tasks and src != dest,
             "Name the earlier and replacement tasks")
        need(book.tasks[src]["state"] not in ("superseded", "done") and
             book.tasks[dest]["state"] == "proposed" and not book.tasks[dest].get("hold"),
             "Choose a live line and an available replacement")
        need(args.change in book.changes and outstanding(book.tasks[src]) == [args.change],
             "Record the change and what survives before redirecting")
        need(book.changes[args.change].get("route") == [src, dest] and
             book.changes[args.change]["kind"] == "superseded",
             "The change must name this exact route from the old task to its replacement")
        updates[src] = dict(state="superseded", replacement=dest, why=args.reason, hold=[])
        if src in stack:
            stack[stack.index(src)] = dest
            updates[dest] = {"state": "paused", "return_state": "proposed"}
        elif src == old:
            focus = dest
            updates[dest] = {"state": "proposed"}
    elif mode == "tell":
        need(set(args.ids) <= set(book.pending), "Use unreported change IDs only")
        told = args.ids
    elif mode == "review":
        need(drift, "There are no changes to review")
        need(set(args.ids) == drift, "Review every changed input explicitly " + str(sorted(drift)))
        need(args.change in book.changes and args.change in drift and args.change not in ledger["changes"],
             "Provide a fresh change entry stating what survives")
        covered = set(book.changes[args.change]["depends"]) | {args.change}
        need(drift <= covered, "Link the changed entries from the review " + str(sorted(drift-covered)))
        affected = {k for k in downstream(book.nodes, drift) if k in book.tasks and
                    book.tasks[k]["state"] not in {"done", "superseded"}}
        keep = set(args.keep)
        route = book.changes[args.change].get("route")
        need(not any("route" in book.changes[k] for k in drift.intersection(book.changes)
                     if k != args.change and k not in ledger["changes"]),
             "Review a new replacement separately")
        if route:
            src, dest = route
            need(book.tasks[src]["state"] not in ("done", "superseded") and
                 book.tasks[dest]["state"] == "proposed" and src not in keep and
                 not any(book.changes[c].get("route", [None])[0] == src
                         for c in outstanding(book.tasks[src])),
                 "A replacement needs an open source and a proposed destination")
            affected.add(src)
        need(keep <= affected, "Only retain affected open lines " + str(sorted(affected)))
        for k in affected - keep:
            updates[k] = {"hold": outstanding(book.tasks[k]) + [args.change]}
    else:
        raise ValueError("Unknown action " + mode)
    event_id = args.event or (mode + "-" + uuid4().hex[:10])
    event = dict(id=event_id, parents=[args.at], action=action, note=args.reason,
                 focus=focus, returns=stack, updates=updates, told=told)
    if mode == "review":
        event["review"] = {"change": args.change, "checked": sorted(drift), "retained": sorted(keep),
                           "affected": sorted(affected | downstream(book.nodes, drift))}
    if mode == "resolve":
        event["change"] = cited
    if mode == "redirect":
        event["change"] = args.change
        event["route"] = [src, dest]
    future = Book(event)
    views = pages(future)
    locked = future.fingerprints()
    need(locked.keys() == initial.keys() | ({focus} if mode == "pause" else set()) and
         all(locked[k] == digest for k, digest in initial.items()),
         "Inputs changed during the update. Read them again before saving.")
    current = Book()
    need(current.events == book.events and current.fingerprints() == initial
         and read(MEM / "reviewed.json") == ledger,
         "Another writer moved the handover")
    dest = MEM / "checkpoints" / (event_id + ".json")
    with dest.open("x", encoding="utf8") as f:
        f.write(pretty(event))
    # A racing writer leaves two explicit heads for reconciliation.
    need(Book().key == event_id, "Handover moved during save")
    if mode == "pause":
        locked = {**ledger["inputs"], focus: locked[focus]}
    elif mode != "review":
        locked = ledger["inputs"]
    (MEM / "reviewed.json").write_text(pretty(future.review_record(locked)), encoding="utf8")
    for path, body in views.items():
        path.write_text(body, encoding="utf8")
    print("Saved", event_id, "→", focus, "·", current_use(future.tasks[focus]))


def parser():
    p = argparse.ArgumentParser(description=__doc__)
    commands = p.add_subparsers(dest="command", required=True)
    commands.add_parser("status", help="Recover current work, paused lines and changes to mention")
    commands.add_parser("head", help="Print the current checkpoint name")
    commands.add_parser("check", help="Check sources, links, handovers and generated pages")
    commands.add_parser("build", help="Regenerate public pages without accepting changed inputs")
    t = commands.add_parser("trace", help="Recheck Trace and inspect or close recorded warnings")
    actions = t.add_subparsers(dest="action", required=True)
    actions.add_parser("scan").add_argument("--quiet", action="store_true")
    actions.add_parser("import").add_argument("notice", type=Path)
    close = actions.add_parser("close")
    close.add_argument("issue")
    close.add_argument("--reason", required=True, help="Public decision and what survives")
    q = commands.add_parser("find", help="Search by topic, earlier wording or example")
    q.add_argument("query", nargs="+")
    q.add_argument("--limit", type=int, default=5)
    q = commands.add_parser("impact", help="Show dependent interpretations and plans")
    q.add_argument("targets", nargs="+", help="IDs or source paths")
    for name in ("pause", "resume", "save", "resolve", "redirect", "review", "tell"):
        q = commands.add_parser(name)
        q.add_argument("--at", required=True, help="Head read before starting this work")
        q.add_argument("--event", help="Unique checkpoint ID (optional)")
        q.add_argument("--reason", required=True, help="Public reason, or completed outcome on resume")
        if name in ("pause", "save", "resolve"):
            q.add_argument("--last", required=True)
            q.add_argument("--next", required=True)
        if name in ("pause", "redirect", "resolve"):
            q.add_argument("task")
        if name == "pause":
            q.add_argument("--title", required=True)
            q.add_argument("--uses", nargs="+", required=True)
            q.add_argument("--ref", action="append", required=True, help="Path from repository root")
            q.add_argument("--test", required=True)
            q.add_argument("--return-to", help="Precise unfinished step of the interrupted line")
        if name in ("review", "tell"):
            q.add_argument("ids", nargs="+")
        if name in ("review", "redirect"):
            q.add_argument("--change", required=True)
        if name == "resolve":
            q.add_argument("--change", help="Which change was resolved (required if several are pending)")
        if name == "review":
            q.add_argument("--keep", nargs="+", default=[], help="Affected open lines explicitly cleared")
        if name == "redirect":
            q.add_argument("--by", required=True)
    return p


def main():
    args = parser().parse_args()
    mode = args.command
    # Run before the ordinary source-drift check. A changed premise is
    # precisely when a record of its affected conclusions matters most.
    opened = {}
    if mode in ("trace", "status", "check", "impact"):
        opened = trace_memory.review(ROOT, args)
    if mode == "trace":
        if args.action in ("scan", "import") and opened:
            raise ValueError("Trace has unresolved reviews.")
        return
    book = Book()
    if mode in ("find", "resume") and (MEM / "trace/reviews.json").is_file():
        opened = trace_memory.replay(read(MEM / "trace/reviews.json"))
        if opened:
            print("Outstanding Trace reviews", ", ".join(opened), "— see memory/trace/README.md")
    if opened:
        direct = {x["study"] for e in opened.values()
                  for x in [e["finding"], *e["finding"]["affected"]]}
        uses = downstream(book.nodes, direct) & book.tasks.keys()
        relevant = sorted(k for k in uses if book.tasks[k]["state"] not in ("done", "superseded"))
        if relevant:
            print("Related work to inspect, by study reference only —", ", ".join(relevant))
    if mode == "head":
        print(book.key)
        return
    if mode in ("find", "impact"):
        # Keep the sources searchable during review, while flagging stale guidance.
        try:
            book.confirm_sources()
            changed = book.changed()
            if changed:
                print("Review pending. Check affected uses of", ", ".join(sorted(changed)))
        except (ValueError, OSError) as exc:
            print("Review pending.", exc)
    if mode == "find":
        find(book, " ".join(args.query), args.limit)
    elif mode == "impact":
        book.show_impact(set().union(*(locate(book, t) for t in args.targets)))
    elif mode in ("check", "status", "build"):
        book.confirm_sources()
        if mode == "status":
            book.status()
        changed = book.changed()
        if changed:
            print("Review required", ", ".join(sorted(changed)))
            book.show_impact(changed)
            raise ValueError("Review the changed bases before returning to affected work.")
        ledger = read(MEM / "reviewed.json")
        unrecorded = book.events.keys() - ledger["checkpoints"].keys()
        if unrecorded:
            need(mode == "build", "Inspect new handovers and run build to record " + str(sorted(unrecorded)))
            need(Book().events == book.events and read(MEM / "reviewed.json") == ledger,
                 "Another writer moved the handover")
            (MEM / "reviewed.json").write_text(pretty(book.review_record(ledger["inputs"])), encoding="utf8")
        if mode in ("build", "check"):
            render(book, write=mode == "build")
            print(f"{len(book.rules)} principles, {len(book.studies)} prior-work entries, "
                  f"{len(book.changes)} revisions, {len(book.tasks)} tasks. Head {book.key}.")
        if mode == "check":
            subprocess.run([sys.executable, "-ISB", str(ROOT / "tools/check.py")], check=True)
            need(not opened, "Trace has unresolved reviews.")
    else:
        edit(book, args)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, TypeError, OSError, subprocess.CalledProcessError) as exc:
        sys.exit(f"Review needed. {exc}")
