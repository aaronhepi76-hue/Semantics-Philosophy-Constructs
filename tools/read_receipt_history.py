"""Rebuild the receipt history report with Pandoc and lxml after replaying the evidence."""
from pathlib import Path
from collections import OrderedDict
import json, re, html, subprocess
from urllib.parse import unquote
from lxml import html as H
import sys
here=Path(__file__).resolve().parent
base=here.parent
report=base/'reports/receipt-history'
lab=base/'experiments/receipt-history'
plan=base/'agenda/receipt-history'
sys.path.insert(0,str(lab/'evidence'))

from literal import history, entries, actors, label, main as examine
from bench import edges

chapters=OrderedDict([(report/(name+'.md'),ref) for name,ref in [
    ('README','results'),('record','effects'),('access','when'),('together','groups')]])
chapters[base/'papers/what-a-history-recorder-needs.md']='proof'
chapters[lab/'README.md']='evidence'
for name in ('question','scope','omissions','current-table','pairings','size-with-table',
             'checks','different-grants','five','literal','late-table','many-records','steps'):
    chapters[plan/(name+'.md')]='plan-'+name
assert set(plan.glob('*.md'))<=chapters.keys() and set(report.glob('*.md'))<=chapters.keys()
extras=sorted(p for p in (lab/'evidence').glob('*') if p.suffix in ('.py','.json'))
if (lab/'SHA256SUMS').exists():extras.append(lab/'SHA256SUMS')
targets={**chapters,**{p:'file-'+p.name.replace('.','-') for p in extras},
         report/'Read.html':'start',report/'Read.txt':'contents'}

def reader_data():
    """Every clickable removal uses a replay of the original contact experiment."""
    read=lambda name:json.loads((lab/'evidence'/(name+'.json')).read_text())
    record=read('literal')
    assert json.loads(json.dumps(examine(), default=str))==record
    examples=[]
    for case in record['separations']:
        active=case['receipts']
        events=case['offers']
        k=len(active[0])
        trials=[]
        def render(word,calls,mask):
            changes=['A' if char=='1' and not (mask>>t)&1 else '' for t,char in enumerate(word)]
            state,uses,remaining=history(2,changes,[(int(q),0) for q in calls])
            assert remaining[1]==0
            return [remaining[0],[u[0][0] if u[0] else None for u in uses],
                    [str(v) for v in entries(state)],label(state)]
        for mask in range(1<<k):
            pair=[render(w,c,mask) for w,c in zip(active,events)]
            if not mask:assert pair[0][2:]==pair[1][2:]
            trials.append(pair)
        for key in ['first_actual','first_arbitrary']:
            total,drop,x,y=case[key]
            assert len(drop)==total
            a,b=trials[sum(1<<(j-1) for j in drop)]
            assert (a[0],b[0])==(x,y)
        examples.append(dict(**case,trials=trials))
    start=history(2,['A'],[(0,0)])[0]
    assert actors(start)=='SABC'
    counts=read('single')['exhaustive']
    return dict(examples=examples,keys=edges(start),counts=counts)


