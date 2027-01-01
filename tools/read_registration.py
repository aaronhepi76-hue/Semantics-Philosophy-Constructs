"""Offline publication of the registration argument and the investigator's reader."""
import argparse
from html import escape, unescape
import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

sys.path.insert(0, str(Path(__file__).resolve().parent))
from read_prior_observation import ROOT, STYLE, EXTRA, render, text_part

HOME = ROOT / 'reports/trace-revised'
TOOLS = ROOT / 'tools/ada_trace'
READER = ROOT / 'reports/ada-as-a-whole/Trace.html'
ITEMS = {
    HOME/'README.md': ('account', 'What the two answers concern'),
    ROOT/'papers/which-change-was-entered.md': ('act', 'What has to survive an interruption?'),
    ROOT/'papers/when-writing-changes-nothing.md': ('again', 'What if writing changes nothing?'),
    ROOT/'papers/when-the-next-reading-settles-it.md': ('later', 'Which delivery settles an earlier one?'),
    ROOT/'papers/can-two-blanks-be-equal.md': ('blanks', 'A correction about two unknowns'),
    ROOT/'papers/which-order-survives.md': ('orders', 'The argument for any number of steps'),
    ROOT/'agenda/what-the-missing-values-allow.md': ('plan', 'What could have refuted the claims?'),
    HOME/'replay.md': ('checks', 'How to repeat the checks'),
}
CSP = ("default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; "
       "frame-src 'self' about:; img-src data:; connect-src 'none'; base-uri 'none'; form-action 'none'")
CSS = """
#interactive{background:#fffefa;color:#0f3935;border:0;border-radius:10px;padding:0;
width:min(1200px,98vw);height:96dvh;max-width:100%;max-height:100dvh}
#interactive::backdrop{background:#0c2829aa}
#interactive[open]{display:flex;flex-direction:column}
#interactive iframe{border:0;width:100%;flex:1;min-height:0}
#interactive button{margin:3px 10px 3px auto;cursor:pointer;color:#11483e;
font:600 .92rem system-ui;border:0;background:#e6f2e9;border-radius:6px;padding:10px 15px}
a[data-example]{font-family:system-ui;font-size:.94em;font-weight:600}
a[data-example]::after{content:' →'}
#contents{padding:1em 1.2em}#contents summary{cursor:pointer;font-weight:650}
@media(max-width:580px){#interactive{border-radius:0;height:100dvh;width:100vw}}
"""
SCRIPT = """
'use strict';
entryIllustration(document.getElementById('entryFigure'));
messagesIllustration(document.getElementById('messageFigure'));
writeIllustration(document.getElementById('writeFigure'));
const pane=document.getElementById('interactive');
document.getElementById('leave').onclick=()=>pane.close();
let frame,active,ready=false;
function display(){
  frame.contentWindow.postMessage({kind:'case',to:active},'*');
}
for(const example of document.querySelectorAll('a[data-example]')){
  example.onclick=e=>{
    e.preventDefault();
    active=example.dataset.example;
    pane.showModal();
    if(!frame){
      frame=document.createElement('iframe');
      frame.title='The investigator’s reader';
      frame.setAttribute('sandbox','allow-scripts allow-downloads');
      frame.onload=()=>{ready=true;display()};
      frame.srcdoc=JSON.parse(document.getElementById('embedded').textContent);
      pane.append(frame);
    }else if(ready)display();
  };
}
"""


def embedded():
    # Same engine, controls and exports. A parent page can select a case.
    src = READER.read_text()
    before = "const dest=location.hash.slice(1);"
    after = "const dest=typeof arguments[0]==='string'?arguments[0]:location.hash.slice(1);"
    point = "window.addEventListener('hashchange',route);"
    assert src.count(before) == 1 and src.count(point) == 1
    frame = (TOOLS/'frame.js').read_text()
    frame = frame[frame.index("window.addEventListener('message'"):]
    src = src.replace(before, after).replace(point, point+'\n'+frame)
    return json.dumps(src, ensure_ascii=False).replace('<', r'\u003c').replace('>', r'\u003e')


