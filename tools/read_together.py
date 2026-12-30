"""Build the self-contained reading copies. Requires Pandoc, as for read_basis."""
import json
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from read_basis import ROOT, LINK, convert, plain_text, CSS, escape

HOME = ROOT / "reports/two-adas"
TRIAL = ROOT / "experiments/two-adas"
PAGES = {
    "report": HOME / "README.md",
    "survive": ROOT / "papers/what-a-partner-can-preserve.md",
    "return": ROOT / "papers/when-a-return-is-needed.md",
    "records": TRIAL / "README.md",
    "question": ROOT / "agenda/two-adas.md",
    "plans": ROOT / "agenda/two-adas-test.md",
    "later": ROOT / "agenda/two-adas-delivery.md",
}
LABELS = ["Report", "What survives", "When a return is needed", "Experiments",
          "Question", "Predictions", "Separate delivery"]
LINKS = {v: k for k, v in PAGES.items()}


def examples():
    results = json.loads((TRIAL / "evidence/histories.json").read_text())
    changes = json.loads((TRIAL / "evidence/delivery.json").read_text())["changes"]

    def steps(rows):
        return [[{k: s[k] for k in ("x", "old", "incoming", "after", "fetched", "pulse")}
                 for s in r["steps"] + [r["fresh"]]] for r in rows[:2]]

    data = {}
    for j,c in results["comparisons"].items():
        data[j] = {"words": c["words"][:2],
                   "modes": {k: steps(v) for k,v in c["modes"].items() if k != "BA"}}
    data["join"] = {k: steps(v) for k,v in results["first_linked_step"].items()}
    data["change"] = {k: changes[k]["cases"] for k in data["adjacent"]["words"]}
    assert data["adjacent"]["modes"]["both"] == data["join"]["1"]
    layout = (HERE / "together_example.html").read_text()
    assert layout.count("__STEPS__") == 1
    return layout.replace("__STEPS__", json.dumps(data, separators=(",", ":")).replace("<", r"\u003c"))


def main():
    chapters, refs, sections = [], [], []
    for key, page in PAGES.items():
        header, raw = page.read_text().split("\n\n", 1)

        def mark(m):
            label, url = m.groups()
            target, _, anchor = url.partition("#")
            path = (page.parent / target).resolve()
            assert path.is_file() and path.is_relative_to(ROOT)
            if path in LINKS:
                return f"[{label}](#{LINKS[path]})"
            i = len(refs)+1
            origin = path.relative_to(ROOT).as_posix() + ("#"+anchor if anchor else "")
            refs.append(f'<li id="ref{i}"><a href="#{key}">{escape(label.strip("*"))} ↑</a>'
                        f'<code>{escape(origin)}</code></li>')
            return f'[{label}](#ref{i})<sup>{i}</sup>'

        body = convert(LINK.sub(mark, raw).replace("```sh", "```"), "html5")
        body = re.sub(r' id="[^"]+"', "", body)
        body = body.replace("<table", '<div class="scroll"><table').replace("</table>", "</table></div>")
        title = '' if key == "report" else f'<h2 class="title">{escape(header[2:])}</h2>'
        if key == "report":
            def jump(m):
                i = len(sections) + 1
                sections.append(f'<li><a href="#part{i}">{m.group(2)}</a></li>')
                return f'<h2 id="part{i}">{m.group(1)}{m.group(2)}</h2>'

            body = re.sub(r"<h2>([0-9]+[.] )(.+?)</h2>", jump, body)
            assert len(sections) == 9
        else:
            body = body.replace("<h3>", "<h4>").replace("</h3>", "</h4>")
            body = body.replace("<h2>", "<h3>").replace("</h2>", "</h3>")
        chapters.append(f'<article id="{key}"><p class="up"><a href="#contents">Contents ↑</a></p>'
                        f'<div class="overline">{LABELS[len(chapters)]}</div>{title}{body}</article>')
    menu = "".join(f'<a href="#{k}">{v}</a>' for k, v in zip(PAGES, LABELS, strict=True))
    doc = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>What two Adas can remember together · Fable Inquiry</title><style>{CSS}
{(HERE / "together.css").read_text()}</style></head>
<body><main><header id="contents">
<div class="overline">Fable Inquiry &nbsp; / &nbsp; 30 December 2026</div>
<h1>What two Adas can remember together</h1>
<p>Each can lose the same distinction working alone. A partner can change what survives while the readings are still arriving.</p>
<nav aria-label="Start"><a href="#report">Read the report</a><a href="#try">Follow the switches</a><a href="#flip">Change a message</a></nav>
<details><summary>Topics in the report</summary><ol class="chapters">{"".join(sections)}</ol></details>
<details><summary>Proofs, records and predictions</summary><nav>{menu}<a href="#sources">Sources</a></nav></details></header>
{examples()}
{"".join(chapters)}
<article id="sources"><p class="up"><a href="#contents">Contents ↑</a></p>
<h2>Where to find the sources</h2><p>Paths start at the root of the research package. An arrow returns to the referring chapter.</p>
<ol>{"".join(refs)}</ol></article></main></body></html>"""
    ids = re.findall(r' id="([\w-]+)"', doc)
    assert len(set(ids)) == len(ids) and set(re.findall(r'href="#([^"]+)"', doc)) <= set(ids)
    (HOME / "Read.html").write_text(doc + "\n")
    notes = []

    def cite(m):
        label, href = m.groups()
        target, _, anchor = href.partition("#")
        origin = (HOME / target).resolve().relative_to(ROOT).as_posix()
        notes.append(f'[{len(notes)+1}] {label.strip("*")}   {origin}' + ("#" + anchor if anchor else ""))
        return f"{label} [{len(notes)}]"

    body = plain_text(LINK.sub(cite, PAGES["report"].read_text()))
    (HOME / "Read.txt").write_text(body + "\nSources in the research package\n\n" + "\n".join(notes) + "\n")
    print(f"{len(PAGES)} sections, {len(refs)} cross-references from the saved contacts and deliveries.")


if __name__ == "__main__":
    main()
