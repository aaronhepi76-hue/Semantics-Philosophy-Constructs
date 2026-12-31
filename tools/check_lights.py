"""Check the offline reader with a separate fractional history reconstruction."""
from pathlib import Path
from shutil import which
import sys
import argparse
import json
from playwright.sync_api import sync_playwright
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'experiments/simultaneous-lights/evidence'))
from twelve_reference import reference, _replay, _initial
from fractions import Fraction
from witness import witness
from histories import bits


def verify(ok, info):
    if not ok:
        raise ValueError(info)


def expected(n,f,c):
    visual=tuple(f'V{i}' for i in range(n))
    def shown(labels):
        pos={int(v[1:]) for v in labels if v[0]=='V'}
        verify(pos <= {n-1,0,1,2,3},(n,f,c,pos))
        return [j for j in range(-1,4) if j%n in pos]
    def mask(p):
        return bits(i%n for i in p)
    moves=[((0,1),(1,2)),((1,2),(0,1)),((-1,2),(0,1)),((0,1),(0,1)),((0,1),(-1,2))]
    if f<5:
        a,b=moves[f]
        trace=reference(n,False,mask(a),mask(b),None)
        active={str(i):shown(trace[i-1][0]) for i in (1,2,9,14,15)}
        # Remove visit 9 from the gain history after preserving its delivery to p.
        def without(history, at):
            return history[:at-1]+[(set(),{})]+history[at:]
        if c==1:
            # Place 9 contributes only to the drive at p on visit 10.
            # p was absent at 9, so its response at 10 survives unchanged.
            prefix=without(trace[:10],9)
            trace=list(_replay(n,False,prefix,(
                ('a',''),('g',visual),('h',''),('b',visual),('',visual),('c','q'),
                ('b',''),('h',visual),('c','a'),('c',''),('','pqa'),('c','MN'),
                ('R',''),('U','h'),('',visual+('M','N')),('c',visual),('RhU',''),('',visual))))
            for i in (14,15):
                active[str(i)]=shown(trace[i-1][0])
        if c==2:
            trace=list(_replay(n,False,without(trace[:27],9),(('',visual),)))
        if f<2:
            v=str(trace[13][1]['V0' if f==0 else 'V2'])
        else:
            v=None
    else:
        trace=[({'V1'} if f==5 else {'V0','V1'}, {})]
        active={}
        v=None
    active['28']=shown(trace[-1][0])
    previous = trace[-1][0]
    history = [set(group) for group,_ in trace if len(group)>1]
    original, means = _initial(n,False)
    def calc(site):
        arriving=previous-{site}
        costs=sum(original[tuple(sorted([site,j]))] for j in arriving)
        cost=sum(Fraction(len(group & arriving),len(group)-1) for group in history if site in group)
        gain=Fraction(sum(site in group for group in history),n+11)
        return len(arriving)*(means[site]+gain)-costs-cost
    for i in range(29,35):
        if i==32:
            val=calc('p')
            p=['Fires' if val>0 else 'Quiet',str(val)]
        allowed=visual[1:] if c==4 and i==29 else (() if c==5 and i==29 else visual)
        previous={j for j in allowed if calc(j)>0}
        if c!=3 and len(previous)>1:
            history.append(previous)
        active[str(i)]=shown(previous)
    return dict(rows=active,p=p,margin=v)


def cases():
    return {f'{n}-{f}-{c}':expected(n,f,c) for n in (7,15,16,21) for f in range(7)
            for c in range(6) if f<5 or c not in (1,2)}


def triples():
    choices=[]
    for family,name in enumerate(('601','603','623','612')):
        a=bits(map(int,name))
        for sender in (None,*range(7)):
            x=witness(7,3,False,a,7,sender)
            y=witness(7,3,True,a,7,sender)
            verify(x[-1][0]==y[-1][0],(family,sender))
            final=reference(7,True,a,7,sender)[-1][0]
            verify(final==x[-1][0],(family,sender,final))
            choices.append(dict(rows=dict(old=sorted(map(int,name)),new=[0,1,2],
                                         sender=[] if sender is None else [sender],
                                         result=sorted(int(v[1:]) for v in final)),
                                allowed=['E'+str(j) in y[3][0] for j in (0,1)]))
    return choices


