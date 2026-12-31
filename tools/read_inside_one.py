"""Render the branch argument and its fixed worked examples. No model execution."""
import argparse
from html import escape, unescape
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit
sys.path.insert(0,str(Path(__file__).resolve().parent))
from read_prior_observation import ROOT, STYLE, EXTRA, render, text_part

HOME=ROOT/'reports/inside-one'
ITEMS={
    HOME/'README.md': ('start','The argument in brief'),
    HOME/'cells.md': ('cells','The neuroscience'),
    ROOT/'papers/when-the-return-stops.md': ('return','Two ways of reading'),
    ROOT/'papers/did-we-fire-together.md': ('meeting','Did we fire together?'),
    ROOT/'papers/which-members-returned.md': ('overlap','Which members returned?'),
    ROOT/'papers/which-result-reached-the-site.md': ('route','Which route was used?'),
    ROOT/'agenda/which-part-supplied-it.md': ('agenda','The question and its critics'),
}


def build():
    plain=[]
    toc=[]
    refs={}
    remote=[]
    bodies=[]
    for n,(src,(key,label)) in enumerate(ITEMS.items(),1):
        md=src.read_text()
        md=re.sub(r'^31 December 2026 · .*\n','',md,flags=re.M)
        title=md.splitlines()[0][2:]
        md=md.split('\n',1)[1].strip()+'\n'
        plain.append(f'{n:02}    {title.upper()}\n\n'+text_part(re.sub(
            r'\[([^\]\n]+)\]\(([^)]+)\)',lambda m:m[1]+(' <'+m[2]+'>' if m[2].startswith('https:') else ''),md),key))
        frag=render(md,'html5',key)
        def jump(m):
            addr=unescape(m[1])
            link=urlsplit(addr)
            if link.scheme:
                assert link.scheme=='https' and link.netloc in ('pmc.ncbi.nlm.nih.gov','pubmed.ncbi.nlm.nih.gov','doi.org')
                remote.append(addr)
                return m[0]+' target="_blank" rel="noopener noreferrer"'
            path=(src.parent/unquote(link.path)).resolve() if link.path else src
            name=path.relative_to(ROOT).as_posix()
            assert path.is_file() and not path.is_symlink(),name
            if path in ITEMS:
                dest=ITEMS[path][0]+('-'+unquote(link.fragment) if link.fragment else '')
            else:
                assert name.startswith(('reports/','papers/','experiments/','agenda/')) and path.suffix in {'.md','.py'}
                if name not in refs:
                    refs[name]=('src-'+str(len(refs)+1),path.read_text())
                dest=refs[name][0]
            return '<a href="#'+escape(dest,quote=True)+'"'
        frag=re.sub(r'<a href="([^"]+)"',jump,frag)
        frag=re.sub(r'<table[^>]*>', '<div class="table" tabindex="0" role="region" aria-label="Comparison"><table>',frag)
        frag=re.sub(r'<colgroup>.*?</colgroup>','',frag,flags=re.S).replace('</table>','</table></div>')
        subs=''.join(f'<li><a href="#{a}">{t}</a></li>' for a,t in re.findall(r'<h2 id="([^"]+)">(.+?)</h2>',frag))
        toc.append(f'<li><a href="#{key}">{escape(label)}</a></li>')
        head=f'<p class="series">Fable Inquiry <span> / </span> {n:02} of {len(ITEMS):02}</p><h1>{escape(title)}</h1>'
        if key=='start':
            head+='<p class="date">31 December 2026 · A deduction from the existing field rule</p>'
            frag=frag.replace('<h2 ', '<nav id="contents"><ol>CHAPTERS</ol><a href="#sources">Read the project sources</a></nav><h2 ',1)
            needle='<h3 id="start-how-strong-is-this-result">'
            assert needle in frag
            frag=frag.replace(needle,(HOME/'figure.html').read_text()+needle)
        else:
            head+=f'<details><summary>In this chapter</summary><ul>{subs}</ul></details>'
        bodies.append(f'<section id="{key}">{head}{frag}<a class="back" href="#contents">Contents ↑</a></section>')
    catalog,items=[],[]
    for name,(anchor,raw) in sorted(refs.items()):
        catalog.append(f'<li><a href="#{anchor}">{escape(name)}</a></li>')
        items.append(f'<article id="{anchor}" class="src"><h3>{escape(name)}</h3>'
                     '<p class="date">Archived source · Use Back to return to your place.</p>'
                     '<pre tabindex="0">'+escape(raw)+'</pre><a href="#sources">Source index ↑</a></article>')
    page=('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
          '<title>What can one part of Ada remember about another?</title><style>'+STYLE+EXTRA+(HOME/'figure.css').read_text()+'</style></head><body><main>'
          +''.join(bodies).replace('CHAPTERS',''.join(toc))
          +'<section id="sources"><h1>Project sources</h1><p>These texts are included. Published papers linked in the neuroscience chapter open online.</p><ol>'
          +''.join(catalog)+'</ol><a class="back" href="#contents">Contents ↑</a></section>'
          +''.join(items)+'</main></body></html>\n')
    ids=re.findall(r' id="([^"]+)"',page)
    links=set(re.findall(r'href="#([^"]+)"',page))
    assert len(set(ids))==len(ids)
    assert links<=set(ids),links-set(ids)
    assert not re.search(r'<script\b|<[^>]*\ssrc\s*=',page,re.I)
    text='Computational Semantics and Fable Inquiry\n31 December 2026 · Theory and literature\n\n'
    text+='\n'.join(f'{n:02}    {label}' for n,(_,label) in enumerate(ITEMS.values(),1))
    text+='\n\n\n'+'\n\n'.join(plain)+'\n\nLocal project sources\n\n'+'\n'.join(sorted(refs))+'\n'
    assert all(url in text for url in remote)
    return {HOME/'Read.html':page,HOME/'Read.txt':text}


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--check',action='store_true')
    args=p.parse_args()
    for file,data in build().items():
        if args.check:
            assert file.read_bytes()==data.encode('utf-8'),'Review '+str(file)
        else:
            file.write_bytes(data.encode('utf-8'))
        print(file.name,len(data.encode('utf-8')),'bytes')
