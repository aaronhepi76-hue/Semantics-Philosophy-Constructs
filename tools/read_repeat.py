"""Build the paper edition from the cited sources. No study runs here."""
import argparse
from html import escape, unescape
import gzip
import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

sys.path.insert(0, str(Path(__file__).resolve().parent))
from read_prior_observation import ROOT, STYLE, EXTRA, render, text_part

HOME = ROOT/'reports/using-a-repeat'
ITEMS = {
    HOME/'README.md': ('account', 'What did Ada register the first time?'),
    HOME/'records.md': ('records', 'The earlier machines and the records'),
    ROOT/'papers/remembering-a-mistake.md': ('mistake', 'Can Ada remember a mistaken comparison?'),
    ROOT/'papers/observing-moving-memory.md': ('moving', 'Observing a memory while its parts move'),
    ROOT/'papers/acting-on-a-repeat.md': ('repeat', 'Using a repeat and remembering the use'),
    ROOT/'papers/which-repetitions-count.md': ('ages', 'Which earlier contacts count?'),
    ROOT/'papers/a-copy-or-a-repeat.md': ('copies', 'Did the source make another setting?'),
    ROOT/'agenda/using-a-repeat.md': ('question', 'What would count against the claims?'),
    ROOT/'agenda/moving-memory.md': ('scope', 'How could moving the memory defeat the result?'),
}
CSP = "default-src 'none'; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'"
CSS = """
nav{padding:.9rem 1.05rem}
.src .line:before{content:attr(data-n);color:#59716d;padding-right:.9em;
 display:inline-block;min-width:3.6em;text-align:right;user-select:none}
summary{cursor:pointer;font-weight:650;font-family:system-ui}
.plate{margin:1.6rem 0;padding:1.1rem 1.2rem;border:1px solid #bccfc9;border-radius:.5rem;
 font:1rem/1.5 system-ui;background:#fffefa;color:#123e37}
.plate legend{font-weight:650;font-size:1rem;padding:0 .6em}
fieldset.plate{min-width:0}
.plate .who{font-weight:650;letter-spacing:-.015em}
.plate label{margin-right:.65em;display:inline-block;padding:.55em .6em;cursor:pointer;border-radius:.3em}
.plate input{width:1rem;height:1rem;vertical-align:-.1em;accent-color:#155f50;margin:0 .25em 0 0}
.plate input:checked+label{background:#dceee5}
.plate input:focus-visible+label{outline:2px solid #974328}
#two:checked~.three,#three:checked~.two{display:none}
.plate p:last-child{margin-bottom:0}
.gates{display:grid;gap:.35rem;margin:1rem 0;grid-template-columns:1.65fr repeat(2,1fr);
 align-items:stretch;line-height:1.28;font-size:.9rem}
.three .gates{grid-template-columns:1.65fr repeat(3,1fr)}
.gates span{display:flex;align-items:center;justify-content:center;padding:.6rem .25rem;border-radius:.2rem}
.gates .who{justify-content:flex-start;padding-left:0}
.yes{background:#dbece0;color:#154e39;font-weight:620}
.no{background:#fae7df;color:#86391f;font-weight:620}
.three .gates span:nth-child(4n){outline:2px solid #a35230;outline-offset:-2px}
.plate details{margin-top:.8em}
.plate summary{font-size:.97em}
.plate .trail{border-left:3px solid #17645a;margin-top:.8em;padding-left:.9em}
.plate .trail p{margin:.45em 0}
@media(max-width:500px){.plate{padding:.85rem .72rem;font-size:.94rem}
 .gates{font-size:.77rem}.plate label{margin-right:0;font-size:.9rem}.plate legend{font-size:.92rem}
 .table td,.table th{padding:.52rem .44rem}}
@media print{.plate{display:none}}
"""


