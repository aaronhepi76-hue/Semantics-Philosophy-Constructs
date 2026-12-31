"""Check the displayed passages and delivery effects, including every ring marker."""
from pathlib import Path
import sys
from fractions import Fraction
from shutil import which
import argparse
from playwright.sync_api import sync_playwright
from read_returning import OUT,data
from passage_reference import film_trace,marked_trace


def require(condition,info):
    if not condition:
        raise ValueError(info)


def convert(group):
    return sorted(g for g in group if g[0]!='V')+sorted(int(g[1:]) for g in group if g[0]=='V')


def independent(record):
    for key,case in record['stories'].items():
        if key.endswith('base'):
            hand,k,_=key.split('-')
            old,new=(3,6) if hand=='right' else (24,12)
            skip=case['start']-1
            source=film_trace(16,False,old,new,int(k),skip+len(case['rows']))
            model=source[3*skip:]
        elif key in ('named','reverse'):
            model=marked_trace(16,2,[1 if key=='named' else 3],len(case['rows']))
        else:
            continue
        require([convert(q[0]) for q in model]==[y for row in case['rows'] for y in row],key)
    drives=[Fraction(v['drive']) for v in record['why']]
    require(drives==[Fraction(x) for x in ('3568/945','-23351/1890','3568/945','3568/945','-1/45',
                                            '3589/945','-30529/1890')],drives)
    require(record['times'][-2:]==[[10000,1612],[10025,1616]],record['times'])


JS=r"""()=>{
 const g=x=>document.getElementById(x)
 function select(id,value){g(id).value=value;g(id).dispatchEvent(new Event('change'))}
 function test(ok,why){if(!ok)throw new Error(why)}
 const seen=[],signal=[]
 for(let h of ['right','left','synthetic']){
   select('film',h)
   test(g('countrow').hidden===(h==='synthetic'),'count visible')
   for(let k of h==='synthetic'?[1]:[1,21,25,26,27,414]){
     if(h!=='synthetic')Array.from(g('wait').children).find(b=>+b.textContent===k).click()
     for(let mode of Array.from(g('intervention').options).map(s=>s.value)){
       select('intervention',mode)
       const key=h==='synthetic'?mode:h+'-'+k+'-'+mode
       const raw=Array.from(g('raw').rows).map(r=>Array.from(r.cells).map(td=>td.textContent))
       test(raw.length===1+(+g('seek').max),'row count')
       for(let j=0;j<raw.length;j++){
         g('seek').value=j;g('seek').dispatchEvent(new Event('input'))
         const nodes=Array.from(g('visual').querySelectorAll('[data-site]'))
         test(nodes.length===16,'node count')
         for(let r of ['middle','third']){
           const displayed=nodes.filter(v=>v.dataset[r]==='1').map(v=>Number(v.dataset.site))
           const expected=raw[j][r==='middle'?2:3].split(', ').map(Number).filter(Number.isInteger)
           test(String(displayed)===String(expected),key+' '+j+' '+r)
         }
         test(g('position').textContent.startsWith('Block '+raw[j][0]+' '),'index')
         test(g('back').disabled===(j===0)&&g('next').disabled===(j===raw.length-1),'arrows')
         test(document.documentElement.scrollWidth<=innerWidth,key+' width')
       }
       g('first').click();test(g('seek').value==='0','return')
       seen.push([key,raw])
     }
   }
 }
 for(let v=0;v<7;v++){
   select('cause',v)
   signal.push([g('amount').textContent,g('verdict').textContent])
 }
 return [seen,signal]
}"""


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--screens',type=Path)
    dest=parser.parse_args().screens
    if dest:dest.mkdir(exist_ok=True,parents=True)
    record=data()
    independent(record)
    doc=OUT.read_text(encoding='utf-8')
    with sync_playwright() as pw:
        browser=pw.chromium.launch(headless=True,executable_path=which('chromium'))
        for width in (1120,390,320,735,820):
            page=browser.new_page(viewport=dict(width=width,height=1050))
            errors=[]
            page.on('pageerror',lambda e:errors.append(str(e)))
            page.route('**/*',lambda req:req.abort())
            page.set_content(doc)
            def snap(name):
                require(page.evaluate('document.documentElement.scrollWidth<=innerWidth'),width)
                if dest and width in (1120,390,320):
                    page.screenshot(path=dest/f'{name}-{width}.png',full_page=True)
            snap('initial')
            page.click('#wait button:nth-child(2)')
            page.select_option('#intervention','redirect')
            page.click('#next')
            page.select_option('#cause','2')
            snap('change')
            if width==390:
                page.click('#start')
                page.wait_for_function("document.getElementById('seek').value==='2'")
                page.click('#start')
                require(page.text_content('#start')=='Play','pause')
            seen,signals=page.evaluate(JS)
            require({key for key,_ in seen}==set(record['stories']) and len(seen)==39,width)
            for key,rows in seen:
                case=record['stories'][key]
                expected=[[str(idx+case['start'])]+[', '.join(map(str,row)) or '–' for row in group]
                          for idx,group in enumerate(case['rows'])]
                require(rows==expected,key)
            require(signals==[[e['drive'],'3 fires' if e['pulse'] else '3 stays quiet']
                              for e in record['why']],width)
            require(not errors,errors)
            page.close()
        browser.close()
    print('Checked 39 full passages and 7 delivery comparisons at five widths, blocking outside requests.')


if __name__=='__main__':
    main()
