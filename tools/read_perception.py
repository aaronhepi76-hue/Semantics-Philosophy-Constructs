"""Build the offline reading copies using Pandoc 3 and relative source names."""
from html import escape
from pathlib import Path
import re
import subprocess
import textwrap
from itertools import zip_longest

ROOT = Path(__file__).resolve().parents[1]
HOME = ROOT / 'reports' / 'what-can-ada-perceive'
LINK = re.compile(r'\[([^\]\n]+)\]\(([^)\n]+)\)')


def convert(text, target):
    wrap = 'auto' if target == 'plain' else 'none'
    return subprocess.run(['pandoc', '--from=gfm', '--to='+target, '--wrap='+wrap, '--columns=94'],
                          text=True, input=text, capture_output=True, check=True).stdout


def text_table(match):
    rows = [[cell.strip().replace('**', '') for cell in row.strip('|').split('|')]
            for row in match[0].strip().splitlines()]
    rows.pop(1)
    width = [max(len(x) for x in column) for column in zip(*rows, strict=True)]
    while sum(width) + 3 * (len(width)-1) > 94:
        width[width.index(max(width))] -= 1
    rendered = []
    for i, row in enumerate(rows):
        lines = [textwrap.wrap(value, columns) for value, columns in zip(row, width)]
        for values in zip_longest(*lines, fillvalue=''):
            rendered.append('   '.join(v.ljust(w) for v, w in zip(values, width)).rstrip())
        if i == 0:
            rendered.append('   '.join('-' * n for n in width))
        elif max(len(ls) for ls in lines) > 1:
            rendered.append('')
    return '\n'.join(rendered).strip() + '\n'


def build():
    text = (HOME / 'README.md').read_text(encoding='utf8')
    title, subtitle, navigation, rest = text.split('\n\n', 3)
    assert title.startswith('# ') and navigation.startswith('[Reading copy]')
    title = title[2:]
    subtitle = subtitle.strip('*')
    sections = re.split(r'^## \d+\. (.+)\n', rest, flags=re.M)
    assert len(sections) == 19
    lead, articles = sections[0], list(zip(sections[1::2], sections[2::2]))
    sources = []

    def register(m):
        name, href = m.groups()
        relative, sep, part = href.partition('#')
        file = (HOME / relative).resolve()
        if not file.is_file():
            raise ValueError('Missing source ' + href)
        sources.append((name, str(file.relative_to(ROOT)) + sep + part))
        return len(sources)

    def mark(m):
        i = register(m)
        return f'<a href="#s{i}" id="r{i}">{escape(m[1])}<sup>{i}</sup></a>'

    def plain(m):
        return f'{m[1]} [{register(m)}]'

    links = navigation.split(' · ', 2)[-1]
    intro = convert(LINK.sub(mark, lead), 'html5')
    body = ''.join(f'<section id="p{i}"><h2><small>{i:02d}</small> {escape(t)}</h2>'
                   + convert(LINK.sub(mark, b), 'html5') + '<a class="back" href="#topics">Contents ↑</a></section>'
                   for i, (t, b) in enumerate(articles, 1))
    more = convert(LINK.sub(mark, links), 'html5')
    index = ''.join(f'<li><a href="#p{i}">{escape(t)}</a></li>'
                    for i, (t, _) in enumerate(articles, 1))
    files = ''.join(f'<li id="s{i}"><a href="#r{i}">{escape(n)} ↩</a><code>{escape(p)}</code></li>'
                    for i, (n, p) in enumerate(sources, 1))
    doc = PAGE.format(title=escape(title), subtitle=escape(subtitle.split(" · ", 1)[-1]), style=STYLE, lead=intro,
                      index=index, body=body, files=files, more=more)
    doc = re.sub(r'<colgroup>.*?</colgroup>', '', doc, flags=re.S)
    doc = doc.replace('<table>', '<div class="table"><table>').replace('</table>', '</table></div>')
    ids = re.findall(r' id="([^"]+)"', doc)
    assert len(set(ids)) == len(ids) and set(re.findall(r'href="#([^"]+)"', doc)) <= set(ids)
    (HOME / 'Read.html').write_text(doc, encoding='utf8')
    saved = sources[:]
    sources.clear()
    raw = LINK.sub(plain, rest+'\n\n'+links)
    assert saved == sources
    end = '\n'.join(f'[{i}] {name}\n    {path}' for i, (name, path) in enumerate(sources, 1))
    tables = []
    def token(m):
        tables.append(text_table(m))
        return f'READTABLE{len(tables)}END\n'
    raw = re.sub(r'(?:^\|.*\|\n)+', token, raw, flags=re.M)
    body = convert(raw, 'plain')
    for i, table in enumerate(tables, 1):
        assert body.count(f'READTABLE{i}END') == 1
        body = body.replace(f'READTABLE{i}END', table.rstrip())
    (HOME / 'Read.txt').write_text(title + '\n' + subtitle + '\n\n' + body +
                                   '\nLocations in the research archive\n\n' + end + '\n', encoding='utf8')
    print(f'{len(articles)} chapters, {len(sources)} references.')


PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><style>{style}</style></head><body>
<main>
<header><p class="series">Computational Semantics <span>/</span> Fable Inquiry</p>
<h1>{title}</h1><p class="date">{subtitle}</p></header>
<article class="lead">{lead}</article>
<nav id="topics" aria-label="Contents"><h2>Contents</h2><ol>{index}</ol><a href="#sources">Evidence and further reading ↓</a></nav>
{body}
<section id="sources"><h2>Evidence and further reading</h2>
<p>The file locations below are relative to the top of the research archive. Each arrow takes you back to the passage that refers to that file.</p>
{more}
<ol>{files}</ol><a class="back" href="#topics">Contents ↑</a></section>
</main></body></html>
"""

STYLE = """
*{box-sizing:border-box}
html{color-scheme:light;background:#fbfaf6;color:#172b2e;scroll-padding-top:1rem}
body{margin:0;font:1.17rem/1.65 Georgia,'Liberation Serif',serif}
main{max-width:46rem;margin:auto;padding:clamp(1rem,4vw,2rem) clamp(1rem,4vw,1.6rem) 6rem}
header{margin-bottom:2rem;border-top:5px solid #19594f;padding:1.3rem 0 1rem;border-bottom:1px solid #c7cdc6}
.series,.date,nav,.back,small,#sources li,table{font-family:system-ui,sans-serif}
.series{font-size:.73rem;font-weight:700;letter-spacing:.13em;text-transform:uppercase;color:#18574d}
.series span{color:#a34428;margin:0 .35em}
.date,.back,.series{margin:0}
.date,.back{font-size:.9rem;color:#475b59}
h1,h2,h3{font-weight:500;letter-spacing:-.025em;line-height:1.15;text-wrap:balance;margin:1.35em 0 .6em;color:#103f3b}
h1{font-size:clamp(2.4rem,7vw,4.1rem);margin:.42em 0 .33em}
h2{font-size:clamp(1.7rem,5vw,2.35rem);margin:.5rem 0 .9em}
h3{font-size:1.46em}
small{font-size:.49em;font-weight:600;color:#9a3d22;font-variant-numeric:tabular-nums;letter-spacing:.06em;vertical-align:.17em}
.lead p:first-child{font-size:1.23em;line-height:1.42}
strong{color:#0e3533}
nav{font-size:1rem;border:1px solid #c5d4cc;background:#f1f5ef;padding:1.4rem 1.5rem;margin:2.3rem 0}
nav h2{font:1.65rem Georgia,serif;margin:0}
ol,ul{padding-left:1.5rem}
li{margin:.55em 0;padding-left:.18rem}
li::marker{color:#92361a;font-variant-numeric:tabular-nums}
a{color:#075e58;text-underline-offset:3px;text-decoration-color:#7daaa3;overflow-wrap:anywhere}
a:focus-visible,a:hover{color:#8b3017;text-decoration-color:currentColor}
:target:is(li,a){background:#fbebc6}
sup{font:600 .67em system-ui,sans-serif;margin-left:.16em;color:#973b1e}
section{margin-top:2.5rem;padding-top:1.1rem;border-top:1px solid #b1c4ba}
blockquote{margin:1em 0;padding:.1rem 1.1em;font:600 1rem/1.65 system-ui,sans-serif;background:#f0f3ed;border-left:3px solid #326a5d}
.table{max-width:100%;overflow-x:auto}
table{border-collapse:collapse;width:100%;font-size:.9rem;line-height:1.52;background:#fff}
td,th{text-align:left;vertical-align:top;padding:.6rem .73rem;border-bottom:1px solid #d3ded6}
th{background:#174b46;color:white}
tr.even{background:#f0f4ee}
#sources li{font-size:.96rem;margin:1.3em 0}
code{display:block;font:.88em/1.45 monospace;color:#475b59;overflow-wrap:anywhere;margin-top:.36em}
@media(max-width:520px){
body{font-size:1.08rem}td,th{font-size:.77rem;padding:.45rem .34rem;overflow-wrap:anywhere;hyphens:auto}
#p9 table,#p9 tbody,#p9 thead{display:block}
#p9 tr{display:grid;grid-template-columns:1fr 1.4fr .75fr .75fr}
#p9 th:first-child{display:none}
#p9 td:first-child{grid-column:1/-1;background:#e7efeb;font-weight:600}
#p9 td:not(:first-child),#p9 th{text-align:center;padding:.55rem .13rem}
h3{font-size:1.35em}nav{font-size:.95rem;padding:1rem}.series{font-size:.67rem}.date{font-size:.82rem}
}
@media print{
html{background:white}body{font-size:11pt}main{max-width:none;padding:0}h1{font-size:29pt}
nav,.back{display:none}a{color:inherit;text-decoration:none}
h2,h3{break-after:avoid}table{font-size:9pt}thead{display:table-header-group}tr,#sources li{break-inside:avoid}
th{color:#153b35;background:#eef4ef}section{border:0;padding:0;margin-top:1.9em}.table{overflow:visible}
}
"""


if __name__ == '__main__':
    build()
