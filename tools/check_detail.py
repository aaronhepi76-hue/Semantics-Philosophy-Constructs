"""Check every step of the reader, offline, against the reconstructed films."""
import argparse
from pathlib import Path
from shutil import which
from playwright.sync_api import sync_playwright
from read_detail import collect,render,OUT

CHECK = r"""() => {
 const take = id => document.getElementById(id);
 const act = id => take(id).click();
 const num = () => Number(take('step').value);
 const read = () => Array.from(document.querySelectorAll('#cards section')).map(node=>[
   Array.from(node.querySelectorAll('.cell strong')).map(x=>x.textContent),
   Array.from(node.querySelectorAll('svg>rect')).map(x=>parseInt(x.getAttribute('fill').slice(4))),
   node.querySelector('svg').getAttribute('aria-label')
 ]);
 const found=[];
 for(const id of ['mixed','regular']) {
  act(id);
  const tick=num();
  for(let cut=0; cut<=1; cut++) {
   const data=[];
   act('source'); const source=num();
   act('delivery'); const delivery=num();
   act('last'); const last=num();
   act('probe'); const probe=num();
   const ends=Array.from(document.querySelectorAll('.end')).map(e=>[
     ...Array.from(e.querySelectorAll('strong')).map(s=>Number(s.textContent)),
     e.querySelector('p').textContent
   ]);
   while(num()>0)act('prev');
   for(let t=0;t<36;t++){
    if(num()!==t || document.body.scrollWidth>innerWidth)throw Error('step or width '+t);
    if(take('prev').disabled!==(t===0) || take('next').disabled!==(t===35))throw Error('buttons');
    data.push([read(),take('phase').textContent]);
    act('next');
   }
   found.push({tick,source,delivery,last,probe,ends,data});
   act('cut');
  }
 }
 return found;
}"""


def check(found, truth):
    for i,label in enumerate(['scrambled','continuous']):
        clip=truth[label]
        tick=clip['tick']
        for k,condition in enumerate(['ordinary','cut']):
            result=found[2*i+k]
            assert [result[u] for u in ['tick','source','delivery','last','probe']]==[tick,tick-1,tick,32,35]
            for v,variant in enumerate(clip['variants']):
                end=variant[condition][-1]
                assert result['ends'][v]==[end['ns'],end['drive']/3+end['ns'],
                    'North fires' if end['pulse']=='N' else 'North stays quiet']
                for t,record in enumerate(variant[condition]):
                    (values,pixels,caption)=result['data'][t][0][v]
                    assert pixels==variant['images'][t]
                    assert ', '.join(str(pixels[j]) for j in (27,39,49,37)) in caption
                    if t<33:
                        assert result['data'][t][1]=='Source frame '+str(clip['source'][t])
                    expected=record['inbound']
                    if t==tick-1:
                        expected=variant['origin'][t]
                    signal='Off' if t>32 else 'Cut' if t==tick and k else 'Pulse' if expected else 'None'
                    pulse=record['pulse']
                    assert values==[['Low','Intermediate','High'][record['opt'][2]+1],
                        signal, 'Quiet' if pulse=='-' else ' · '.join(pulse), str(record['ns'])]


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--screens',type=Path)
    screens=p.parse_args().screens
    if screens:
        screens.mkdir(exist_ok=True,parents=True)
    truth=collect()
    doc=OUT.read_text()
    assert doc==render(truth)
    with sync_playwright() as pw:
        browser=pw.chromium.launch(headless=True,executable_path=which('chromium'))
        for width in (1100,730,646,590,375,320):
            page=browser.new_page(viewport=dict(width=width,height=1030))
            errors=[]
            page.on('pageerror',lambda e:errors.append(str(e)))
            page.route('**/*',lambda request: request.abort())
            page.set_content(doc)
            assert not errors,errors
            if screens and width in (1100,375,320):
                page.screenshot(path=screens/f'open-{width}.png',full_page=True)
                page.locator('#probe').click()
                page.screenshot(path=screens/f'last-{width}.png',full_page=True)
            check(page.evaluate(CHECK),truth)
            assert not errors,errors
            page.close()
        browser.close()
    print('36 steps, two orders, both wire settings, both films and six widths. Offline.')


if __name__=='__main__':
    main()
