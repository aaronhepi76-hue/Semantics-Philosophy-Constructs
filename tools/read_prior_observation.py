"""Build the offline memory inquiry with Pandoc. Never replay a study."""
import argparse
from html import escape, unescape
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import unquote, urlsplit

sys.path.insert(0, str(Path(__file__).resolve().parent))
from read_perception import ROOT, STYLE, text_table

HOME = ROOT / 'reports/memory-as-environment'
PARTS = {
    HOME / 'README.md': ('account', 'Can Ada observe an earlier observation of her own?'),
    HOME / 'records.md': ('record', 'What the earlier machines did'),
    ROOT / 'papers/agreement-without-the-readings.md': ('agreement', 'Agreement without the readings'),
    ROOT / 'papers/one-registration-or-two.md': ('shared', 'One registration or two?'),
    ROOT / 'papers/reading-a-surviving-effect.md': ('proof', 'Seven deductions about access'),
    ROOT / 'agenda/memory-as-environment.md': ('question', 'How the question changed'),
}
EXTRA = """
html{overflow-wrap:anywhere;scroll-padding-top:1.4rem}
section{margin-top:3.1rem;padding-top:1.85rem;border-top:3px solid #19594f}
section:first-child{margin-top:.45rem}
h2{margin-top:1.8em}h1{font-size:clamp(2.15rem,6.1vw,3.6rem)}
h2:target,h3:target{border-left:4px solid #b66b35;padding-left:.5em}
nav ol{margin:.5em 0}.back{display:block;margin-top:1.6rem}
pre{white-space:pre-wrap;overflow-wrap:anywhere;background:#eaf1ea;padding:1rem;
font: .9rem/1.5 monospace;border-radius:3px}
code{display:inline;font-size:.88em}pre code{font:inherit;color:inherit}
p.series{margin-top:0}strong{font-weight:bold}
a:focus-visible,summary:focus-visible,.table:focus-visible{outline:2px solid #9a3d22;outline-offset:3px}
.table{margin:1.4rem 0}
.src{display:none}.src:target{display:block}
#sources li{margin:.52rem 0;font-size:.88rem}
.src pre{max-height:72vh;overflow:auto;background:#fff;border:1px solid #cbdad0;font-size:.81rem}
@media(max-width:500px){.table table{font-size:.8rem}h2{font-size:1.68rem}.table:has(th:nth-child(5)) table{min-width:31rem}}
@media print{section+section{break-before:page}.src:target,.back,nav{display:none}pre{white-space:pre-wrap}.table{overflow:visible}}
"""


def render(source, target, prefix):
    args = ['pandoc', '-f', 'markdown+gfm_auto_identifiers-raw_html-raw_tex',
            '-t', target, '--id-prefix=' + prefix + '-', '--columns=92',
            '--no-highlight', '--wrap=none' if target == 'html5' else '--wrap=auto']
    result = subprocess.run(args, input=source, capture_output=True, check=True,
                            text=True, encoding='utf-8')
    if result.stderr.strip():
        raise ValueError(result.stderr[:400])
    return result.stdout


def text_part(source, prefix):
    tables = []
    def put(match):
        tables.append(text_table(match))
        return f'OBSTABLE{len(tables)}END\n'
    marked = re.sub(r'(?:^\|.*\|\n)+', put, source, flags=re.M)
    plain = render(marked, 'plain', prefix)
    for n, table in enumerate(tables, 1):
        plain = plain.replace(f'OBSTABLE{n}END', table)
    assert 'OBSTABLE' not in plain
    return plain


