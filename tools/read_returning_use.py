"""Rebuild the returning influence report with Pandoc and lxml after replaying the evidence."""
from pathlib import Path
from collections import OrderedDict
import json, re, html, subprocess
from urllib.parse import unquote
from lxml import html as H
import sys
here=Path(__file__).resolve().parent
base=here.parent
report=base/'reports/returning-use'
lab=base/'experiments/returning-use'
plan=base/'agenda/returning-use'
sys.path.insert(0,str(lab/'evidence'))

from same import same
from changed import changed
from number import number
from period import examine, NAMES
from prior import main as prior
from subsets import examine as compare_subsets

chapters=OrderedDict([(report/(name+'.md'),ref) for name,ref in [
    ('README','results'),('distinction','dependence'),('inside','recipient'),
    ('arrivals','senders'),('one-number','scalar'),('protected','surviving'),
    ('together','pairing'),('neuroscience','literature')]])
chapters[base/'papers/when-an-effect-returns.md']='proof'
chapters[lab/'README.md']='evidence'
for name in ('question','limits','boundary','same-cue','changed-cue','one-number',
             'refutations','amendments','protection','control-limits',
             'every-receipt','joint-effect','split'):
    chapters[plan/(name+'.md')]='plan-'+name
assert set(plan.glob('*.md'))<=chapters.keys() and set(report.glob('*.md'))<=chapters.keys()
extras=sorted(p for p in (lab/'evidence').glob('*') if p.suffix in ('.py','.json'))
if (lab/'SHA256SUMS').exists():extras.append(lab/'SHA256SUMS')
targets={**chapters,**{p:'file-'+p.name.replace('.','-') for p in extras},
         report/'Read.html':'start',report/'Read.txt':'contents'}

def reader_data():
    """Compare each displayed experimental result against a fresh field calculation."""
    read=lambda name:json.loads((lab/'evidence'/(name+'.json')).read_text())
    simple=lambda x:json.loads(json.dumps(x,default=str))
    assert simple(prior())==read('prior')
    out={}
    for shape,calc in [('same',same),('change',changed),('number',number)]:
        cases=simple(calc())
        assert cases==read('changed' if shape=='change' else shape)
        basic={NAMES[x]:simple(examine(shape,x)) for x in NAMES}
        assert basic==read('period')['cases'][shape]
        out[shape]={'main':{k:[v['first'][:12],v['companion'][:12]] for k,v in basic.items()},
                    'cases':{k:[v['pulses'],v['samples']] for k,v in cases['cases'].items()}}
    joint=simple(compare_subsets())
    assert joint==read('subsets')
    def cells(record):
        v={r[0]:r[3] for r in record['first']}
        assert sorted(v) in ([2,4,6,8,10,12,14,16],[2,4,6,10,12,14,16])
        return {'S8':v.get(8), 'A14':v[14], 'B16':v[16],
                'B2':[r[0][3] for r in record['later']],
                'A4':[r[1][3] for r in record['later']],
                'values':record['q'],'totals':record['totals']}
    choices=('joint','S at 7 and C at 9','C at 8','C at 14','C at 8 and 14')
    out['joint']={k:{n:cells(t[n]) for n in choices} for k,t in joint['cases'].items()}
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
        if tag.tag=='h2' and ref=='results':tag.text='What returned?'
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
        title='What returned?' if ref=='results' else ('Experiments and replay' if ref=='evidence' else original[0])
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
s=(here/'returning_use_example.html').read_text().replace('@@DATA@@',json.dumps(reader_data(),ensure_ascii=False,separators=(',',':'))).replace('@@ARTICLES@@','\n'.join(panel)).replace('@@NAV@@','\n'.join(nav))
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
