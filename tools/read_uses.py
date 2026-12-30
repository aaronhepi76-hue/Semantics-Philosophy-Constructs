"""Rebuild the sharing report with Pandoc and lxml after replaying the evidence."""
from pathlib import Path
from collections import OrderedDict
import json, re, html, subprocess
from urllib.parse import unquote
from lxml import html as H
import sys
here=Path(__file__).resolve().parent
base=here.parent
report=base/'reports/coexisting-uses'
lab=base/'experiments/sharing-and-loss'
plan=base/'agenda/coexisting-uses'
sys.path.insert(0,str(lab/'evidence'))
from continuing import K, KR, probe, profile, series, visual, start

chapters=OrderedDict([(report/(name+'.md'),ref) for name,ref in [
    ('README','results'),('five','five'),('pictures','pictures'),('continuing','continuing'),
    ('scope','scope'),('joint','joint'),('suppression','suppression'),('time','time')]])
chapters[base/'papers/protecting-one-use.md']='proof'
chapters[lab/'README.md']='evidence'
for name in ('questions','theory','loss','pictures','joint','exercise','repairs','continuing-question',
             'continuing-proposal','continuing-controls','scope-question','scope-prediction'):
    chapters[plan/(name+'.md')]='plan-'+name
assert set(plan.glob('*.md'))<=chapters.keys() and set(report.glob('*.md'))<=chapters.keys()
extras=sorted(p for p in (lab/'evidence').glob('*') if p.suffix in ('.py','.json'))
if (lab/'SHA256SUMS').exists():extras.append(lab/'SHA256SUMS')
targets={**chapters,**{p:'file-'+p.name.replace('.','-') for p in extras},
         report/'Read.html':'start',report/'Read.txt':'contents'}
def reader_data():
    """Copy actual pulse and profile outcomes into two offline controls."""
    begin=start(visual(),'13')
    data={'first': [], 'returning': {}}
    t=begin
    for _ in range(61):
        end, a=probe(t)
        k=len(data['first'])
        assert 12*a['without'][1]==k-15 and 12*a['recipient_drive'][1]==30+2*k
        assert bool(a['cut'][1])==(k>=16)
        assert a['recipient']=='11'
        data['first'].append([str(a['recipient_drive'][1]),str(a['without'][1]),
                              int(a['recipient'][1]),a['cut'][1],len(profile(t,2))])
        t=end
    saved=json.loads((lab/'evidence/continuing.json').read_text())['C_recovery_after_completed_blocks']
    for k in (0, 1, 5, 15, 16, 24, 30, 60):
        t=series(begin, *(K*k))
        rows=[]
        for n in range(k+8):
            at_start=t
            _,a=probe(t)
            every=not profile(at_start,2) and not a['cut'][1]
            for step in K+KR:
                t=series(t,step)
                every &= not profile(t,2) and not probe(t)[1]['cut'][1]
            rows.append([len(profile(at_start,2)),bool(a['cut'][1]),bool(every)])
        limits=saved[str(k)]['K']
        assert [next(j for j,r in enumerate(rows) if ok(r)) for ok in (
            lambda r:not r[0],lambda r:not r[1],lambda r:r[2])] == [
                limits[u] for u in ('profile','dependence','every_stage')]
        data['returning'][k]=rows
    return data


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
    if ref=='plan-questions':panel.append('<h2 id="plans">Plans and corrections</h2>')
    if ref.startswith('plan-'):
        section='<details><summary>'+html.escape(original[0])+'</summary>'+section+'</details>'
    panel.append(section)
panel.append('<h2 id="files">Programs and records</h2><p>Open an entry to inspect the procedure or its saved results. Run the Python files from the repository copy.</p>')
for path in extras:
    code=path.read_text()
    if path.suffix=='.json':code=json.dumps(json.loads(code),indent=2,ensure_ascii=False)
    panel.append(f'<details id="{targets[path]}"><summary>{html.escape(path.name)}</summary><pre>{html.escape(code)}</pre></details>')
s=(here/'uses_example.html').read_text().replace('@@DATA@@',json.dumps(reader_data(),ensure_ascii=False,separators=(',',':'))).replace('@@ARTICLES@@','\n'.join(panel)).replace('@@NAV@@','\n'.join(nav))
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
(report/'Read.txt').write_text(text)
print('Saved',len(s),len(text),len(ids),'anchors',len(extras),'sources')
