"""Check the locally rendered movement reader. Optional Playwright and Chromium."""
from pathlib import Path
import argparse
import sys
from shutil import which
from fractions import Fraction
from itertools import permutations
from playwright.sync_api import sync_playwright

ROOT=Path(__file__).resolve().parents[1]
folder=ROOT/'experiments/movement-field/evidence'
sys.path.insert(0,str(folder))
from separate import replay
from physical import stages

parser=argparse.ArgumentParser()
parser.add_argument('--screens',type=Path)
screens=parser.parse_args().screens
if screens:
    screens.mkdir(exist_ok=True,parents=True)

def generate():
    refs=[]
    for f in permutations(range(8),4):
        if abs(f[0]-f[1]) not in (1,7) or abs(f[2]-f[3]) not in (1,7):
            continue
        for s in 'AB':
            h=list(replay(8,f,s))
            def vis(i):
                return sorted(k for k in h[i][0] if k<8)
            rows=[vis(8+t) for t in range(7)]
            tags=['A' if 8 in h[2+i][0] else 'B' for i in range(4)]
            refs.append(dict(f=f,starter=s,tags=tags,waves=rows,
                             apart=vis(-8),gap=vis(-5),
                             pulse=13 in h[-1][0],drive=str(h[-1][2][13])))
    assert len(refs)==320
    return refs


def need(p,t):
    if not p:
        raise ValueError(t)


refs=generate()
doc=(ROOT/'reports/movement-field/Steps.html').read_text()
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=which('chromium'),headless=True)
    for width in [390,1120,320,720]:
        page=browser.new_page(viewport=dict(width=width,height=1260))
        errors=[]
        page.on('pageerror',lambda e:errors.append(str(e)))
        page.route('**/*',lambda req:req.abort())
        page.set_content(doc)
        def snap(k):
            need(page.evaluate('document.documentElement.scrollWidth<=innerWidth'),(width,k))
            if screens:
                page.screenshot(path=screens/f'{k}-{width}.png',full_page=True)
        snap(0)
        page.click('#back')
        need(page.text_content('#pos')=='6 of 7',width)
        for text,word in [('Reverse first step','1034'),('Reverse second','1043'),
                          ('Rotate all','2154'),('Move second step','2165'),('Reset','0134'),
                          ('Move second step','0145'),('Move second step','0156'),
                          ('Move second step','0167'),('Move second step','0123')]:
            page.get_by_role('button',name=text,exact=True).click()
            actual=page.locator('#film b').all_text_contents()
            assert actual==[i+tag for i,tag in zip(word,'ABAB')], (text,word,actual)
        page.select_option('#starter','A')
        assert page.locator('#film b').all_text_contents()==['0B','1A','2B','3A']
        checked=page.evaluate("""refs=>{
          const bad=(t)=>{throw new Error(JSON.stringify(t))};
          let n=0;
          for(const r of refs){
            f=r.f;
            el('starter').value=r.starter;
            const agree=(f[1]-f[0]+8)%8===(f[3]-f[2]+8)%8;
            for(let j=0;j<=7;j++){
              phase(j);
              const nodes=el('chart').querySelectorAll('g');
              if(nodes.length!==8)bad('number');
              for(const node of nodes){
                const i=Number(node.dataset.index);
                const closed=r.tags[f.indexOf(i)]==='A';
                const seen=r.waves.slice(0,j).flat().includes(i);
                const act=j>0&&r.waves[j-1].includes(i);
                if(String(closed)!==node.dataset.closed||String(act)!==node.dataset.active||
                    String(seen)!==node.dataset.passed)bad([r,j,i,'mark']);
                if(node.textContent!==String(i)+(r.tags[f.indexOf(i)]||''))bad([i,node.textContent]);
              }
              if(agree!==el('relation').textContent.startsWith('Same')||
                 r.pulse!==el('effect').textContent.includes('Y fires')||
                 !el('effect').textContent.startsWith('Last input at Y is '+r.drive+'. '))bad([r,'pulse']);
              if(Boolean(r.apart.length)!==el('why').textContent.includes('apart')||
                 Boolean(r.gap.length)!==el('why').textContent.includes('missed'))bad([r,'conditions']);
              if(r.gap.length&&!el('why').textContent.endsWith('missed '+r.gap.join(', ')+'.'))bad('gap');
              const reach=r.waves.slice(0,j).flat();
              if(j&&!el('reach').textContent.endsWith('— '+reach.join(', ')+'.'))bad('reach');
              const marks=Array.from(el('film').querySelectorAll('b'),b=>b.textContent);
              if(marks.join()!==f.map((v,i)=>v+r.tags[i]).join())bad('film');
              n++;
            }
          }
          return n;
        }""",refs)
        assert checked==2560
        page.click('#tab1')
        snap(1)
        for c in (3,5):
            page.select_option('#third',str(c))
            for k in ('ok','path','later','relay'):
                page.select_option('#miss',k)
                if k=='ok':
                    t=list(stages(8,(0,1,c,4)))
                    path=[i for r in t[7:14] for i in r[0] if i<8]
                    returning=sorted(t[-6][0])
                    stored=12 in t[-4][0]
                    last=12 in t[-1][0]
                else:
                    path={'later':[1,2,3,4,5,6,7],'path':[1,2],'relay':[1,2,3]}[k]
                    returning=sorted([4,c]) if k=='later' else [3] if k=='relay' and c==3 else []
                    stored=k=='later'
                    last=not stored
                assert page.text_content('#signal')==('Positions responding later — '+
                        ', '.join(map(str,returning)) if returning else 'No visual position responds later')
                if k=='path':
                    assert f'mark at {c}' in page.text_content('#explain')
                assert page.text_content('#path').endswith(' → '.join(map(str,path))+'.')
                assert page.text_content('#late').startswith('Y first fires')==stored
                assert page.text_content('#outline').startswith('After a pause, Y fires')==last
                for i in range(8):
                    g=page.locator(f'#single g[data-index="{i}"]')
                    assert (g.get_attribute('data-passed')=='true')==(i in path)
                    assert (g.get_attribute('data-active')=='true')==(i==c)
        page.click('#tab2')
        snap(2)
        actual=page.locator('#four tr td').all_text_contents()
        expected=[]
        for r in (17,18):
            for x in (1,2):
                a,b=r-17,2+2*r-12*r*(x==1)
                name={(False,False):'Neither',(True,False):'A',
                      (False,True):'B',(True,True):'Both'}[a>0,b>0]
                expected.extend(map(str,(r,x,a,b,name)))
        assert actual==expected,(actual,expected)
        assert page.evaluate("""()=>{
            let count=0;
            for(let k=0;k<3;k++){
              el('length').value=String(k);
              for(let j=0;j<100;j++){
                jump(j);
                let time=(k?110:108)*j+2, m=k===2?99+j:99-j;
                if(el('when').textContent.replace(/\\D/g,'')!==String(time))throw Error('picture');
                if(el('margin').textContent!=='Input at B is '+(m===0?'zero':m+'/109')+'.')throw Error('margin');
                if(el('next').textContent.includes('tie')!==(m===0))throw Error('tie');
                count++;
              }
            }
            return count;
        }""")==300
        assert not errors,errors
        print(width,'px',checked,'displays, 8 interventions, 4 final sets and 300 timing cases')
        page.close()
    browser.close()