def comparison():
    first, second = ['Pass','Stop','Stop'], ['Pass','Stop','Pass']

    def panel(n):
        vals = ['Returns']+[str(i) for i in range(n)]+['0 · Same']+first[:n]+['1 · Different']+second[:n]
        cells = ''.join('<span class="'+({'Pass':'yes','Stop':'no'}.get(value,
                        'who' if i%(n+1)==0 else ''))+'">'+value+'</span>' for i,value in enumerate(vals))
        msg = ('Every possible return has the same effect in the two histories. One preparation can serve them both.'
               if n == 2 else 'Only the return of 2 separates these histories. The part must be ready for it before it knows what will return.')
        return '<div class="'+('two' if n==2 else 'three')+'"><div class="gates">'+cells+'</div><p>'+msg+'</p></div>'

    return ('<fieldset class="plate"><legend>Which values could return?</legend>'
            '<input type="radio" id="two" name="size" checked><label for="two">0 and 1</label>'
            '<input type="radio" id="three" name="size"><label for="three">0, 1 and 2</label>'
            +panel(2)+panel(3)+'</fieldset>')


MOVES = """
<aside class="plate">
<div class="who">Follow a single opening as it moves once</div>
<p>Use the first available place in the order A, B, C. At first only A is open.</p>
<div class="trail">
<p>1 &nbsp; A is open. Skip A next.</p>
<p>Now the opening moves from A to B.</p>
<p>2 &nbsp; B is open. Release A. Skip B.</p>
</div>
<details><summary>Which place becomes available next?</summary>
<div class="trail"><p>3 &nbsp; A is closed. Skip B and A.</p>
<p>4 &nbsp; C is closed. Release A. Skip B and C.</p>
<p>5 &nbsp; A is closed. This is the third closure.</p></div>
<p>The counter now gives Same. The proof also shows what a different rule could already deduce at step four here, and a case that really requires all five.</p>
</details></aside>
"""


def archived(path):
    """Expose the primary examples used and name any extract explicitly."""
    if (path.parent == ROOT/'experiments/late-reading/evidence/records'
            and path.name in {'outside.csv','signals.csv','prepared.csv'}):
        lines = path.read_text(encoding='utf-8').splitlines(keepends=True)
        selected = [line for line in lines[1:] if line.startswith('0589,')]
        assert len(selected) == (3 if path.name == 'prepared.csv' else 1)
        return 'Extract · Header and all entries for 0589', lines[0] + ''.join(selected)
    if path.name == 'probes.jsonl.gz':
        with gzip.open(path, 'rt', encoding='utf-8') as f:
            return 'Extract · First two lines, decompressed', f.readline()+f.readline()
    if path.name == 'three.json':
        data = json.loads(path.read_text())
        modes = {k:data['examples']['++'][k] for k in ('normal', 'no_delivery', 'no_gate')}
        small = {'examples':{'++':modes}, 'edits':data['edits'][:2]}
        return 'Extract · Three conditions for ++ and the first two edits', json.dumps(small, indent=2)
    if path.name == 'use.json':
        data = json.loads(path.read_text())
        return 'Extract · short.examples.A', json.dumps(data['short']['examples']['A'], indent=2)
    return 'Source file', path.read_text()


