"""Optional phone and desktop checks with network disabled. Playwright and Chromium."""
import argparse
from pathlib import Path
from shutil import which

from playwright.sync_api import sync_playwright
from read_routes import OUT, data, render


CHECK = r"""() => {
 const q=id=>document.getElementById(id)
 function change(id,k){
  const s=q(id)
  if(s.type==='checkbox')s.checked=!!k
  else s.selectedIndex=k
  s.dispatchEvent(new Event('change'))
 }
 function fit(){
  if(document.documentElement.scrollWidth>innerWidth+1)throw Error('page overflow '+innerWidth)
  for(const el of document.querySelectorAll('.box,button,select,label.tap')){
   if(el.scrollWidth>el.clientWidth+1)throw Error('overflow '+el.id+' '+innerWidth)
  }
 }
 function edges(id,key){
  return Array.from(q(id).querySelectorAll('line[data-'+key+'],g[data-'+key+']'),z=>z.dataset[key].split(',').map(Number))
 }
 let solo=[],stage=[],both=[],fields=[],limits=[]
 for(let i=0;i<9;i++){
  fit();solo.push(edges('one','use'));q('mNext').click()
 }
 q('mPrev').click()
 if(q("mov").textContent!=="9 of 9")throw Error('back')
 for(let i=0;i<6;i++)for(let k=0;k<2;k++)for(let w=0;w<2;w++){
  change('stage',i);change('erase',k);change('competing',w)
  stage.push([q('arrive').dataset.red==='true',q('pool').dataset.red==='true'])
  fit()
 }
 for(let i=0;i<5;i++){
  change('fieldChooser',i)
  fields.push([q('fieldChooser').value,edges('two','block'),+q('inputs').textContent,+q('outputs').textContent])
  change('size',i);limits.push(q('limits').textContent)
  fit()
 }
 q('jPrev').click()
 for(let i=0;i<8;i++){
  for(let v=0;v<2;v++){
   change('types',v)
   let pair=[]
   for(let id of ['left','right']){
    pair.push([edges(id,'use'),edges(id,'mark'),Array.from(q(id).querySelectorAll('text'),t=>t.textContent).sort().join('')])
   }
   both.push(pair);fit()
  }
  q('jNext').click()
 }
 let sign=[]
 for(let i=0;i<12;i++){
  sign.push(edges("negative","use"));fit();q('nNext').click()
 }
 q('nPrev').click();if(q('nm').textContent!=="12 of 12")throw Error("negative back")
 q('rare').click();fit()
 return {solo,stage,both,fields,limits,sign,rare:edges("negative","use")}
}"""


def check(rows):
    d = data()

    def flat(steps):
        return [x+y for x, y in steps]

    assert rows['solo'] == list(map(flat, d['moves']))
    assert rows['sign'] == list(map(flat, d['sign']['ways']))
    assert rows['rare'] == flat(d['sign']['uses'])
    expected = []
    for _, _, y, _, live in d['status']['times']:
        for erase in (False, True):
            for other in (False, True):
                signal = (live or erase) and y > d['status']['close_if_difference_at_most']
                expected.append([signal, signal or other])
    assert rows['stage'] == expected
    assert rows['stage'][-4:][0] == [False, False]
    assert rows['stage'][-1] == [True, True]
    for name, blocks, deliveries, outputs in rows['fields']:
        f = d['fields'][name]
        assert blocks == flat(f['blocked'])
        assert (deliveries, outputs) == (f['changed_delivery'], f['changed_output'])
    for idx, pair in enumerate(rows['both']):
        for j, (used, marks, names) in enumerate(pair):
            shape = d['pair'][j]
            movement = shape['ways'][idx//2]
            assert used == flat(movement['steps']) and marks == flat(shape['marked'])
            assert sum(mark in used for mark in marks) == movement['count']
            assert names == ('AABBCCDDEEFFGGHH' if idx % 2 else '')
    for i, text in enumerate(rows['limits']):
        for c in ['paths', 'ladders']:
            assert 'round '+str(d['waiting'][c][i]['first_difference'])+'.' in text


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
        for width in (1130, 850, 721, 690, 390, 320):
            page = browser.new_page(viewport=dict(width=width, height=995))
            errors = []
            page.on('pageerror', lambda exc: errors.append(str(exc)))
            page.route('**/*', lambda req: req.abort())
            page.set_content(doc)
            assert not errors, errors
            if screens and width in (1130, 390, 320):
                page.screenshot(path=screens/f'start-{width}.png')
                page.locator('#types').check()
                for section in ['earlier', 'together', 'waiting', 'sign']:
                    page.locator('#'+section).screenshot(path=screens/f'{section}-{width}.png')
            check(page.evaluate(CHECK))
            assert not errors, errors
            page.close()
        browser.close()
    print('9 movements, 24 timing and delivery controls, 5 field conditions, '
          '16 joint views, 5 sizes and 12 movements in the last picture at six widths.')


if __name__ == '__main__':
    main()
