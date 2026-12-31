"""Compare the offline direction reader with the saved experiments."""
import argparse
from pathlib import Path
from shutil import which

from playwright.sync_api import sync_playwright
from read_directions import OUT, data, render


CHECK = r"""() => {
 const e=id=>document.getElementById(id)
 const change=(id,k)=>{
   const x=e(id)
   if(x.type==="checkbox")x.checked=!!k
   else x.selectedIndex=k
   x.dispatchEvent(new Event("change"))
 }
 function fit(){
  if(document.documentElement.scrollWidth>innerWidth+1)throw Error("overflow "+innerWidth)
  for(let el of document.querySelectorAll(".card,button,select,label.switch,.twin>figure,output")){
    if(el.scrollWidth>el.clientWidth+2)throw Error("overflow "+el.id+" "+el.textContent.slice(0,28)+" "+innerWidth)
  }
 }
 function indices(id,key){
  return Array.from(e(id).querySelectorAll("line[data-"+key+"]"),el=>+el.dataset[key])
 }
 let square=[],loops=[],trips=[],outs=[],later=[],distant=[]
 for(let a=0;a<2;a++){
  change("oneMark",a)
  for(let button of ["horizontal","vertical","actual"]){
   e(button).click()
   square.push([e("sqChart").dataset.bits,indices("sqChart","route"),indices("sqChart","mark")])
   fit()
  }
 }
 for(let i=0;i<8;i++){
  for(let button of ["a","b"]){
   e(button).click()
   loops.push([indices("longChart","route"),indices("longChart","mark"),+e("used").dataset.n])
   fit()
  }
  e("next").click()
 }
 for(let k=1;k<4;k++){
  change("zoom",k)
  if(!document.querySelector("#longChart svg").getAttribute("viewBox").includes(["","6.5","10 8","23.5"][k]))throw Error("Zoom")
  fit()
 }
 e("prev").click()
 e("mixed").click()
 if(e("used").dataset.n!="1")throw Error("Mixed")
 for(let a=0;a<4;a++){
  change("cut1",a&1);change("cut2",a&2)
  distant.push(e("cutResult").dataset.lit==="true")
  fit()
 }
 e("resetCut").click()
 if(e("cutResult").dataset.lit==="true")throw Error("Distant restoration")
 e("launch").click()
 for(let i=0;i<=32;i++){
   trips.push([+e("smetrics").dataset.count,+e("lmetrics").dataset.count,
       e("short").dataset.position,e("long").dataset.position])
   fit();e("ahead").click()
 }
 e("back").click()
 if(e("steps").value!="31")throw Error("Back")
 e("meet").click()
 if(e("steps").value!="16")throw Error("Meet")
 e("stop").click()
 if(e("steps").value!="32")throw Error("Stop")
 for(let k=0;k<5;k++)for(let u=0;u<2;u++){
   change("nSwap",k)
   change("undo",u)
   outs.push([+e("sPulse").dataset.raised,+e("lPulse").dataset.raised])
   fit()
 }
 for(let s=0;s<4;s++)for(let t=0;t<2;t++){
   change("saved",s);change("later",t)
   later.push([e("pulseGraph").dataset.bits,indices("pulseGraph","route")])
   fit()
 }
 return {square,loops,trips,outs,later,distant}
}"""


def check(a):
    d = data()

    def reading(w):
        return [w, [j for j, b in enumerate(w) if b == '1']]

    for i, scene in enumerate(('square', 'marked_square')):
        r = d['scenes'][scene]
        for j, w in enumerate(r['movements']+[r['pulse_0_1'][1]]):
            assert a['square'][3*i+j] == reading(w)+[r['marks']]
    r = d['same']
    for i in range(8):
        m = (i+r['start']) % 8
        for j in range(2):
            assert a['loops'][i*2+j] == [r['words'][m], sorted(r['marks'][j]), r['uses'][m][j]]
    assert a['distant'] == [z['lit'] for z in d['remote']['withheld']]
    for i in range(33):
        stages = [t['stages'][i] for t in d['trips']]
        positions = [','.join(map(str, x['wire'][0]+x['wire'][1])) for x in stages]
        assert a['trips'][i] == [x['residue'] for x in stages]+positions
    for n in range(5):
        for restore in range(2):
            k = 0 if restore else n
            assert a['outs'][n*2+restore] == [t['outcomes'][k]['raised'] for t in d['trips']]
    t = d['scenes']['turned_ladder']
    assert a['later'] == [reading(word) for label in ('pulse', 'reversed', 'substituted', 'restored')
                         for word in t[label+'_0_1']]


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--screens', type=Path)
    screens = p.parse_args().screens
    if screens:
        screens.mkdir(exist_ok=True, parents=True)
    doc = OUT.read_text(encoding='utf-8')
    assert doc == render()
    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=True, executable_path=which('chromium'))
        for width in (1130, 850, 741, 690, 390, 320):
            page = browser.new_page(viewport=dict(width=width, height=995))
            errors = []
            page.on('pageerror', lambda exc: errors.append(str(exc)))
            page.route('**/*', lambda req: req.abort())
            page.set_content(doc)
            assert not errors, errors
            if screens and width in (1130, 390, 320):
                page.screenshot(path=screens/f'start-{width}.png')
                for section in ['square', 'loops', 'turn', 'distant', 'pulse']:
                    page.locator('#'+section).screenshot(path=screens/f'{section}-{width}.png')
            check(page.evaluate(CHECK))
            assert not errors, errors
            page.close()
        browser.close()
    print('6 square views, 16 loop views, 4 distant comparisons, 33 journey positions, '
          '10 interventions and 8 pulse views at six widths.')


if __name__ == '__main__':
    main()
