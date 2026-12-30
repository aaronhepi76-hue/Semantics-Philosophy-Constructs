"""Rebuild the interval report with Pandoc and lxml after replaying the evidence."""
from pathlib import Path
from collections import OrderedDict
import json, re, html, subprocess
from urllib.parse import unquote
from lxml import html as H
import sys
here=Path(__file__).resolve().parent
base=here.parent
report=base/'reports/gaps'
lab=base/'experiments/gaps'
plan=base/'agenda/gaps'
sys.path.insert(0,str(lab/'evidence'))

from contacts import F, blank, send, q, run, on, d
from windows import end, past
from uses import block, prepared, y

chapters=OrderedDict([(report/(name+'.md'),ref) for name,ref in [
    ('README','results'),('three-contacts','three'),('position','position'),
    ('continued','continued'),('neuroscience','literature')]])
chapters[base/'papers/which-intervals-can-matter.md']='proof'
chapters[base/'papers/a-chosen-use-after-a-gap.md']='useproof'
chapters[lab/'README.md']='evidence'
for name in ('question','intervals','fixed','spacing','recipient','limits'):
    chapters[plan/(name+'.md')]='plan-'+name
assert set(plan.glob('*.md'))<=chapters.keys() and set(report.glob('*.md'))<=chapters.keys()
extras=sorted(p for p in (lab/'evidence').glob('*') if p.suffix in ('.py','.json'))
if (lab/'SHA256SUMS').exists():extras.append(lab/'SHA256SUMS')
targets={**chapters,**{p:'file-'+p.name.replace('.','-') for p in extras},
         report/'Read.html':'start',report/'Read.txt':'contents'}

def reader_data():
    """Drive the actual field. Compare displayed tests against the study records."""
    read=lambda name:json.loads((lab/'evidence'/(name+'.json')).read_text())
    windows=read('windows')
    events=read('uses')
    out={'inside':[], 'order':[], 'omission':{}}
    for w,earlier,*rows in windows['inside']:
        states=[run(past(i),[F(earlier),'12',F(w)]) for i in (1,2)]
        records=[]
        for s,check in zip(states,rows,strict=True):
            live,_,_=end(s)
            control,_,_=end(s,1)
            assert [str(a) for a in check]==list(map(str,live))
            assert live[2]==control[2] and control[-1]==0
            records.append([str(q(s,1,2)),str(live[1]),live[2],live[4],control[4]])
        out['inside'].append([w,earlier,*records])
    for a,b in [(F(3,4),F(2,3)),(F(2,3),F(3,4))]:
        records=[]
        for k in (1,2):
            z=run(past(k),[F(1,5),'12',a,'23',b])
            pair=[q(z,1,2),q(z,2,3)]
            assert d(z,2)==(pair[0]-pair[1])/2
            records.append([*map(str,pair),on(send(z,'','2'),2)])
        assert [t[2] for t in records]==[0,int(a>b)]
        out['order'].append([str(a),str(b),*records])
    for cs,failures in events['omissions_in_A'].items():
        out['omission'][cs]={}
        for k,start,_,_,aa,bb,later in failures:
            a=prepared(F(cs),'A')
            for i in range(k-1):
                a=block(a)[0]
            assert str(y(a))==str(start)
            b=a
            states=[]
            for i in range(4):
                s,t=y(a),y(b)
                a,r,_=block(a)
                b,v,_=block(b,early='keep' if i else 'drop')
                if i==0:
                    assert [aa,bb]==[r[1][4],v[1][4]]
                first,second=([x[4] for x in w] for w in (r,v))
                if i==1:
                    assert [first,second]==later[0][2:]
                states.append([k+i,str(s),first,str(t),second])
            out['omission'][cs][k]=states
    return out

panel,raw,nav=[],[],[]
pad='markdown+tex_math_single_backslash-smart'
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
        if tag.tag=='h2' and ref=='results':tag.text='What we found'
    if ref=='results':
        for p in tree.xpath('./p')[:2]:p.drop_tree()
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
        title='What we found' if ref=='results' else ('Experiments and replay' if ref=='evidence' else original[0])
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
s=(here/'gap_example.html').read_text().replace('@@DATA@@',json.dumps(reader_data(),ensure_ascii=False,separators=(',',':'))).replace('@@ARTICLES@@','\n'.join(panel)).replace('@@NAV@@','\n'.join(nav))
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
