"""Make the offline candidate basis reader and plain text. Requires Pandoc 3."""
from html import escape
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from read_perception import ROOT, LINK, convert, text_table

HOME = ROOT / "reports/candidate-basis"
PAGES = {
    "report": HOME / "README.md",
    "make": ROOT / "papers/a-basis-for-local-operations.md",
    "survive": ROOT / "papers/which-parts-have-to-communicate.md",
    "group": ROOT / "papers/a-grouping-made-before-use.md",
    "different": ROOT / "papers/when-the-sense-discloses-something-else.md",
    "trials": ROOT / "experiments/contact-basis/README.md",
    "prior": HOME / "evidence.md",
}
HERE_LINK = {v.resolve(): k for k, v in PAGES.items()}


def plain_text(raw):
    tables = []

    def hold(m):
        tables.append(text_table(m))
        return f"TBLHOLD{len(tables)}END\n"

    raw = re.sub(r"(?:^\|.*\|\n)+", hold, raw, flags=re.M)
    text = convert(raw, "plain")
    for i, table in enumerate(tables, 1):
        assert text.count(f"TBLHOLD{i}END") == 1
        text = text.replace(f"TBLHOLD{i}END", table.rstrip())
    return text


def main():
    references = []
    pages, titles = {}, {}
    for key, path in PAGES.items():
        title, raw = path.read_text().split("\n\n", 1)
        titles[key] = title.removeprefix("# ")

        def mark(m):
            label, href = m.groups()
            target, _, anchor = href.partition("#")
            other = (path.parent / target).resolve()
            assert other.is_file() and other.is_relative_to(ROOT)
            if other in HERE_LINK:
                return f"[{label}](#{HERE_LINK[other]})"
            idx = len(references) + 1
            references.append((key, label.strip("*"), other.relative_to(ROOT).as_posix(), anchor))
            return f'[{label}](#ref{idx})<sup>{idx}</sup>'

        body = convert(LINK.sub(mark, raw).replace("```sh", "```"), "html5")
        body = re.sub(r' id="[^"]+"', "", body)
        body = body.replace("<table", '<div class="scroll"><table').replace("</table>", "</table></div>")
        pages[key] = body

    names = ["Report", "Construction", "Proof", "Grouping", "Different senses", "Tests", "46 studies"]
    menu = "".join(f'<a href="#{k}">{name}</a>' for k, name in zip(PAGES, names))
    nav = f'<details><summary>Contents and evidence</summary><nav>{menu}<a href="#sources">Sources</a></nav></details>'
    top = '<p class="up"><a href="#contents">Back to contents ↑</a></p>'
    examples = (HERE / "basis_example.html").read_text()
    supplementary = "".join(
        f'<article id="{k}">{top}<div class="overline">Further reading · {i}</div>'
        f'<h2 class="title">{escape(titles[k])}</h2>{pages[k]}</article>'
        for i, k in enumerate(list(PAGES)[1:], 1))
    refs = "".join(f'<li id="ref{i}"><a href="#{k}">{escape(name)} ↑</a>'
                   f'<code>{escape(path + ("#" + frag if frag else ""))}</code></li>'
                   for i, (k, name, path, frag) in enumerate(references, 1))

    doc = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>What does Ada need to keep? · Fable Inquiry</title><style>{CSS}</style></head>
