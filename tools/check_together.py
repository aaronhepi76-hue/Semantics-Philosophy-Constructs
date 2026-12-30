"""Offline check of the two-row comparison. Chromium and Playwright needed.

Compare every setting, every selected earlier arrow and both displayed
answers with the independent physical-path and shortened-record calculation.
Exercise the buttons separately. Check narrow screens and large ones.
"""
from pathlib import Path
import argparse
import json
from shutil import which
from playwright.sync_api import sync_playwright

base = Path(__file__).resolve().parents[1]
html = (base/'reports/visible-catalogues/Together.html').read_text()
reference = json.loads((base/'experiments/joint-releases/evidence/reader.json').read_text())
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--screens',type=Path)
opts = parser.parse_args()
if opts.screens:
    opts.screens.mkdir(parents=True,exist_ok=True)
with sync_playwright() as driver:
    browser = driver.chromium.launch(executable_path=which('chromium'),headless=True)
    for width in [390,1010,320,640]:
        p = browser.new_page(viewport={'width':width,'height':1220})
        errors = []
        p.route('**/*',lambda r:r.abort())
        p.on('pageerror',lambda err:errors.append(str(err)))
        p.set_content(html)
        p.set_default_timeout(5000)
        if opts.screens:
            p.screenshot(path=opts.screens/f'first-{width}.png')
        def test(a,b):
            assert p.inner_text('#a strong') == a and p.inner_text('#b strong') == b
            assert p.evaluate("""()=>document.documentElement.scrollWidth<=innerWidth &&
              [...document.querySelectorAll('main,figure,.panel,button,summary')].every(
                e=>e.scrollWidth<=e.clientWidth+2)""")
        test('Impossible','Possible')
        p.select_option('#target','1')
        test('Possible','Impossible')
        assert p.evaluate("marked===19 && el('agoal1').classList.contains('aim')")
        p.select_option('#target','0')
        test('Impossible','Possible')
        p.select_option('#budget','4')
        test('Possible','Possible')
        assert p.evaluate('marked') == 19
        p.select_option('#budget','3')
        test('Impossible','Possible')
        p.click('#less')
        test('Possible','Possible')
        p.select_option('#target','1')
        test('Possible','Possible')
        assert p.evaluate('marked') == 18
        p.select_option('#target','0')
        p.click('#match')
        test('Impossible','Possible')
        p.click('#p0')
        test('Possible','Possible')
        p.select_option('#budget','6')
        p.select_option('#target','1')
        test('Possible','Possible')
        assert p.evaluate('marked') == 18
        p.click('#match')
        test('Possible','Impossible')
        if opts.screens:
            p.screenshot(path=opts.screens/f'other-{width}.png')
        p.click('#reset')
        test('Impossible','Possible')
        got = p.evaluate("""list=>list.map(q=>{
          k=q.k; aim=q.target; let line='';
          for(let m=0;m<64;m++){
            marked=m;
            const {go,n,req}=draw();
            if(n!==m.toString(2).split('1').length-1)throw Error('incorrect count');

            for(const r of [0,1])for(const c of [0,1,2]){
              const i=3*r+c, active=(m&(1<<i))!==0, b=el('p'+i);
              const dx=1-c, dy=aim-r, rotation=Math.atan2(dy,dx)*180/Math.PI;
              const symbol=b.querySelector('svg');
              if(!!symbol!==active||b.getAttribute('aria-pressed')!==String(active))throw Error('bad arrow');
              if(!active) continue;
              if(!dx&&!dy){ if(!symbol.querySelector('circle'))throw Error('rest'); }
              else if(symbol.querySelector('path').getAttribute('transform')!=='rotate('+rotation+' 16 16)')throw Error('direction');
            }
            const txt=el('message').textContent, reason=el('why').textContent;
            for(const [r,id] of ['a','b'].entries()){
              const c=el(id), squares=c.querySelectorAll('.cell');
              const value=c.querySelector('strong').textContent;
              if(value!==(go[r]?'Possible':'Impossible'))throw Error('result');
              if(!squares[aim*6+1].classList.contains('aim')
                 ||!squares[r*6+4].classList.contains('extra'))throw Error('position');
            }
            if(go[0]!==go[1]&&(!txt.endsWith(go[0]?'A only.':'B only.')
               ||!reason.includes(go[0]?'B needs':'A needs')))throw Error('wrong row');
            if(n>k&&!reason.includes('Remove'))throw Error('allowance');
            if(n<k&&!reason.includes('further'))throw Error('room');
            line+=String(+go[0]+2*go[1]);
          }
          return line;
        })""",reference)
        assert len(got) == 10 and got == [r['cases'] for r in reference]
        assert p.evaluate("""ref=>{
          function visible(m,k,y){
            const correct=Number(ref.find(q=>q.k===k&&q.target===y).cases[m]);
            return ['a','b'].every((id,i)=>
              el(id).querySelector('strong').textContent===((correct & (1<<i))?'Possible':'Impossible')
              && el(id+'goal'+y).classList.contains('aim')
              && !el(id+'goal'+(1-y)).classList.contains('aim'))
              && el('list').textContent.startsWith(pop(m)+' of '+k+' movements')
              && seq(6).every(i=>el('p'+i).getAttribute('aria-pressed')===String(!!(m&(1<<i))));
          }
          const select = (id,v)=>{el(id).value=String(v);el(id).dispatchEvent(new Event('change'))};
          for(let m=0;m<64;m++){
            marked=m;
            for(const g of [2,4,3,6,5]){
              select('budget',g);
              if(marked!==m||k!==g||!visible(m,g,aim)) return false;
              for(const y of [0,1]){
                select('target',y);
                if(marked!==m||aim!==y||!visible(m,g,y)) return false;
              }
            }
          }
          return true;
        }""",reference)
        assert not errors, errors
        print(width,'pixels. 640 states and 1,280 answer checks matched.')
        p.close()
    browser.close()
