"""The illustrated account, the source shelf and Trace, all in a single file."""
import argparse
from hashlib import sha256
import html
import json
from pathlib import Path
import re
import subprocess
from urllib.parse import unquote, urlsplit

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
REPORT='reports/ada-as-a-whole/'
READER=REPORT+'Trace.html'
DEST=ROOT/REPORT/'Read.html'
CHAPTERS=[
    ('account','The account',REPORT+'README.md'),
    ('practice','Building Trace',REPORT+'building-the-tool.md'),
    ('screen','One outlet for a screen','papers/one-outlet-for-a-whole-screen.md'),
    ('first','One chance to tell','papers/one-chance-to-tell.md'),
    ('rhythm','What a rhythm requires','papers/what-a-rhythm-requires.md'),
    ('before','Before a value exists','papers/which-reading-can-wait.md'),
    ('preserve','Keep the use or the instruction?','papers/keeping-the-use.md'),
    ('oneprocess','Can the two records coexist?','papers/one-process-two-records.md'),
    ('orders','How the order matters','papers/when-the-records-arrive.md'),
    ('regroup','Why split a working group?','papers/why-split-a-group.md'),
    ('change','Can the parts change separately?','papers/through-a-change.md'),
    ('replies','Which reply is free to change?','papers/which-reply-changes.md'),
    ('guide','Using the reader','tools/ada_trace/README.md')]
ROUTES={file:key for key,label,file in CHAPTERS}
LABELS=['1   The partnership','2   A single Ada','3   How a connection works','4   A difference in use',
        '5   A joint act','6   Kinds of emergence','7   A single opportunity',
        '8   Sensing, observing, perceiving','9   What the present leaves out',
        '10   The later explainer','11   How to challenge this']

def file(path):
    assert not Path(path).is_absolute() and (ROOT/path).resolve().is_relative_to(ROOT)
    return (ROOT/path).read_text(encoding='utf-8')

def local(name):
    return (HERE/name).read_text(encoding='utf-8')

def passage(source,prefix,docs):
    text=file(source)
    cmd=['pandoc','-f','markdown+tex_math_single_backslash-raw_html-raw_tex',
         '-t','html5','--wrap=none','--mathml','--no-highlight','--id-prefix='+prefix+'-']
    result=subprocess.run(cmd,input=text,text=True,capture_output=True,encoding='utf-8',check=True)
    if result.stderr.strip():
        raise ValueError(source+' '+result.stderr[:600])
    article=result.stdout
    def link(m):
        target=urlsplit(html.unescape(m.group(1)))
        if target.scheme:
            assert target.scheme=='https'
            return '<a rel="noreferrer" href="'+m.group(1)+'"'
        anchor=unquote(target.fragment)
        if not target.path:return m.group(0)
        path=(ROOT/source).parent/unquote(target.path)
        path=path.resolve()
        assert path.is_file(),str(path)
        name=path.relative_to(ROOT).as_posix()
        if name==REPORT+'Read.html':
            return '<a href="#account"'
        if name==READER:
            return '<a class="experiment" href="#trace-'+(anchor or 'partners')+'"'
        if name in ROUTES and not anchor:
            return '<a class="within" href="#'+ROUTES[name]+'"'
        if name=='memory/studies.md':
            return '<a href="#search"'
        if name.startswith('memory/'):
            assert name=='memory/clarifications.md',name
        if path.suffix not in ('.html','.pdf'):
            docs.add(name)
        return '<a class="doc" href="#file" data-doc="'+html.escape(name,quote=True)+'" data-ptr="'+html.escape(anchor,quote=True)+'"'
    article=re.sub(r'<a href="([^"]+)"',link,article)
    article=re.sub(r'<table[^>]*>',r'<div class="overflow" tabindex="0">\g<0>',article).replace('</table>','</table></div>')
    article=re.sub(r'<colgroup>.*?</colgroup>','',article,flags=re.S)
    article=re.sub(r'<math display="block".*?</math>',r'<div class="formula" tabindex="0">\g<0></div>',article,flags=re.S)
    article=re.sub(r'(<h1 [^>]+>.*?</h1>\s*)<p>',r'\1<p class="byline">',article,1,flags=re.S)
    # This expression is adjacent to the recorded two-row table.
    if prefix=='account':
        where=article.index('</table></div>')+len('</table></div>')
        article=article[:where]+'\n'+local('figure.html')+article[where:]
    return article

def literal(data):
    text=json.dumps(data,ensure_ascii=False,separators=(',',':'))
    for ch in '<>&\u2028\u2029':
        text=text.replace(ch,'\\u%04x'%ord(ch))
    return text