def book():
    bodies, plain, refs, sources, toc = [], [], [], {}, []
    for order, (file, (key, label)) in enumerate(PARTS.items(), 1):
        md = file.read_text(encoding='utf-8')
        md = re.sub(r'^(?:31 December 2026|\[Offline reader\]).*\n', '', md, flags=re.M)
        plain.append('\n\n' + str(order) + ' / ' + md.splitlines()[0][2:].upper() + '\n\n'
                     + text_part(md.split('\n', 1)[1], key))
        frag = render(md, 'html5', key)

        def address(match):
            link = urlsplit(unescape(match[1]))
            assert not link.scheme and not link.netloc
            path = (file.parent / unquote(link.path)).resolve() if link.path else file
            name = path.relative_to(ROOT).as_posix()
            assert path.is_file() and not path.is_symlink(), name
            anchor = unquote(link.fragment)
            if path in PARTS:
                dest = PARTS[path][0] + ('-' + anchor if anchor else '')
                return '<a href="#' + escape(dest, quote=True) + '"'
            assert name.startswith(('reports/', 'agenda/', 'papers/', 'experiments/', 'sources/'))
            assert path.suffix in {'.py', '.md', '.json', '.txt', '.csv'}
            refs.append(name + ('#' + anchor if anchor else ''))
            if name not in sources:
                sources[name] = ('ref-' + str(len(sources) + 1), path.read_text(encoding='utf-8'))
            return '<a href="#' + sources[name][0] + '" title="' + escape(refs[-1], quote=True) + '"'

        frag = re.sub(r'<a href="([^"]+)"', address, frag)
        frag = re.sub(r'<table[^>]*>', '<div class="table" tabindex="0" role="region" aria-label="Comparison"><table>', frag)
        frag = re.sub(r'<colgroup>.*?</colgroup>', '', frag, flags=re.S)
        frag = frag.replace('</table>', '</table></div>')
        links = ''.join(f'<li><a href="#{anchor}">{name}</a></li>'
                        for anchor, name in re.findall(r'<h2 id="([^"]+)">(.+?)</h2>', frag))
        toc.append(f'<li><a href="#{key}">{escape(label)}</a></li>')
        left = f'<p class="series">Fable Inquiry <span> / </span> {order:02} of {len(PARTS):02}</p>'
        if order == 1:
            frag = frag.replace('</h1>', '</h1><p class="date">31 December 2026 · Theory and archival evidence</p><div class="lead">', 1)
            frag = frag.replace('<h2 ', '</div><nav id="contents" aria-label="Chapters"><h2>Read the argument</h2>'
                                '<ol>CHAPTERS_HERE</ol><a href="#sources">Original source files</a></nav><h2 ', 1)
        else:
            frag = frag.replace('</h1>', '</h1><details><summary>In this section</summary><ul>' + links + '</ul></details>', 1)
        bodies.append(f'<section id="{key}">{left}{frag}<a class="back" href="#contents">Contents ↑</a></section>')

    index, shelf = [], []
    for name, (anchor, raw) in sorted(sources.items()):
        index.append(f'<li><a href="#{anchor}">{escape(name)}</a></li>')
        shelf.append(f'<article id="{anchor}" class="src"><h3>{escape(name)}</h3>'
                     '<p class="date">Original file · Back in your browser returns to the passage you were reading.</p>'
                     '<pre tabindex="0">' + escape(raw) + '</pre><a href="#sources">Source index ↑</a></article>')
    title = PARTS[HOME / 'README.md'][1]
    page = ('<!doctype html><html lang="en"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{escape(title)}</title><style>{STYLE + EXTRA}</style></head><body><main>'
            + ''.join(bodies).replace('CHAPTERS_HERE', ''.join(toc))
            + '<section id="sources"><h1>Public sources</h1><p>Open a file to read the archived text. '
              'The manuscript is identified in the source guide. Its contents are separate.</p><ol>'
            + ''.join(index) + '</ol><a class="back" href="#contents">Contents ↑</a></section>'
            + ''.join(shelf) + '</main></body></html>\n')
    ids = re.findall(r' id="([^"]+)"', page)
    dest = set(re.findall(r'href="#([^"]+)"', page))
    assert len(ids) == len(set(ids))
    assert dest <= set(ids), dest - set(ids)
    assert not re.search(r'<script\b|<[^>]*\ssrc\s*=|href="(?!#)', page, re.I)
    txt = ('Computational Semantics and Fable Inquiry\n31 December 2026 · Theory and archival evidence\n'
           + ''.join(plain) + '\n\nSources in the research edition\n\n' + '\n'.join(sorted(set(refs))) + '\n')
    return {HOME / 'Read.html': page, HOME / 'Read.txt': txt}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    opt = parser.parse_args()
    for path, text in book().items():
        if opt.check:
            if path.read_bytes() != text.encode('utf-8'):
                raise SystemExit('Review the edition at ' + str(path))
        else:
            path.write_bytes(text.encode('utf-8'))
        print(path.name, len(text.encode('utf-8')), 'bytes')


if __name__ == '__main__':
    main()
