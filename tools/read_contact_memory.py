"""Rebuild the contact memory report with Pandoc and lxml after replaying the evidence."""
from pathlib import Path
from collections import OrderedDict
import json, re, html, subprocess
from urllib.parse import unquote
from lxml import html as H
import sys
here=Path(__file__).resolve().parent
base=here.parent
report=base/'reports/memory-of-contacts'
lab=base/'experiments/memory-of-contacts'
plan=base/'agenda/memory-of-contacts'
sys.path.insert(0,str(lab/'evidence'))

from blocks import begin, one, twelve, who, row, active, put, q

chapters=OrderedDict([(report/(name+'.md'),ref) for name,ref in [
    ('README','results'),('two-pictures','pictures'),('counts','counts'),
    ('during-silence','receipt'),('earlier-sender','sender')]])
chapters[base/'papers/memory-of-two-pulses.md']='proof'
chapters[base/'papers/an-exact-memory-bound.md']='countproof'
chapters[lab/'README.md']='evidence'
for name in ('memory-question','ordinary-memory'):
    chapters[base/'agenda/automatic-suppression'/(name+'.md')]='plan-'+name
for name in ('two-recipients','same-pulses','qualifications','counting'):
    chapters[plan/(name+'.md')]='plan-'+name
assert set(plan.glob('*.md'))<=chapters.keys() and set(report.glob('*.md'))<=chapters.keys()
extras=sorted(p for p in (lab/'evidence').glob('*') if p.suffix in ('.py','.json'))
if (lab/'SHA256SUMS').exists():extras.append(lab/'SHA256SUMS')
targets={**chapters,**{p:'file-'+p.name.replace('.','-') for p in extras},
         report/'Read.html':'start',report/'Read.txt':'contents'}

def reader_data():
    """Drive the actual field. Compare displayed tests against the study records."""
    read=lambda name:json.loads((lab/'evidence'/(name+'.json')).read_text())
    info=read('classes')
    part=info['partitions']['10']
    indices=info['all_prefixes']['10']['boundary_by_picture_word']
    out={'move':[],'groups':[],'transfer':{}}
    def walk(word):
        s=begin()
        past=[]
        for pic in word:
            z=one(s,pic)
            past.append(z.pulses())
            s=z.end
        return past,s
    for i in range(8):
        pics=['13']*16
        pics[i]='15'
        past,s=walk(pics)
        assert past[i][0]==0 and [p[1] for p in past].index(1)==2*i
        out['move'].append(past)
    sorted_classes=[]
    for pos in (0,1,6,7,8,9,10):
        pics=['13']*10
        if pos:
            pics[pos-1]='15'
        j=indices[int(''.join(str(int(p=='15')) for p in pics),2)]
        n,z,mass,p,g,pair=part['membership'][j]
        assert n==(pos-1 if pos else 10)
        sorted_classes.append(pair)
        past,s=walk(pics+['13']*9)
        out['groups'].append([pos,past[10:]])
    assert len(set(sorted_classes))==part['counts'][-1]==7
    small=read('order')['small']
    keys=('lower','higher')
    items=[walk(p+small['common_suffix'][:-1]) for p in small['prefix_pictures']]
    (left,s),(right,t)=items
    assert left==right and row(s,'j')==row(t,'j')
    for name,source,other in zip(keys,(s,t),(t,s),strict=True):
        checks=[]
        for mask in range(8):
            state=source
            moved=[]
            for i,edge in enumerate(('25','28','58')):
                if mask&(1<<i):
                    state=put(state,edge,q(other,edge))
                    moved.append(edge)
            trial=one(state,'19')
            observed=[str(twelve(trial.cue,'2')),who(trial.sent),
                      int(twelve(trial.sent,'j')),who(trial.picture),active(trial.picture,'j')]
            saved=small['final_transfers'][name][' '.join(moved) or 'unchanged']
            assert observed==saved
            checks.append(observed)
        out['transfer'][name]=checks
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
    if ref=='plan-memory-question':panel.append('<h2 id="plans">Plans and corrections</h2>')
    if ref.startswith('plan-'):
        section='<details><summary>'+html.escape(original[0])+'</summary>'+section+'</details>'
    panel.append(section)
panel.append('<h2 id="files">Programs and records</h2><p>Open an entry to inspect the procedure or its saved results. Run the Python files from the repository copy.</p>')
for path in extras:
    code=path.read_text()
    if path.suffix=='.json':code=json.dumps(json.loads(code),indent=2,ensure_ascii=False)
    panel.append(f'<details id="{targets[path]}"><summary>{html.escape(path.name)}</summary><pre>{html.escape(code)}</pre></details>')
s=(here/'contact_memory_example.html').read_text().replace('@@DATA@@',json.dumps(reader_data(),ensure_ascii=False,separators=(',',':'))).replace('@@ARTICLES@@','\n'.join(panel)).replace('@@NAV@@','\n'.join(nav))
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