def shelf(docs,data):
    # Public reports, papers and short experiment guides, plus every
    # primary file used by Trace. No notebook, local scratch or reviewer logs.
    docs.update(data['sources'])
    for pattern in ['reports/**/*.md','papers/*.md','experiments/*/README.md',
                    'agenda/ada-as-a-whole/*.md','glossary/*.md']:
        for path in (ROOT).glob(pattern):
            key=path.relative_to(ROOT).as_posix()
            if key.startswith(('reports/audit-potential/','reports/creative-review/','reports/workflow-review/')):continue
            if path.name in ('audit.md','review.md'):continue
            docs.add(key)
    docs.update(ROUTES)
    books={}
    for path in sorted(docs):
        assert path.startswith(('agenda/','papers/','sources/','reports/','verifier/',
            'experiments/','glossary/','tools/ada_trace/','machine/','memory/clarifications.md')),path
        assert path.endswith(('.md','.txt','.py','.js','.json','.csv','.css','.cu','.cpp')),path
        assert not (ROOT/path).is_symlink()
        assert 'private-notebook' not in path.lower()
        if path in data['sources']:
            assert sha256((ROOT/path).read_bytes()).hexdigest()==data['sources'][path]
        books[path]=file(path)
    return books

def reader(books):
    # Allow a choice in this containing book to open an existing case.
    # Source requests name only public paths in the packaged edition.
    src=file(READER)
    point="window.addEventListener('hashchange',route);"
    assert src.count(point)==1
    marker="const dest=location.hash.slice(1);"
    assert src.count(marker)==1
    src=src.replace(marker,"const dest=typeof arguments[0]==='string'?arguments[0]:location.hash.slice(1);")
    locator="  modal(s.label,box);"
    assert src.count(locator)==1
    src=src.replace(locator,"  if(!c.custom)box.append(button('Read the original entry in the book',()=>showInBook(cell.src,cell.ptr),'link'));\n"+locator)
    report="  box.append(button('See related study paths',()=>study(c.study)));"
    assert src.count(report)==1
    src=src.replace(report,"  box.append(button('Read the surrounding passage in the book',()=>showInBook(meta.src,meta.ptr),'link'));\n"+report)
    refs="  for(const f of a.paths)refs.append(h('pre','',f));"
    assert src.count(refs)==1
    src=src.replace(refs,"  for(const f of a.paths)refs.append(insideVolume.has(f)?button(f,()=>showInBook(f),'study'):h('pre','',f));")
    return src.replace(point,point+'\nconst insideVolume=new Set('+literal(sorted(books))+');\n'+local('frame.js'))

def compose():
    data=json.loads(local('edition.json'))
    htmlparts=[]
    nav=[]
    docs=set()
    for i,(key,label,path) in enumerate(CHAPTERS):
        body=passage(path,key,docs)
        group={'account':'I · The theory','practice':'II · The instrument','guide':'IV · Reference'}.get(key,
                'III · Deduction '+str(i-1)+' of '+str(len(CHAPTERS)-3))
        section='<article id="'+key+'" data-path="'+path+'"><div class="chapter-type">'+group+'</div>'+body+'</article>'
        htmlparts.append(section)
        headings={0:'Account',1:'Development',2:'Mathematical arguments',len(CHAPTERS)-1:'Reference'}
        if i in headings:nav.append('<p class="menu-section">'+headings[i]+'</p>')
        if i!=0:
            nav.append('<a href="#'+key+'">'+html.escape(label)+'</a>')
        else:
            heads=re.findall(r'<h2 id="([^"]+)">',body)
            assert len(heads)==len(LABELS),heads
            for n,(target,sub) in enumerate(zip(heads,LABELS)):
                nav.append('<a href="#'+('account' if n==0 else target)+'">'+html.escape(sub)+'</a>')
    chapters=''.join(htmlparts)
    books=shelf(docs,data)
    pair=json.loads(books['experiments/two-adas/evidence/histories.json'])['comparisons']['adjacent']
    assert pair['words']==['100110','101010']
    pair['modes']={k:pair['modes'][k] for k in ['both','apart','AtoB','BtoA']}
    template=local('book.html')
    values={'STYLE':local('book.css'),'TEXT':chapters,'NAV':''.join(nav),
            'SHELF':literal(books),'READER':literal(reader(books)),'PAIR':literal(pair),
            'SCRIPT':local('book.js'),'COUNT':str(len(books)),
            'EDITION':data['edition'][:12],'DIRECT':str(len(data['sources']))}
    rendered=re.sub(r'@@([A-Z]+)@@',lambda m:values[m.group(1)],template)
    assert all(template.count('@@'+s+'@@')>0 for s in values)
    return rendered,len(books)

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    choice=parser.add_mutually_exclusive_group(required=True)
    choice.add_argument('--write',action='store_true')
    choice.add_argument('--check',action='store_true')
    choice.add_argument('--output',type=Path)
    opt=parser.parse_args()
    out,n=compose()
    raw=out.encode('utf-8')
    if opt.check:
        if DEST.read_bytes()!=raw: raise SystemExit('Reader differs. Review sources before rebuilding.')
    else:
        (opt.output or DEST).write_bytes(raw)
    print(f'Book checked. {len(CHAPTERS)} chapters and {n} source texts. {len(raw):,} bytes.')
