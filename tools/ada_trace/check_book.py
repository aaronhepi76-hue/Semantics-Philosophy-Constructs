"""Check navigation, source references and figure records in the offline volume."""
from pathlib import Path
from shutil import which
import argparse
import json
from playwright.sync_api import sync_playwright
FOLDER=Path(__file__).resolve().parent
ROOT=FOLDER.parents[1]
HTML=ROOT/'reports/ada-as-a-whole/Read.html'
RECORD=json.loads((ROOT/'experiments/two-adas/evidence/histories.json').read_text())['comparisons']['adjacent']

def inspect(p,w,screens):
    errors=[]
    calls=[]
    p.on('pageerror',lambda e:errors.append(str(e)))
    p.on('request',lambda r:calls.append(r.url[:170]))
    p.on('console',lambda m:errors.append(m.text[:220]) if m.type=='error' else None)
    p.route('**/*',lambda r:r.abort())
    p.set_default_timeout(5000)
    def shot(name):
        if screens and w in [1280,375]:
            p.screenshot(path=screens/f'{name}-{w}.png')
    loc=p.locator
    p.set_content(HTML.read_text())
    p.evaluate('document.fonts.ready')
    shot('book')
    assert not errors,errors[:3]
    assert loc('article').count()==13
    assert loc('math').count()>40
    assert loc('#tworows .machine').count()==4
    wide=p.evaluate("""[document.documentElement.scrollWidth,innerWidth,
      Array.from(document.querySelectorAll('main,article,nav')).filter(e=>e.scrollWidth>e.clientWidth+1).map(e=>[e.id,e.scrollWidth,e.clientWidth])]""")
    assert wide[0]<=wide[1]+1 and not wide[2],wide
    assert not p.evaluate("""Array.from(document.links).filter(a=>{
      const t=a.getAttribute('href');if(!t.startsWith('#'))return false;
      if(a.dataset.doc)return !Object.hasOwn(JSON.parse(document.getElementById('shelfdata').textContent),a.dataset.doc);
      if(t.startsWith('#trace-')||t==='#search')return false;return !document.getElementById(t.slice(1))
    }).map(a=>a.outerHTML).slice(0,4)"""),'Broken target'
    p.evaluate("document.getElementById('example').scrollIntoView({block:'start'})")
    shot('history')
    assert 'A’s prior bit agrees' in loc('#what').inner_text()
    assert 'What reaches A differs' in loc('#what').inner_text()
    for mode,records in RECORD['modes'].items():
        if mode not in ('both','apart','AtoB','BtoA'):continue
        p.click(f'[data-mode="{mode}"]')
        for step in ([0,1,2,3,4,5,6] if w==1280 else [5,6]):
            p.click(f'[data-step="{step}"]')
            for j,record in enumerate(records):
                data=record['fresh'] if step==6 else record['steps'][step]
                values=loc('#tworows .run').nth(j).locator('.machine span').all_text_contents()
                assert values==[v for i in range(2) for v in (data['old'][i],data['after'][i])],(mode,step,values)
                assert ('left' if data['fetched'][0]=='L' else 'right') in loc('#tworows .out').nth(j).inner_text()
    p.click('#searchBtn')
    loc('#query').fill('suppression')
    loc('#hits button').filter(has_text='uppression').first.wait_for()
    shot('find')
    loc('#hits button').filter(has_text='uppression').first.click()
    assert loc('#sourcePanel').is_visible()
    p.click('#backSearch')
    p.click('#closeShelf')
    loc('#example a.doc').click()
    assert '/comparisons/adjacent' in loc('#readout').inner_text()
    p.click('#closeShelf')
    if w<=810:
        p.click('#menuBtn')
    loc('#toc a[href="#preserve"]').click()
    assert loc('#preserve').evaluate("e=>Math.abs(e.getBoundingClientRect().top)<200")
    assert loc('#toc').evaluate("e=>getComputedStyle(e).display!=='block'") if w<=810 else True
    loc('#preserve a.doc').filter(has_text='file of later activities').click()
    p.fill('.go-line input','688')
    p.click('.go-line button')
    assert loc('.spot span').inner_text().startswith('2,2,5 6,1,E,6,')
    assert loc('.named dd').nth(10).inner_text()=='eq(0,1) eq(1,1)'
    shot('entry')
    p.get_by_text('Next row',exact=True).click()
    assert loc('.go-line input').input_value()=='689'
    p.click('#closeShelf')
    loc('#account a[href="#trace-partners"]').first.click()
    frame=p.frame_locator('iframe')
    frame.locator('#answer h2').wait_for()
    assert 'two answers' in frame.locator('#answer h2').inner_text()
    frame.locator('#tabs').get_by_text('Records',exact=True).click()
    frame.locator('tbody td button').first.click()
    frame.get_by_text('Read the original entry in the book',exact=True).click()
    loc('#shelf[open]').wait_for()
    assert '/comparisons/adjacent/' in loc('#readout').inner_text()
    assert 'histories.json' in loc('#dochead').inner_text()
    p.click('#closeShelf')
    frame.locator('#modal .primary').click()
    assert 'open' in frame.locator('#answer').inner_text()
    p.click('#closeTrace')
    loc('#preserve a[href="#trace-keep"]').first.click()
    frame.locator('#answer').get_by_text('4 messages',exact=False).first.wait_for()
    shot('inside')
    p.click('#closeTrace')
    loc('#preserve a[href="#trace-twogroups"]').first.click()
    frame.locator('#tableData').wait_for()
    assert len(frame.locator('#tableData').input_value().splitlines())==145
    frame.get_by_text('Compare my rows',exact=True).click()
    frame.locator('#tabs').get_by_text('Keep',exact=True).click()
    assert '3 messages' in frame.locator('#answer').inner_text()
    p.click('#closeTrace')
    loc('#orders a[href="#trace-ages"]').first.click()
    age=frame.locator('.ages')
    assert '3 first → 37 next' in age.inner_text()
    age.locator('.lowerAge summary').first.click()
    row=age.locator('.lowerAge button').filter(has_text='Read line').first
    n=row.inner_text().split()[2]
    row.click()
    loc('#shelf[open]').wait_for()
    assert 'later.csv' in loc('#dochead').inner_text()
    assert loc('.go-line input').input_value()==n
    assert loc('.named dd.selected').count()==6
    p.click('#closeShelf')
    age.locator('.lowerAge .detailsAge summary').first.click()
    age.locator('.lowerAge .detailsAge button').filter(has_text='See preparation line').first.click()
    loc('#shelf[open]').wait_for()
    assert 'starts.csv' in loc('#dochead').inner_text()
    assert loc('.named dd.selected').count()==3
    p.click('#closeShelf')
    p.click('#closeTrace')
    loc('#regroup a[href="#trace-regroup"]').first.click()
    assert 'Old message 4 arose' in frame.locator('.ages.revision').inner_text()
    frame.locator('.ages.revision').get_by_text('Check the two bounds for 22',exact=True).click()
    assert '4 first → 22 next' in frame.locator('.ages').inner_text()
    p.click('#closeTrace')
    loc('#practice a[href="#trace-lookup"]').first.click()
    look=frame.locator('.lookup')
    look.get_by_role('button',name='Leave out the route',exact=True).click()
    assert '3775 → 49' in look.inner_text()
    look.locator('.lookupDetail>summary').click()
    for requested in ['55','49']:
        look.locator('.lookupDetail').get_by_text(f'Read line {requested} in the book',exact=True).click()
        loc('#shelf[open]').wait_for()
        assert 'later.csv' in loc('#dochead').inner_text()
        assert loc('.go-line input').input_value()==requested
        p.click('#closeShelf')
    alt=look.locator('.lookupAny')
    alt.locator(':scope>summary').click()
    alt.get_by_label('Request',exact=True).select_option('5')
    alt.get_by_label('Eligible line',exact=True).select_option('1717')
    alt.get_by_text('Read line 1717 in the book',exact=True).click()
    loc('#shelf[open]').wait_for()
    assert 'later.csv' in loc('#dochead').inner_text()
    assert loc('.go-line input').input_value()=='1717'
    p.click('#closeShelf')
    p.click('#closeTrace')
    loc('#replies a[href="#trace-replies"]').first.click()
    view=frame.locator('.replyView')
    assert 'still serves 2 situations' in view.inner_text()
    view.locator('.replyReceipts>summary').click()
    view.get_by_text('Read line 39 in the book',exact=True).click()
    loc('#shelf[open]').wait_for()
    assert 'later.csv' in loc('#dochead').inner_text()
    p.click('#closeShelf')
    view.locator('.replyRoutes>summary').click()
    view.get_by_label('Route',exact=True).select_option('1')
    view.get_by_role('button',name='4 at age 5',exact=True).click()
    view.locator('.sourcePair.currentAge').get_by_text('Read line 4450 in the book',exact=True).click()
    loc('#shelf[open]').wait_for()
    assert 'later.csv' in loc('#dochead').inner_text()
    p.click('#closeShelf')
    p.click('#closeTrace')
    loc('#change a[href="#trace-passage"]').first.click()
    assert '4 can be necessary' in frame.locator('.transitLab').inner_text()
    frame.locator('.transitLab').get_by_text('4 × 3',exact=True).click()
    assert '6 can be necessary' in frame.locator('.transitLab').inner_text()
    p.click('#closeTrace')
    loc('#change a[href="#trace-rectangle"]').first.click()
    frame.locator('#modal').get_by_text('Use this table',exact=True).click()
    frame.locator('#tabs').get_by_text('Keep',exact=True).click()
    assert '4 needed during' in frame.locator('.passage').inner_text()
    p.click('#closeTrace')
    loc('#account a[href="#trace-partners"]').first.click()
    frame.locator('#answer').get_by_text('open',exact=False).first.wait_for()
    p.click('#closeTrace')
    assert not errors and not calls,(errors[:2],calls[:2])
    print(str(w)+'px book passed',flush=True)

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--widths',type=int,nargs='+',default=[1280,375,320,768,900])
    ap.add_argument('--screens',type=Path)
    args=ap.parse_args()
    if args.screens:args.screens.mkdir(exist_ok=True,parents=True)
    with sync_playwright() as pw:
        b=pw.chromium.launch(headless=True,executable_path=which('chromium'))
        for width in args.widths:
            page=b.new_page(viewport={'width':width,'height':890},offline=True)
            inspect(page,width,args.screens)
            page.close()
        b.close()
if __name__=='__main__':main()