panel,raw,nav=[],[],[]
pad='markdown+tex_math_single_backslash-smart-inline_notes-superscript-subscript'
for i,(path,ref) in enumerate(chapters.items()):
    md=path.read_text()
    raw.append(md)
    page=subprocess.check_output(['pandoc','-f',pad,'--wrap=none','--no-highlight','--mathml','-t','html'],input=md.encode()).decode()
    tree=H.fragment_fromstring(page,create_parent='article')
    tree.set('id',ref)
    headings=tree.xpath('./h1|./h2|./h3|./h4')
    original=re.findall(r'^#{1,4} (.+)$',md,flags=re.M)
    assert len(headings)==len(original),(path,len(headings),len(original))
    for tag,title in zip(headings,original):
        slug=re.sub(r'[^\w -]','',title.lower()).replace(' ','-')
        tag.set('id',ref+'-'+slug)
        tag.tag='h'+str(int(tag.tag[1])+1)
        if tag.tag=='h2' and ref=='results':tag.text='What mattered earlier?'
    if ref=='results':
        for p in tree.xpath('./p')[:1]:p.drop_tree()
    for a in tree.xpath('.//a[@href]'):
        link=unquote(a.get('href'))
        if link.startswith(('https://','http://')):
            a.set('rel','noreferrer noopener');a.set('target','_blank')
            continue
        url,_,fragment=link.partition('#')
        src=(path.parent/url).resolve() if url else path
        if src in targets:
            a.set('href','#'+targets[src]+('-'+fragment if fragment else ''))
        else:
            a.tag='span'
            a.attrib.pop('href')
            a.set('title','Full repository · '+str(src.relative_to(base)))
    for tw in tree.xpath('.//table'):
        for grid in tw.xpath('./colgroup'):grid.drop_tree()
        div=H.Element('div');div.set('class','tablewrap');div.set('tabindex','0')
        tw.getparent().replace(tw,div);div.append(tw)
    for math in tree.xpath('.//math[@display="block"]'):
        wrap=H.Element('span');wrap.set('class','equation')
        parent=math.getparent();parent.replace(math,wrap)
        wrap.tail=math.tail;math.tail=None;wrap.append(math)
    if not ref.startswith('plan-'):
        title='What mattered earlier?' if ref=='results' else ('Experiments and replay' if ref=='evidence' else original[0])
        nav.append(f'<a href="#{ref}"><b>{i+1:02d}</b><span>{html.escape(title)}</span></a>')
        tree.insert(0,H.fragment_fromstring(f'<div class="chapter"><span>Fable inquiry &nbsp; / &nbsp; {i+1:02d}</span><a href="#contents">Contents ↑</a></div>'))
    if ref=='evidence':tree.xpath('./h2')[0].text='Experiments and replay'
    section=H.tostring(tree,encoding='unicode',method='html')
    if ref=='plan-question':panel.append('<h2 id="plans">Plans and corrections</h2>')
    if ref.startswith('plan-'):
        section='<details><summary>'+html.escape(original[0])+'</summary>'+section+'</details>'
    panel.append(section)
panel.append('<h2 id="files">Programs and records</h2><p>Open an entry to inspect the procedure or its saved results. Run the Python files from the repository copy.</p>')
for path in extras:
    code=path.read_text()
    if path.suffix=='.json':code=json.dumps(json.loads(code),indent=2,ensure_ascii=False)
    panel.append(f'<details id="{targets[path]}"><summary>{html.escape(path.name)}</summary><pre>{html.escape(code)}</pre></details>')
s=(here/'receipt_history_example.html').read_text().replace('@@DATA@@',json.dumps(reader_data(),ensure_ascii=False,separators=(',',':'))).replace('@@ARTICLES@@','\n'.join(panel)).replace('@@NAV@@','\n'.join(nav))
tree=H.fromstring(s)
ids=tree.xpath('//@id')
assert len(ids)==len(set(ids)),[v for v in ids if ids.count(v)>1]
missing={v for v in tree.xpath('//a/@href') if v.startswith('#') and unquote(v[1:]) not in ids}
assert not missing,missing
assert not tree.xpath('//img|//iframe|//script[@src]|//link')
(report/'Read.html').write_text(s)
plain='\n\n'.join(raw)
plain=re.sub(r'\[([^\]\n]+)\]\((https?://[^)]+)\)',r'\1 <\2>',plain)
text=subprocess.check_output(['pandoc','-f',pad,'--wrap=none','-t','plain'],input=plain.encode()).decode()
text='\n'.join(line.rstrip() for line in text.splitlines())+'\n'
(report/'Read.txt').write_text(text)
print('Saved',len(s),len(text),len(ids),'anchors',len(extras),'sources')
