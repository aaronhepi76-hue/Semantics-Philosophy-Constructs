"""Check the offline wait reader against a fresh, separate physical replay."""
from fractions import Fraction as F
from pathlib import Path
from shutil import which
import argparse
import json
import sys
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
folder = root/'experiments/wait-placement/evidence'
sys.path.insert(0,str(folder))
from physical import physical, PAIRS, Field

opt = argparse.ArgumentParser()
opt.add_argument('--screens',type=Path)
screens = opt.parse_args().screens
if screens:
    screens.mkdir(exist_ok=True, parents=True)

reference = {}
for row in json.loads((folder/'placement.json').read_text())['comparisons']:
    if row['name'] not in ('strict','minimum','not_permanent'):
        continue
    ref=[]
    for order in row['sides']:
        start = tuple(map(F,order['retained']))
        n = len(start)
        seq = start+(F(1),F(1),F(4,5),F(1,1),F(1,2))
        by_case={}
        for case in ('AB','B','A',''):
            frames=physical(case,seq)
            by_case[case or 'neither']={j:[int(r[2][idx]>0) for r in frames[:8]]
                                        for idx,j in enumerate('bug')}
        frames=physical('AB',seq)
        ref.append(dict(factors=order['retained'], replies=by_case,
                        strengths=list(map(str,frames[n-1][1]))))
    reference[row['name']]=ref
assert len(reference)==3
extra={}
for sign in (-1,0,1):
    q=F(10,21)+F(sign,10000)
    final=[]
    for seq in ((F(1,5),F(3,10),F(1,2),q),(F(3,10),F(1,5),q,F(1,2))):
        table=physical('AB',seq)[-1][1]
        field=Field()
        for (i,j),v in zip(PAIRS,table,strict=True):
            field.q[i][j]=field.q[j][i]=v
        field.previous='AC'
        field.contact('BC')
        # Apply the extra interval between the first two forced contacts.
        # The input seen by B is evaluated by the physical rule.
        field.retain(F(420,719))
        field.contact('SAB')
        seen=field.contact('?B')
        final.append(int(seen[1]['B']>0))
    extra[str(sign)]=final

cross=[]
for order in reference['strict']:
    states=[]
    for rx in ('AB','A'):
        s=Field()
        frames=physical(rx,tuple(map(F,order['factors'])))
        for (i,j),v in zip(PAIRS,frames[-1][1],strict=True):
            s.q[i][j]=s.q[j][i]=v
        s.previous=frames[-1][0][-1]
        s.contact('BC')
        s.contact('AB')
        states.append(int('B' in s.contact('?B')[0]))
    cross.append(states)
assert cross==[[1,0],[1,1]]
doc = (root/'reports/return-after-time/Waits.html').read_text()
with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=which('chromium'),headless=True)
    for w in [390,1080,320,640]:
        page=browser.new_page(viewport=dict(width=w,height=1230))
        errors=[]
        page.on('pageerror', lambda error: errors.append(str(error)))
        page.route('**/*',lambda req:req.abort())
        page.set_content(doc)
        page.set_default_timeout(5000)
        if screens:
            page.screenshot(path=screens/f'first-{w}.png')
        assert page.evaluate("Array.from(el('cut').options,o=>[o.value,o.text])")==[
            ['A','B only'],['B','A only'],['neither','Both A and B']]
        assert 'block the signal to B only' in page.inner_text('main')
        for ctl in ('replace','original'):
            page.evaluate("id=>el(id).click()",ctl)
            got=page.evaluate("Array.from(el('newread').rows,row=>[1,2].map(k=>+(row.cells[k].textContent==='pulse')))")
            assert got==(cross if ctl=='replace' else [[1,1],[1,0]])
            assert ('order 1.' if ctl=='replace' else 'order 2.') in page.text_content('#which')
        page.click('#r2')
        page.select_option('#case','not_permanent')
        page.click('details summary >> nth=0')
        if screens:
            page.screenshot(path=screens/f'other-{w}.png')
        page.click('#reset')
        count=page.evaluate("""ref=>{
          const choose=(id,value)=>{el(id).value=value;el(id).dispatchEvent(new Event('change'))};
          const must=(ok,label)=>{if(!ok)throw Error(label)};
          must(el('r4').getAttribute('aria-pressed')==='true','reset round');
          let n=0;
          for(const [name,orders] of Object.entries(ref)){
            choose('case',name);
            for(const k of ['A','B','neither']){
              choose('cut',k);
              for(const j of ['b','u','g']){
                choose('read',j);
                for(let t=0;t<8;t++){
                  el('r'+t).click();
                  must(el('r'+t).getAttribute('aria-pressed')==='true','choice');
                  must(el('status').textContent.startsWith('Round '+(t+1)+' ·'),'caption');
                  must(document.documentElement.scrollWidth<=innerWidth,'overflow');
                  let changes=[];
                  for(const [i,side] of orders.entries()){
                    const items=document.querySelectorAll('#streams .strip')[i].querySelectorAll('.cell');
                    const factors=document.querySelectorAll('.weights')[i].querySelectorAll('.weight');
                    must(Array.from(factors,s=>s.textContent).join(' ')==side.factors.join(' '),'waits');
                    const a=side.replies.AB[j],b=side.replies[k][j];
                    for(let g=0;g<16;g++){
                      const x=items[g], pos=g%8;
                      must(!!x.querySelector('i.on')===!!(g<8?a:b)[pos],'pulse');
                      must(x.classList.contains('diff')===(a[pos]!=b[pos]),'outcome');
                      must(x.classList.contains('select')===(pos===t),'focus');
                    }
                    const cells=Array.from(el('strength').rows,r=>r.cells[1+i].textContent);
                    must(cells.join(' ')==side.strengths.join(' '),'strengths');
                    changes.push(a[t]!==b[t]);
                  }
                  const msg=el('detail').textContent;
                  must(changes[0]===changes[1]?msg.includes(changes[0]?'reverses':'unchanged'):
                   msg.includes('only in order '+(changes[0]?'1':'2')),'incorrect consequence');
                  n++;
                }
              }
            }
          }
          return n;
        }""",reference)
        assert count==216
        for sign,bits in extra.items():
            page.evaluate("v=>document.querySelector('[data-d=\"'+v+'\"]').click()",sign)
            seen=page.text_content('#seen')
            for j,b in enumerate(bits,1):
                assert 'Order '+str(j)+' gives '+('a pulse.' if b else 'silence.') in seen
        assert not errors,errors
        print(w,'pixels',count,'comparisons, six final pulses matched')
        page.close()
    browser.close()
