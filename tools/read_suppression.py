"""Rebuild the suppression report with Pandoc and lxml after replaying the evidence."""
from pathlib import Path
from collections import OrderedDict
import json, re, html, subprocess
from urllib.parse import unquote
from lxml import html as H
import sys
here=Path(__file__).resolve().parent
base=here.parent
report=base/'reports/automatic-suppression'
lab=base/'experiments/automatic-suppression'
plan=base/'agenda/automatic-suppression'
sys.path.insert(0,str(lab/'evidence'))
from paths import base as initial_c, active, send, twelve, widths
from perturb import block, cases, contacts
from loss_paths import state_at

chapters=OrderedDict([(report/(name+'.md'),ref) for name,ref in [
    ('README','results'),('earlier-loss','losses'),('destination','pictures'),
    ('routes','routes'),('neuroscience','neuroscience'),('limits','limits')]])
chapters[base/'papers/when-a-lost-change-protects.md']='proof'
chapters[base/'papers/when-two-signals-arrive.md']='addition'
chapters[lab/'README.md']='evidence'
for name in ('question','destination','replacement','correction','second-loss',
             'separate','context','crossed','reconcile','memory-question','ordinary-memory'):
    chapters[plan/(name+'.md')]='plan-'+name
assert set(plan.glob('*.md'))<=chapters.keys() and set(report.glob('*.md'))<=chapters.keys()
extras=sorted(p for p in (lab/'evidence').glob('*') if p.suffix in ('.py','.json'))
if (lab/'SHA256SUMS').exists():extras.append(lab/'SHA256SUMS')
targets={**chapters,**{p:'file-'+p.name.replace('.','-') for p in extras},
         report/'Read.html':'start',report/'Read.txt':'contents'}
def reader_data():
    """Recompute the actual contacts. Cross-check against the recorded outcomes."""
    original=initial_c(2,0)
    evidence=json.loads((lab/'evidence/loss_paths.json').read_text())
    out={'two':{},'gap':{}}
    for name in ('intact','early','late'):
        t,one,_=block(original,loss=name if name!='intact' else '')
        after={**one,'next':int(widths(t)[3]),'failed':len(cases(t)[1])}
        for label in ('intact','early','late'):
            z,two,_=block(t,loss=label if label!='intact' else '')
            saved,other=evidence['separate_disruptions']['two_blocks'][name][label]
            assert saved==two and list(state_at(z,0,2)[0])==other['a,b']
            assert list(widths(z))==other['offered_at_j_x12']
            assert cases(z)[1]==other['incorrect']
            out['two'][name+'-'+label]=[after,{**two,'next':int(widths(z)[3]),
                                                 'failed':len(cases(z)[1])}]
    for n in (17,18,19,30):
        t=original
        for _ in range(n):
            t=block(t)[0]
        t=block(t,loss='late')[0]
        rows={}
        changes=[]
        prev=None
        for age in range(n+1, max(80,3*n+8)):
            totals=[]
            for pic in ('13','37','67'):
                before=contacts(t,pic)
                v=twelve(before,'j')
                assert v.denominator==1
                assert active(send(before,'','4j'),'j')==(v>0)
                totals.append(int(v))
            assert totals[0]<=0 and totals[2]==totals[1]
            pulse=int(totals[1]>0)
            if pulse!=prev:
                changes.append([age,pulse])
            prev=pulse
            rows[age]=totals[:2]
            t=block(t)[0]
        assert changes==evidence['ordinary_after_late'][str(n)]['changes_on_37_and_67']
        out['gap'][n]=rows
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
s=(here/'suppression_example.html').read_text().replace('@@DATA@@',json.dumps(reader_data(),ensure_ascii=False,separators=(',',':'))).replace('@@ARTICLES@@','\n'.join(panel)).replace('@@NAV@@','\n'.join(nav))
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