JS=r"""()=>{
 const g=id=>document.getElementById(id)
 const click=(name,index)=>g(name).children[index].click()
 const select=(id,i)=>{g(id).value=i;g(id).dispatchEvent(new Event('change'))}
 function collect(id){
   const rows={}
   for(let row of g(id).querySelectorAll('[data-id]')){
     const all=Array.from(row.querySelectorAll('i'))
     const places=all.length===7?[6,0,1,2,3,4,5]:[-1,0,1,2,3]
     rows[row.dataset.id]=places.filter((_,j)=>!all[j].classList.contains('void'))
     if(all.length===7)rows[row.dataset.id].sort()
   }
   if(document.documentElement.scrollWidth>innerWidth)throw Error('width')
   return rows
 }
 const trials={},routes=[]
 ;[7,15,16,21].forEach((n,i)=>{
  click('numbers',i)
  for(let f=0;f<7;f++){
   select('story',f)
   for(let c=0;c<6;c++){
    if(g('change').options[c].disabled!==(f>=5&&[1,2].includes(c)))throw Error('disabled')
    if(g('change').options[c].disabled)continue
    select('change',c)
    const signed=g('explanation').textContent.match(/[(](-?\d+(?:\/\d+)?)[)]/)
    const amt=g('probeText').textContent.match(/input is (-?\d+(?:\/\d+)?)[.]/)
    trials[[n,f,c].join('-')]={rows:collect('mainGrid'),p:[g('probe').textContent,amt[1]],margin:signed?signed[1]:null}
   }
  }
 })
 for(let f=0;f<4;f++){
  select('triple',f)
  for(let s=0;s<8;s++){
   click('senders',s)
   routes.push({rows:collect('otherGrid'),allowed:Array.from(g('permitted').children,b=>b.classList.contains('on'))})
  }
 }
 g('reset').click()
 if(g('story').value!=='0'||g('change').value!=='0'||g('numbers').querySelector('[aria-pressed=true]').textContent!=='16')throw Error('reset')
 return [trials,routes]
}"""


def run():
    parser=argparse.ArgumentParser()
    parser.add_argument('--screens',type=Path)
    screens=parser.parse_args().screens
    if screens:
        screens.mkdir(exist_ok=True,parents=True)
    predictions, expected_routes=cases(),triples()
    verify(len(predictions)==152 and len(expected_routes)==32,'coverage')
    doc=(ROOT/'reports/simultaneous-lights/Lights.html').read_text()
    with sync_playwright() as pw:
        browser=pw.chromium.launch(headless=True,executable_path=which('chromium'))
        for width in (1120,390,320,735,820):
            page=browser.new_page(viewport=dict(width=width,height=1150))
            errors=[]
            page.on('pageerror',lambda e:errors.append(str(e)))
            page.route('**/*',lambda req:req.abort())
            page.set_content(doc)
            def snap(name):
                verify(page.evaluate('document.documentElement.scrollWidth<=innerWidth'),(width,name))
                if screens and width in (1120,390,320):
                    page.screenshot(path=screens/f'{name}-{width}.png',full_page=True)
            snap('initial')
            page.click('#numbers button:nth-child(2)')
            page.select_option('#story','1')
            page.select_option('#change','2')
            page.click('#history button:nth-child(2)')
            verify('opposed' in page.text_content('#limit'),width)
            snap('opposed')
            trials,routes=page.evaluate(JS)
            verify(trials.keys()==predictions.keys(),width)
            for key,value in trials.items():
                verify(value==predictions[key],(width,key,value,predictions[key]))
            verify(len(routes)==32,width)
            for key,value in enumerate(routes):
                verify(value==expected_routes[key],(width,key,value,expected_routes[key]))
            verify(not errors,errors)
            page.close()
        browser.close()
    print('Compared 152 continuations and 32 sender settings at five widths, with all external requests blocked.')


if __name__ == '__main__':
    run()
