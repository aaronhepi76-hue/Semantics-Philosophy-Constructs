"""Build offline reading copies of the finite verifier findings with Pandoc 3."""
from html import escape
from pathlib import Path
import re
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from read_perception import LINK, PAGE, ROOT, STYLE, convert, text_table

HOME = ROOT/'verifier'
PARTS = [('Pairings.md', 'What has to stay together?'),
         ('Findings.md', 'What did the motor receive?'),
         ('Why-two-displays.md', 'Why two earlier displays suffice')]
EXTRA = """
code{display:inline;margin:0;font-size:.9em}
pre{white-space:pre-wrap;overflow-wrap:anywhere;background:#eaf1ea;padding:1em}
pre code{font:.83rem/1.6 monospace}
#sources li code{display:block;margin-top:.4em}
h3{font-size:1.35em}
nav li{margin-block:.95rem}
nav ul{font-size:.89em;list-style:none;padding-left:0}
nav ul li{margin:.25rem 0}
.part{margin-top:2em;border-top:4px solid #19594f}
.part h2{font-size:clamp(1.95rem,5vw,2.65rem)}
.mobile{display:none}
@media screen and (max-width:550px){
  .wide{display:none}
  .mobile{display:block}
  .mobile table th:first-child{width:42%}
  .mobile table tr *:not(:first-child){text-align:center}
  .mobile table tr *{padding:.5rem .18rem}
  .mobile dl{display:grid;grid-template-columns:1fr 1fr;font: .87rem/1.4 system-ui; margin:.6em 0}
  .mobile dt,.mobile dd{margin:0;padding:.24rem .6rem;background:white;border-bottom:1px solid #cdd7d1}
  .mobile dt{color:#3b605b}
  .mobile :is(dt,dd):first-of-type{color:white;background:#174b46;font-weight:600}
  table.jumps th:first-child{width:14%}
  table.jumps th:nth-child(n+2):nth-child(-n+5){width:11%}
  table.jumps th:last-child{width:42%}
  table{table-layout:fixed}
  table.lists th,table.lists td{padding:.46rem .26rem;font-size:.75rem}
  table.lists td:first-child,table.lists th:first-child{width:16%}
  table.measure th:first-child{width:54%}
  table.journey th:first-child{width:16%}
  table.journey th:last-child{width:26%}
  table.statement th:first-child{width:48%}
  .table td,.table th{vertical-align:middle}
}
"""


def markup(text):
    doc = convert(text.replace('```sh\n', '```\n'), 'html5')
    doc = re.sub(r'<colgroup>.*?</colgroup>', '', doc, flags=re.S)

    def frame(m):
        caption = m[0].partition('</thead>')[0]
        columns = len(re.findall(r'<th[ >]',caption))
        kind = 'statement'
        if columns == 5:
            kind = 'lists'
        if columns == 6:
            kind = 'journey'
        if 'Groups' in caption:
            kind = 'measure'
        if 'Allowed combinations' in caption:
            kind = 'jumps'
        table = m[0].replace('<table>', '<table class="'+kind+'">')
        if 'Above at 4' in caption or 'Partner at source' in caption:
            head = re.findall(r'<th>([^<]+)</th>',caption)
            rows = re.findall(r'<tr[^>]*>(.*?)</tr>',m[0],re.S)[1:]
            cells = [re.findall(r'<td>([^<]+)</td>',row) for row in rows]
            assert len(cells)==4 and all(len(line)==len(head)==columns for line in cells)
            if kind=='lists':
                cols = list(zip(*cells,strict=True))
                mob = '<table><thead><tr><th>Line</th>'+''.join(f'<th>{v}</th>' for v in cols[0])
                mob += '</tr></thead><tbody>'
                for i,col in enumerate(cols[1:],1):
                    mob += '<tr><td>'+head[i]+'</td>'+''.join(f'<td>{v}</td>' for v in col)+'</tr>'
                mob += '</tbody></table>'
            else:
                mob = ''.join('<dl>'+''.join(f'<dt>{a}</dt><dd>{b}</dd>' for a,b in zip(
                    head,row,strict=True))+'</dl>' for row in cells)
            return '<div class="table wide">'+table+'</div><div class="mobile">'+mob+'</div>'
        return '<div class="table">'+table+'</div>'
    return re.sub(r'<table>.*?</table>',frame,doc,flags=re.S)