def build():
    plain, toc, bodies = [], [], []
    refs = {}
    for n, (src, (key, label)) in enumerate(ITEMS.items(), 1):
        md = re.sub(r'^1 January 2027 · .*\n', '', src.read_text(), flags=re.M)
        title = md.splitlines()[0][2:]
        md = md.split('\n', 1)[1].strip()+'\n'
        plain.append(f'{n:02}    {title.upper()}\n\n' +
                     text_part(re.sub(r'\[([^\]\n]+)\]\(([^)]+)\)', r'\1', re.sub(
                         r'^\[[^\]\n]+\]\([^\n]+?\)\s*$', '', md, flags=re.M)), key))
        frag = render(md, 'html5', key)

        def jump(m):
            target = urlsplit(unescape(m[1]))
            assert not target.scheme and not target.netloc
            path = (src.parent/unquote(target.path)).resolve() if target.path else src
            name = path.relative_to(ROOT).as_posix()
            assert path.is_file() and not path.is_symlink(), name
            if path == READER:
                route = target.fragment
                assert route in ('occasion', 'messages', 'starts', 'copies', 'pairs', 'blanks', 'writes')
                return '<a href="#interactive-guide" data-example="'+route+'"'
            if path in ITEMS:
                dest = ITEMS[path][0]+('-'+unquote(target.fragment) if target.fragment else '')
            else:
                assert name.startswith(('reports/', 'papers/', 'experiments/', 'agenda/', 'tools/ada_trace/'))
                assert path.suffix in {'.md', '.py', '.js', '.json', '.csv'}
                if name not in refs:
                    refs[name] = ('src-'+str(len(refs)+1), path.read_text())
                dest = refs[name][0]
            return '<a href="#'+escape(dest, quote=True)+'"'

        frag = re.sub(r'<a href="([^"]+)"', jump, frag)
        frag = re.sub(r'<table[^>]*>', '<div class="table" tabindex="0" role="region" aria-label="Comparison"><table>',frag)
        frag = re.sub(r'<colgroup>.*?</colgroup>', '', frag, flags=re.S).replace('</table>', '</table></div>')
        toc.append(f'<li><a href="#{key}">{escape(label)}</a></li>')
        head = f'<p class="series">Fable Inquiry <span> / </span> {n:02} of {len(ITEMS):02}</p><h1>{escape(title)}</h1>'
        if key == 'account':
            head += '<p class="date">1 January 2027 · Memory and observation</p>'
            frag = frag.replace('<h2 ', '<nav id="contents"><details><summary>Contents and proofs</summary><ol>CHAPTERS</ol><a href="#sources">Project sources</a></details></nav><h2 ', 1)
            for mode, dest in [('occasion', 'entryFigure'), ('messages', 'messageFigure'), ('writes', 'writeFigure')]:
                anchor = r'(<p><a href="#interactive-guide" data-example="'+mode+r'">[^<]+</a></p>)'
                frag, hits = re.subn(anchor, '<div id="'+dest+'"></div>\n'+r'\1',frag)
                assert hits == 1
            head += '<noscript>The argument and tables are available here. For the interactive comparisons open the file in a browser with JavaScript enabled.</noscript>'
        bodies.append(f'<section id="{key}">{head}{frag}<a class="back" href="#contents">Contents ↑</a></section>')
    catalog, items = [], []
    for name, (anchor, raw) in sorted(refs.items()):
        catalog.append(f'<li><a href="#{anchor}">{escape(name)}</a></li>')
        items.append(f'<article id="{anchor}" class="src"><h3>{escape(name)}</h3>'
                     '<p class="date">Archived source · Use Back to return to your place.</p>'
                     '<pre tabindex="0">'+escape(raw)+'</pre><a href="#sources">Source index ↑</a></article>')
    scripts = '\n'.join((TOOLS/name).read_text() for name in ('occasion.js','reader-occasion.js'))+SCRIPT
    assert '</script' not in scripts
    page = ('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            '<meta http-equiv="Content-Security-Policy" content="'+CSP+'">'
            '<title>Did she register the change? · Fable</title><style>'
            +STYLE+EXTRA+CSS+(TOOLS/'occasion.css').read_text()+'</style></head><body><main>'
            +''.join(bodies).replace('CHAPTERS',''.join(toc))
            +'<section id="sources"><h1>Project sources</h1><p id="interactive-guide">To try a comparison, open this file in a browser with scripts enabled. The reader works offline.</p><ol>'
            +''.join(catalog)+'</ol><a class="back" href="#contents">Contents ↑</a></section>'
            +''.join(items)+'</main><dialog id="interactive" aria-label="Fable reader"><button id="leave">Back to the paper ×</button></dialog>'
            +'<script type="application/json" id="embedded">'+embedded()+'</script><script>'+scripts+'</script></body></html>\n')
    markup = page.split('<script')[0]
    ids = re.findall(r' id="([^"]+)"',markup)
    links = set(re.findall(r'href="#([^"]+)"',markup))
    assert len(set(ids)) == len(ids)
    assert links <= set(ids),links-set(ids)
    assert not re.search(r'<[^>]*\ssrc\s*=',markup,re.I)
    text = 'Computational Semantics and Fable Inquiry\n1 January 2027 · Memory and observation\n\n'
    text += '\n'.join(f'{n:02}    {label}' for n,(_,label) in enumerate(ITEMS.values(),1))
    text += '\n\n\n'+'\n\n'.join(plain)+'\n\nLocal project sources\n\n'+'\n'.join(sorted(refs))+'\n'
    return {HOME/'Read.html': page, HOME/'Read.txt': text}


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