def build_edition(folder, chapters, heading, styles, figures):
    """Compile a January 1 edition. All cross-references and figures stay offline."""
    plain, toc, bodies = [], [], []
    refs = {}
    for n, (src, (key, label)) in enumerate(chapters.items(), 1):
        md = re.sub(r'^(?:1 January 2027 · |\[Offline edition\]).*\n', '', src.read_text(), flags=re.M)
        title = md.splitlines()[0][2:]
        md = md.split('\n', 1)[1].strip()+'\n'
        clean = re.sub(r'^\[[^\]\n]+\]\([^\n]+?\)\s*$', '', md, flags=re.M)
        plain.append(f'{n:02}    {title.upper()}\n\n'+text_part(
            re.sub(r'\[([^\]\n]+)\]\(([^)]+)\)', r'\1', clean),key))
        for link, name, start, stop in re.findall(
                r'\]\(([^()]+\.py)\) \(([^(),]+), lines (\d+)–(\d+)\)', md):
            file = src.parent/link
            assert file.name == name and 1 <= int(start) <= int(stop) <= len(file.read_text().splitlines())
        frag = render(md, 'html5', key)

        def jump(m):
            target = urlsplit(unescape(m[1]))
            assert not target.scheme and not target.netloc
            path = (src.parent/unquote(target.path)).resolve() if target.path else src
            name = path.relative_to(ROOT).as_posix()
            assert path.is_file() and not path.is_symlink(), name
            if not target.path and target.fragment:
                # Pandoc has already prefixed a same-chapter fragment.
                dest = unquote(target.fragment)
            elif path in chapters:
                dest = chapters[path][0]+('-'+unquote(target.fragment) if target.fragment else '')
            else:
                assert name.startswith(('reports/', 'papers/', 'experiments/', 'agenda/'))
                assert path.suffix in {'.md', '.py', '.txt', '.json', '.csv', '.gz'}
                if name not in refs:
                    refs[name] = ('src-'+str(len(refs)+1), *archived(path))
                dest = refs[name][0]
            return '<a href="#'+escape(dest, quote=True)+'"'

        frag = re.sub(r'<a href="([^"]+)"', jump, frag)
        frag = re.sub(r'<table[^>]*>', '<div class="table" tabindex="0" role="region" aria-label="Comparison"><table>',frag)
        frag = re.sub(r'<colgroup>.*?</colgroup>', '', frag, flags=re.S).replace('</table>', '</table></div>')
        toc.append(f'<li><a href="#{key}">{escape(label)}</a></li>')
        head = f'<p class="series">Fable Inquiry <span> / </span> {n:02} of {len(chapters):02}</p><h1>{escape(title)}</h1>'
        if key == 'account':
            head += '<p class="date">1 January 2027 · Memory and observation</p>'
            frag = frag.replace('<h2 ', '<nav id="contents"><details><summary>Contents and proofs</summary><ol>CHAPTERS</ol><a href="#sources">Project sources</a></details></nav><h2 ', 1)
        inserts = figures if isinstance(figures, dict) else {'account': figures}
        for lead, figure in inserts.get(key, ()):
            assert frag.count(lead) == 1, (key, lead)
            frag = frag.replace(lead,figure+lead)
        bodies.append(f'<section id="{key}">{head}{frag}<a class="back" href="#contents">Contents ↑</a></section>')
    catalog, items = [], []
    for name, (anchor, note, raw) in sorted(refs.items()):
        catalog.append(f'<li><a href="#{anchor}">{escape(name)}</a></li>')
        content = escape(raw)
        if name.endswith('.py'):
            content = ''.join(f'<span class="line" data-n="{n}">{escape(line)}</span>'
                              for n, line in enumerate(raw.splitlines(keepends=True), 1))
        items.append(f'<article id="{anchor}" class="src"><h3>{escape(name)}</h3>'
                     '<p class="date">'+escape(note)+' · Use Back to return to your place.</p>'
                     '<pre tabindex="0">'+content+'</pre><a href="#sources">Source index ↑</a></article>')
    page = ('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            '<meta http-equiv="Content-Security-Policy" content="'+CSP+'">'
            f'<title>{escape(heading)} · Fable</title><style>'
            +STYLE+EXTRA+styles+'</style></head><body><main>'
            +''.join(bodies).replace('CHAPTERS',''.join(toc))
            +'<section id="sources"><h1>Project sources</h1><p>Open any source here. Extracts identify their selection. The reports and proofs above link directly to these local copies.</p><ol>'
            +''.join(catalog)+'</ol><a class="back" href="#contents">Contents ↑</a></section>'
            +''.join(items)+'</main></body></html>\n')
    ids = re.findall(r' id="([^"]+)"',page)
    links = set(re.findall(r'href="#([^"]+)"',page))
    assert len(set(ids)) == len(ids)
    assert links <= set(ids),links-set(ids)
    assert not re.search(r'<[^>]*\ssrc\s*=',page,re.I)
    assert '<script' not in page
    text = 'Computational Semantics and Fable Inquiry\n1 January 2027 · Memory and observation\n\n'
    text += '\n'.join(f'{n:02}    {label}' for n,(_,label) in enumerate(chapters.values(),1))
    text += '\n\n\n'+'\n\n'.join(plain)+'\n\nLocal project sources\n\n'+'\n'.join(sorted(refs))+'\n'
    return {folder/'Read.html': page, folder/'Read.txt': text}


def build():
    figures = [('<p>The two histories can no longer', comparison()),
               ('<p>Could any order have done this?', MOVES)]
    return build_edition(HOME, ITEMS, 'What did Ada register the first time?', CSS, figures)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true')
    args = parser.parse_args()
    for file, data in build().items():
        if args.check:
            assert file.read_bytes() == data.encode('utf-8'), 'Review '+str(file)
        else:
            file.write_bytes(data.encode('utf-8'))
        print(file.name,len(data.encode('utf-8')),'bytes')