def build():
    title = PARTS[0][1]
    date = 'Checking claims about a receiver · 29 December 2026'
    files, plain, body, toc = [],[],[],[]
    paths = {f:'p'+str(i) for i,(f,_) in enumerate(PARTS,1)}

    def link(m):
        label, href = m.groups()
        if href in paths:
            return f'<a href="#{paths[href]}">{escape(label)}</a>'
        rel, sep, heading = href.partition('#')
        path = (HOME/rel).resolve()
        if not path.is_file():
            raise ValueError('missing source '+href)
        files.append((label, path.relative_to(ROOT).as_posix()+sep+heading))
        n = len(files)
        return f'<a href="#s{n}" id="r{n}">{escape(label)}<sup>{n}</sup></a>'

    lead = ''
    for i,(part,label) in enumerate(PARTS,1):
        text = (HOME/part).read_text(encoding='utf8')
        sections = re.split(r'^## (.+)\n',text,flags=re.M)
        assert len(sections)%2==1
        first = '\n\n'.join(p for p in sections[0].strip().split('\n\n')
                            if not p.startswith(('# ', '[', '29 December')))
        entries = list(zip(sections[1::2],sections[2::2],strict=True))
        idx = paths[part]
        intro = markup(LINK.sub(link,first))
        plain.append(('# '+label if i>1 else '')+'\n\n'+first)
        items = ''.join(f'<li><a href="#{idx}-{n}">{escape(name)}</a></li>'
                        for n,(name,_) in enumerate(entries,1))
        toc.append(f'<li><a href="#{idx}"><strong>{escape(label)}</strong></a><ul>{items}</ul></li>')
        if i==1:
            lead = intro
        else:
            body.append(f'<section class="part" id="{idx}"><h2>{escape(label)}</h2>{intro}</section>')
        for n,(name, text) in enumerate(entries,1):
            if i==1 and n==1:
                body.append('<div id="p1"></div>')
            body.append(f'<section id="{idx}-{n}"><h2>{escape(name)}</h2>'
                        +markup(LINK.sub(link,text.strip()))
                        +'<a class="back" href="#topics">Contents ↑</a></section>')
            plain.append('## '+name+'\n\n'+text.strip())
    sources = ''.join(f'<li id="s{n}"><a href="#r{n}">{escape(label)} ↩</a><code>{escape(path)}</code></li>'
                      for n,(label,path) in enumerate(files,1))
    more = '<p>The command guide is in <code>verifier/README.md</code>. Earlier reports are in the full research edition.</p>'
    doc = PAGE.format(title=escape(title),subtitle=escape(date),style=STYLE+EXTRA,
                      lead=lead,index=''.join(toc),body=''.join(body),more=more,files=sources)
    ids = re.findall(r' id="([^"]+)"',doc)
    assert len(ids)==len(set(ids)) and set(re.findall(r'href="#([^"]+)"',doc))<=set(ids)
    (HOME/'Read.html').write_text(doc,encoding='utf8')
    raw = LINK.sub(lambda m:m[1],'\n\n'.join(plain))
    tables = []
    def token(m):
        tables.append(text_table(m))
        return f'VERIFIERTABLE{len(tables)}END\n'
    raw = re.sub(r'(?:^\|.*\|\n)+',token,raw,flags=re.M)
    out = convert(raw,'plain')
    for n,table in enumerate(tables,1):
        out = out.replace(f'VERIFIERTABLE{n}END', table)
    assert 'VERIFIERTABLE' not in out
    refs = '\n'.join(label+'\n    '+path for label,path in files)
    (HOME/'Read.txt').write_text(title+'\n'+date+'\n\n'+out+'\nEvidence in the research edition\n\n'+refs+'\n')
    print(len(body),'sections and separators,',len(files),'source links')


if __name__=='__main__':
    build()
