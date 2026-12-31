"""Check the 4K display against the original textures and playback plan."""
from display_4k import OUT,render,movies,data
from playwright.sync_api import sync_playwright
from shutil import which
import argparse
from pathlib import Path

CROP=r"""() => {
 const $=k=>document.getElementById(k);
 const result=[];
 for(const k of ['plus','minus']){
  $(k).click();
  const runs=[];
  for(let t=0;t<=72;t++){
   $('time').value=t;
   $('time').dispatchEvent(new Event('input'));
   const row=[];
   for(const c of [$('A'),$('B')]){
    const im=c.getContext('2d').getImageData(0,0,c.width,c.height).data;
    const one=[];
    for(let y=0;y<14;y++)for(let x=0;x<21;x++){
     const i=((y*32+16)*c.width+x*32+16)*4;
     if(im[i]!=im[i+1]||im[i]!=im[i+2]||im[i+3]!=255)throw Error('pixel');
     one.push(im[i]);
    }
    row.push(one);
   }
   runs.push(row);
  }
  result.push(runs);
 }
 return result;
}"""

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--screens',type=Path)
    screens=p.parse_args().screens
    if screens:screens.mkdir(exist_ok=True,parents=True)
    doc=OUT.read_text()
    assert doc==render()
    d=movies.detail_cases('First look',3840)[6]
    raw=movies.detail_texture(2160,d)
    order=movies.detail_plan(d)
    with sync_playwright() as pw:
        browser=pw.chromium.launch(headless=True,executable_path=which('chromium'))
        for width in (1030,600,375,320):
            page=browser.new_page(viewport=dict(width=width,height=967))
            errors=[]
            page.on('pageerror',lambda e:errors.append(str(e)))
            page.route('**/*',lambda request:request.abort())
            page.set_content(doc)
            assert not errors,errors
            assert page.evaluate("document.body.scrollWidth<=innerWidth")
            if screens and width in (1030,375):
                page.screenshot(path=screens/f'screen-{width}.png',full_page=True)
            page.locator('#marks').click()
            if width==1030:
                measured=page.evaluate(CROP)
                for k,(anchor,seq) in enumerate(zip(data()['examples'],measured)):
                    for t,rows in enumerate(seq):
                        for col,item in enumerate(rows):
                            v=3-col if k else col
                            tr=order[t,v]
                            expected=[int(raw[y,(x-int(tr[int(y>=1080),0]))%(8 if y<1080 else 9)])
                                      for y in range(1073,1087)
                                      for x in range(anchor['x']-10,anchor['x']+11)]
                            assert expected==item
            page.locator('#minus').click()
            page.locator('#reset').click()
            assert page.locator('#facts').inner_text().count('77')==2
            page.locator('#wide').click()
            q=page.evaluate("""()=>['A','B'].map(id=>{
                const c=document.getElementById(id);
                if(c.width!==3840||c.height!==2160)throw Error('dimensions');
                const ctx=c.getContext('2d');
                return [[0,0],[3839,1079],[23,1080],[3839,2159]].map(([x,y])=>ctx.getImageData(x,y,1,1).data[0]);
            })""")
            for v in range(2):
                assert q[v]==[int(raw[y,(x-int(order[8,3-v,int(y>=1080),0]))%(8 if y<1080 else 9)])
                              for x,y in ((0,0),(3839,1079),(23,1080),(3839,2159))]
            page.locator('#close').click()
            page.locator('#plus').click()
            page.locator('#next').click()
            assert page.locator('#time').input_value()=='9'
            page.locator('#prev').click()
            assert page.locator('#time').input_value()=='8'
            page.locator('#play').click()
            page.wait_for_function("Number(document.getElementById('time').value)>8")
            page.locator('#play').click()
            assert page.locator('#play').inner_text()=='Play'
            assert not errors,errors
            page.close()
        browser.close()
    print('All 73 crop times in four copies, whole-grid samples, buttons and bounds at four widths.')

if __name__=='__main__':
    main()
