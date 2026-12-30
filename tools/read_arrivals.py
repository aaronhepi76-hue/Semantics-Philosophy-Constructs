"""Build the self-contained reading copies. Requires Pandoc, as for read_basis."""
import json
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from read_basis import ROOT, LINK, convert, plain_text, CSS, escape

HOME = ROOT / "reports/which-arrival"
TRIAL = ROOT / "experiments/anonymous-reports"
PAGES = {
    "report": HOME / "README.md",
    "order": ROOT / "papers/a-place-without-a-clock.md",
    "delay": ROOT / "papers/which-arrival-can-still-have-reported.md",
    "counting": ROOT / "papers/an-address-from-the-other-reports.md",
    "memory": ROOT / "papers/what-an-anonymous-report-can-change.md",
    "records": TRIAL / "README.md",
    "question": ROOT / "agenda/without-an-address.md",
    "plans": ROOT / "agenda/without-an-address-test.md",
    "later": ROOT / "agenda/without-an-address-order.md",
}
LABELS = ["Report", "Without ticks", "With ticks", "Covered values", "Memory",
          "Experiments", "Question", "Predictions", "Order test"]
LINKS = {v: k for k, v in PAGES.items()}


def examples():
    results = json.loads((TRIAL / "evidence/order_use.json").read_text())
    orders = {k: v["events"] for k, v in results["ordinary_and_rerouted"].items()
              if "events" in v}
    for extra in ("fourth", "open"):
        log = results[extra]
        orders["".join(row["in"] for row in log)] = log
    assert len(orders) == 4
    layout = (HERE / "arrival_example.html").read_text()
    assert layout.count("__STEPS__") == 1
    return layout.replace("__STEPS__", json.dumps(orders, sort_keys=True))


def main():
    chapters, refs = [], []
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
        if key != "report":
            body = body.replace("<h2>", "<h3>").replace("</h2>", "</h3>")
        chapters.append(f'<article id="{key}"><p class="up"><a href="#contents">Contents ↑</a></p>'
                        f'<div class="overline">{LABELS[len(chapters)]}</div>{title}{body}</article>')
    menu = "".join(f'<a href="#{k}">{v}</a>' for k, v in zip(PAGES, LABELS, strict=True))
    doc = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Which earlier arrival? · Fable Inquiry</title><style>{CSS}</style></head>
<body><main><header id="contents">
<div class="overline">Fable Inquiry &nbsp; / &nbsp; 30 December 2026</div>
<h1>Which earlier arrival?</h1>
<p>How can Ada find where a report belongs when the report carries no address?</p>
<p class="quick"><a href="#report">Read the report</a> &nbsp; · &nbsp; <a href="#try">Try four histories</a></p>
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
    print(f"{len(PAGES)} sections, {len(refs)} cross-references and 4 saved event sequences.")


if __name__ == "__main__":
    main()
