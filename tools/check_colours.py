"""Optional local check of the offline colour reader using Playwright and Chromium."""
from pathlib import Path
import argparse
import sys
from shutil import which
from playwright.sync_api import sync_playwright
from read_colours import OUT, data, render
from physical_reference import trace


JS = r"""() => {
 let found={},second={}
 function select(id,value){
  const tag=document.getElementById(id)
  tag.value=value;tag.dispatchEvent(new Event("change"))
 }
 function change(id,mask) {
   for(let b of document.getElementById(id).children){
    let i=Number(b.dataset.key)
    if(b.dataset.colour!==((mask>>i&1)?'r':'b'))b.click()
   }
 }
 function size(){
  if(document.documentElement.scrollWidth>innerWidth||
     [...document.querySelectorAll("button,select")].some(b=>b.scrollWidth>b.clientWidth+1))
     throw Error("width "+innerWidth)
 }
 for(let b of document.querySelectorAll("#gaps button")){
   b.click()
   for(let m=0;m<43;m++){
    if(m & ~42)continue
    change("colours",m)
    for(let key of [...document.querySelectorAll("#mode option")].map(v=>v.value)){
      select("mode",key)
      size()
      const lines=[...document.querySelectorAll("#chart line")].filter(q=>q.getAttribute('stroke-width')==='5').map(q=>[(Number(q.getAttribute('x1'))-31)/61,(Number(q.getAttribute('x2'))-31)/61,q.getAttribute('stroke')==='#ff9277'?'r':'b'])
      const out=[...document.querySelectorAll(".result b")].flatMap((q,i)=>({'Both':['b','r'],'Red':['r'],'Blue':['b'],'Quiet':[]}[q.textContent]).map(c=>'Y'+(2*i)+c))
      found[b.dataset.key+'-'+m+'-'+key]=[lines,out.sort()]
    }
   }
 }
 for(let m=0;m<171;m++){
   if(m & ~170)continue
   change("others",m)
   second[m]=[...document.querySelectorAll(".strip")].map(q=>[...q.querySelectorAll(".unit")].map(e=>[Number(e.textContent[0]),e.dataset.colour]))
   size()
 }
 return [found,second]
}"""


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--screens",type=Path)
    dest=parser.parse_args().screens
    if dest:
        dest.mkdir(exist_ok=True,parents=True)
    doc=OUT.read_text()
    assert doc==render()
    d=data()
    for k,row in d['answers'].items():
        gap,red,mode=k.split('-')
        if mode in ('ordinary','early'):
            v=trace(8,42,85-(1<<int(gap)),int(red),int(mode=='ordinary'))
            assert sorted(v[-1][0])==row['actual']
    with sync_playwright() as pw:
        browser=pw.chromium.launch(headless=True,executable_path=which('chromium'))
        for width in (1120,850,801,768,390,320):
            page=browser.new_page(viewport=dict(width=width,height=955))
            errors=[]
            page.on('pageerror',lambda e:errors.append(str(e)))
            page.route('**/*',lambda req:req.abort())
            page.set_content(doc)
            if dest and width in (1120,390,320):
                page.screenshot(path=dest/f'base-{width}.png',full_page=True)
                page.select_option("#mode","interrupt")
                page.screenshot(path=dest/f'change-{width}.png')
            answer,other=page.evaluate(JS)
            assert answer.keys()==d['answers'].keys()
            for k,(lines,actual) in answer.items():
                assert sorted(lines)==sorted(d["answers"][k]['steps']) and actual==d["answers"][k]['actual'],k
            assert len(other)==len(d['both'])
            for s,groups in other.items():
                assert sorted([i,2*j,c] for j,g in enumerate(groups) for i,c in g)==sorted(d["both"][int(s)]['steps'])
            page.click("#reset")
            assert page.locator("#answers b").all_text_contents()==['Blue','Red','Blue','Quiet']
            assert not errors,errors
            page.close()
        browser.close()
    print("Checked 88 films and interventions plus 16 full-cycle choices at six widths.")


if __name__=="__main__":
    main()
