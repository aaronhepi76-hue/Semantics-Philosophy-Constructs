"""Optional offline desktop and phone checks. Requires Playwright and Chromium."""
import argparse
from pathlib import Path
from shutil import which

from playwright.sync_api import sync_playwright
from read_loops import OUT, render, data


CHECK = r"""() => {
 const el=x=>document.getElementById(x)
 function pick(x,k){
  let b=el(x)
  b.selectedIndex=k;b.dispatchEvent(new Event("change"))
 }
 const click=x=>el(x).click()
 function fits(){
  if(document.documentElement.scrollWidth>innerWidth+1)throw Error("width "+innerWidth)
  for(let e of document.querySelectorAll("button,select")){
   if(e.offsetWidth&&e.scrollWidth>e.clientWidth+1)throw Error("overflow "+e.id+" at "+innerWidth)
  }
 }
 const rows=(s,t)=>Array.from(document.querySelectorAll("#"+s+' line[data-use="'+t+'"]'),e=>[+e.dataset.earlier,+e.dataset.later])
 let choices=[],cuts=[],red=[],second=[]
 for(let k=0;k<5;k++){
  pick("film",k)
  for(let n=0;n<=3;n++){
   click("views"+n);fits()
   const expected=n===0?'rect':n===1?'circle':null
   if(expected&&document.querySelector("#chart "+expected))throw Error("two times visible")
  }
  let count=Number(el("which").textContent.split(" of ")[1])
  let ways=[]
  for(let j=0;j<count;j++){
   ways.push(rows("chart","selected"));fits();click("next")
  }
  click("prev")
  if(JSON.stringify(rows("chart","selected"))!==JSON.stringify(ways[count-1]))throw Error("back")
  choices.push([ways,el("sent").textContent,el("possible").textContent])
 }
 for(let mask=0;mask<16;mask++){
  click("none")
  for(let j=0;j<4;j++)if(mask&(1<<j))click("direction"+j)
  const signals=Array.from(document.querySelectorAll("#turns [data-loop]"),e=>Number(e.dataset.loop))
  if(signals.reduce((s,i)=>s+(1<<i),0)!==mask)throw Error("signals")
  cuts.push([el("out").textContent.includes("passes"),rows("turns","delivered")]);fits()
 }
 for(let j=0;j<2;j++)for(let k=0;k<3;k++){
  click("arms"+j);click("loss"+k)
  red.push(rows("span","delivered"));fits()
 }
 for(let k=0;k<2;k++)for(let p=0;p<2;p++)for(let t=0;t<6;t++){
  click("before"+k);click("partner"+p);pick("after",t)
  second.push([el("againAnswer").textContent.startsWith("It fires"),el("value").textContent.split(" is ")[1].split(".")[0]])
  fits()
 }
 return [choices,cuts,red,second]
}"""


def check(records):
    content = data()
    choices, cuts, red, second = records
    for (ways, sent, possible), f in zip(choices, content['films'], strict=True):
        assert ways == [[[k, j] for k, j in enumerate(w)] for w in f['ways']]
        assert ('Red' in sent) == f['red'] and ('blue' in sent.lower()) == f['blue']
        assert possible == f"{f['used']} of {len(ways)} ways"
    for mask, (claim, paths) in enumerate(cuts):
        start = content['films'][0]
        assert claim == content['cuts'][mask]
        assert paths == ([[start['i'], start['j']]] if claim else [])
    planned = []
    for f in content['arms']:
        for lig in f['response']:
            planned.append([[f['i'], f['l'].index(tuple(p))] for p in lig])
    assert red == planned
    helpers = ['helper', 'early', 'alone', None]
    goal = []
    for first in [False, True]:
        for partner in helpers[:2]:
            for table in ['echo', 'probe']:
                for i in helpers[:2 if table == 'echo' else 4]:
                    row, = (r for r in content[table] if r['omitted_at_first'] == first
                            and r['first'] == partner
                            and r.get('second', r.get('single_pulse')) == i)
                    goal.append([row.get('red', row.get('red_again')), row['drive']])
    assert goal == second
    return sum(len(c[0]) for c in choices)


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
        for width in (1130, 850, 716, 680, 390, 320):
            page = browser.new_page(viewport=dict(width=width, height=970))
            errors = []
            page.on('pageerror', lambda exc: errors.append(str(exc)))
            page.route('**/*', lambda req: req.abort())
            page.set_content(doc)
            assert not errors, errors
            if screens and width in (1130, 390, 320):
                page.screenshot(path=screens/f'start-{width}.png')
                for section in ['interrupt', 'distant', 'again']:
                    page.locator('#'+section).screenshot(path=screens/f'{section}-{width}.png')
                page.select_option('#film', index=4)
                page.locator('#compare').screenshot(path=screens/f'last-{width}.png')
            count = check(page.evaluate(CHECK))
            assert not errors, errors
            page.close()
        browser.close()
    print(f'{count} movements, 16 return sets, 6 long views and 24 second uses at six widths.')


if __name__ == '__main__':
    main()