<body><main>
<header id="contents">
<div class="overline">Fable Inquiry &nbsp; / &nbsp; 30 December 2026</div>
<h1>{escape(titles['report'])}</h1>
<p>One later reading can make an earlier difference indispensable.
Change the readings below or <a href="#report">go straight to the argument</a>.</p>
{nav}</header>
{examples}
<article id="report">{top}<div class="overline">Report</div>{pages['report']}</article>
{supplementary}
<article id="sources">{top}<h2>Where to find the sources</h2>
<p>Paths start at the root of the research package. Each arrow returns to the document citing the source.</p>
<ol>{refs}</ol>{top}</article></main></body></html>
"""
    ids = re.findall(r' id="([\w-]+)"', doc)
    assert len(set(ids)) == len(ids) and set(re.findall(r'href="#([^"]+)"', doc)) <= set(ids)
    (HOME / "Read.html").write_text(doc)
    notes = []

    def cite(m):
        label, href = m.groups()
        target, _, anchor = href.partition("#")
        item = (HOME / target).resolve().relative_to(ROOT).as_posix()
        notes.append(f'[{len(notes)+1}] {label.strip("*")}   {item}' + ("#" + anchor if anchor else ""))
        return f"{label} [{len(notes)}]"

    body = plain_text(LINK.sub(cite, PAGES["report"].read_text()))
    (HOME / "Read.txt").write_text(body + "\nSources in the research package\n\n" + "\n".join(notes) + "\n")
    print(f"{len(pages)} texts and {len(references)} source references.")


CSS = """
:root{--paper:#fcfbf7;--ink:#192e34;--leaf:#006455;--line:#c3d4d0;--pale:#e6f1ec}
*{box-sizing:border-box}
body{margin:0;color:var(--ink);background:var(--paper);font:19px/1.62 Georgia,serif}
main{max-width:48rem;padding:clamp(15px,4vw,35px);margin:auto}
header{border-top:4px solid var(--leaf);padding-top:1.4rem}h1,h2,h3{line-height:1.14;text-wrap:balance}
h1{letter-spacing:-.04em;font-size:clamp(2.45rem,7vw,4.25rem);margin:.43em 0}
h2{font-size:clamp(1.6rem,4vw,2.15rem);margin:1.8em 0 .58em;letter-spacing:-.017em}
h3{margin-top:2em}li{margin:.65em 0}ul,ol{padding-left:1.4em}
.overline{font:700 .78rem/1.4 system-ui,sans-serif;color:var(--leaf);text-transform:uppercase;letter-spacing:.115em}
a{color:var(--leaf);text-decoration-thickness:1px;text-underline-offset:.18em}
a:hover{color:#943415}sup{font:600 .64em system-ui;color:var(--leaf)}
summary{cursor:pointer;color:var(--leaf);font:600 1rem system-ui}details nav{margin-top:.8rem}
nav,.buttons{display:flex;gap:.45rem;flex-wrap:wrap}
button,nav a{padding:.48rem .8rem;background:var(--paper);border:1px solid #8baaa2;border-radius:7px;
font:600 .89rem/1.4 system-ui,sans-serif;text-decoration:none;color:var(--leaf);cursor:pointer}
nav a:hover,button:hover{background:var(--pale)}
button[aria-pressed=true]{background:var(--leaf);color:white;border-color:var(--leaf)}
:focus-visible{outline:3px solid #ac5520;outline-offset:3px}
p{margin:1em 0}.up,.aside{font: .95rem/1.5 system-ui;color:#435861}
.up{border-top:1px solid var(--line);padding:.65em 0 1.3em;margin-top:3em}
.lab{margin-top:2rem;background:#fff;border:1px solid var(--line);border-radius:14px;
padding:clamp(12px,3vw,26px);font:1rem/1.55 system-ui}
.lab h2,.title{margin-top:.45em}.lab h2{font:700 1.65rem/1.2 Georgia,serif}
#grid,.scroll,pre{overflow-x:auto;max-width:100%}
#grid{margin:1.2em 0}
table{width:100%;border-collapse:collapse;font:1rem/1.42 system-ui,sans-serif}
th,td{padding:.7em;text-align:left;vertical-align:top;border-bottom:1px solid var(--line)}
th{background:var(--pale);color:#134439}
#grid td,#grid th{text-align:center;padding:.5rem .18rem;font-variant-numeric:tabular-nums;vertical-align:middle}
#grid th:first-child{text-align:left;width:18%;padding-left:.5em}
#grid td.diff{background:#ffe2ac;color:#613800;font-weight:750}
#grid .signals td{color:#455e64;background:#f3f7f6}
#grid select{font:inherit;border:1px solid #91aaa7;background:white;color:#103d36;min-height:2.15rem;border-radius:6px}
#result{color:#00493e;font-weight:630}
pre,code{font: .84rem/1.5 ui-monospace,monospace}pre{background:var(--pale);padding:1em}
#sources code{display:block;overflow-wrap:anywhere}#sources li:target{background:#ffe2ac}
article{overflow-wrap:anywhere}
@media(max-width:540px){body{font-size:17px}th,td{padding:.42em;font-size:.89rem}
#grid td,#grid th{padding:.42rem 1px;font-size:.81rem}#grid select{width:1.85rem}
.lab{margin-inline:-8px;padding:12px}.lab .aside{font-size:.86rem}
nav a,button{padding:.5rem .6rem}.scroll table{min-width:305px}}
@media(max-width:355px){
#grid{margin-left:-7px;margin-right:-7px;max-width:none}
#grid th:first-child{padding-left:.20em;width:15%}
#grid select{width:1.68rem;min-height:2.45rem;padding:0;appearance:none;
-webkit-appearance:none;text-align:center;text-align-last:center;font-size:1rem;border-bottom:3px solid #65978d}
#grid td,#grid th{padding:.42rem 1px;font-size:.78rem}}
@media print{.lab,.up,nav{display:none}article{break-before:page}
a{color:inherit;text-decoration:none}body{font-size:11pt}main{max-width:none}h2,h3{break-after:avoid}tr{break-inside:avoid}}
"""

if __name__ == "__main__":
    main()
