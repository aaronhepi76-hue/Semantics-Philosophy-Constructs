"""Offline controls and exported claims. No trials or journal writes."""
import argparse
import json
from pathlib import Path
from shutil import which
from playwright.sync_api import sync_playwright
from build import HERE, ROOT, encode, html

DB = json.loads((HERE/'edition.json').read_bytes())
CURRENT = (ROOT/'reports/ada-as-a-whole/Trace.html').read_text()
SAVED = ROOT/'reports/breaking-trace/questions/arrival-2.json'


def altered():
    # Deliberately inconsistent catalogue for a display test only.
    data=json.loads((HERE/'edition.json').read_bytes())
    cases={c['id']: c for c in data['cases']}
    r=cases['waits']['rows'][1]['cells']
    r['blocked']['v']=r['blocked']['raw']=r['intact']['v']
    r['retained']['v']=r['retained']['raw']=[]
    high=cases['switches']['rows'][3]['cells']['both']
    high['v']=0
    high['raw']='| High | High | The two high responses must agree |'
    return html(encode(data))


def exercise(br, width, dest, changed):
    errors=[]
    page=br.new_page(viewport={'width':width,'height':884},offline=True)
    page.set_default_timeout(5000)
    page.on('request',lambda r:errors.append(r.url))
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.route('**/*',lambda r:r.abort())
    page.set_content(altered() if changed else CURRENT)
    get=page.locator
    def pick(key):
        if width<=800:page.click('#browse')
        i=next(i for i,c in enumerate(DB['cases']) if c['id']==key)
        get('#cases button').nth(i).click()
    def press(text):
        page.get_by_role('button',name=text,exact=True).click()
    def shot(key):
        assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'),(key,width)
        assert page.evaluate('!document.querySelector("dialog").open || document.querySelector("dialog").scrollWidth<=document.querySelector("dialog").clientWidth+1'),(key,width)
        if dest:page.screenshot(path=dest/f'{key}-{width}.png')
    def download(button):
        with page.expect_download() as f:press(button)
        return Path(f.value.path()).read_text()
    if changed:
        assert get('#reviewWarning').is_visible()
        pick('switches')
        assert 'Check the switch requirements' in get('#answer').inner_text()
        shot('changed-switch')
        press('Save')
        report=download('Download report')
        assert 'Requested result · Required direction in the switch table' in report and 'differ from the original task' in report
        assert 'Requested result · Right for two highs' not in report
        pick('waits')
        press('Evidence')
        assert get('.check .badge.open').count()==3
        assert 'Disagreement' in get('.evidenceCheck').inner_text()
        shot('changed-report')
        press('Save')
        report=download('Download report')
        assert report.count('"status": "reported-only"')==1
        assert report.count('"status": "open"')>=2
        press('Records')
        if not get('tbody button').filter(has_text='Unavailable').count():press('All fields')
        get('tbody button').filter(has_text='Unavailable').first.click()
        assert 'four stated retention values' in get('#modal').inner_text()
    else:
        assert not get('#reviewWarning').is_visible()
        if width<=800:page.click('#browse')
        page.click('#writes')
        get('.oeOptional button').click()
        assert 'Selected writes · 2, 4.' in get('.oeResult').inner_text()
        get('.oeOptional button').click()
        assert 'Selected writes · 2.' in get('.oeResult').inner_text()
        page.keyboard.press('Escape')
        if width<=800:page.click('#browse')
        page.click('#occasion')
        pair=get('.oeReplies strong')
        assert pair.all_inner_texts()==['0','1']
        shot('occasion')
        get('.oeSwitches button').first.click()
        assert pair.all_inner_texts()==['None','1']
        get('.oeSwitches button').last.click()
        assert pair.all_inner_texts()==['1','1']
        get('.oeSignals button').nth(1).click()
        assert pair.all_inner_texts()==['None','None']
        press('Restore 010 with the last entry blocked')
        assert pair.all_inner_texts()==['0','1']
        press('Compare three uses of memory')
        for lab,num in [('Latest',3),('First',4),('Any early',8)]:
            press(lab)
            assert get('.oeTable tr').count()==num+1
            assert get('.oeHeadline').inner_text().startswith(str(num))
            shot('memory-'+str(num))
        page.keyboard.press('Escape')
        if width<=800:page.click('#browse')
        page.click('#starts')
        n,k=page.get_by_label('Values',exact=True),page.get_by_label('Steps',exact=True)
        box,detail=get('.orderSummary'),get('.orderDetail')
        assert '5 possible pairs' in box.inner_text() and 'only 3' in detail.inner_text()
        shot('orders')
        n.select_option('4')
        assert '12 possible pairs' in box.inner_text()
        w=json.loads(download('Save this comparison'))['comparison']
        assert w['paths']==[[1,3,0],[0,2,1]]
        k.select_option('6')
        assert '8 possible pairs' in box.inner_text()
        press('A 1, B 2, impossible')
        assert 'three different' in detail.inner_text()
        n.select_option('8')
        k.select_option('24')
        press('A 7, B 0, possible')
        shot('orders-large')
        n.select_option('2')
        k.select_option('2')
        assert '1 possible pair ' in box.inner_text()
        get('.stagePermit input').check()
        assert '2 possible pairs' in box.inner_text()
        get('.stagePermit input').uncheck()
        press('Open these rows in the worksheet')
        assert '?a must be "0"' in get('.blankValues').inner_text()
        j=get('.jointValues')
        assert '1 of 4 ordered pairs' in j.inner_text()
        get('.jointValues select').select_option('1')
        assert '2 of 4' in j.inner_text()
        j.scroll_into_view_if_needed()
        shot('ordered-fills')
        get('.jointValues select').select_option('2')
        assert '0 of 4' in j.inner_text()
        doc=json.loads(download('Download this derivation'))
        assert doc['values']['?b']==['1'] and doc['joint']['entries'][1]['working']==2
        page.get_by_label('Second blank').select_option('?a')
        assert page.get_by_role('button',name='Compare',exact=True).is_disabled()
        page.get_by_label('Second blank').select_option('?x')
        press('Compare')
        assert '2 of 4 ordered pairs' in j.inner_text()
        field=get('#blankTable')
        field.fill('R|I|O\nA|?a|0\nB|?b|0\n\n?a|0')
        press('Check these rows')
        press('Compare')
        assert 'cannot settle' in get('.blankResult').inner_text()
        assert 'They can be equal.' not in get('.blankResult').inner_text()
        doc=json.loads(download('Download this derivation'))
        assert doc['comparison']['status']=='open'
        assert 'firstSuccess' not in doc['comparison']['joined']
        field.fill('R|I|O\nA|?a|0\nB|?b|1\n\n?a|x y|x  y\n?b|x y')
        press('Check these rows')
        press('Compare')
        double=r'"x\u0020\u0020y"'
        assert double in get('.blankValues').inner_text()
        assert double in get('.jointValues select').inner_text()
        get('.jointValues select').select_option('1')
        assert double in get('.jointAnswer').inner_text()
        doc=json.loads(download('Download this derivation'))
        assert doc['values']=={'?a':['x  y'],'?b':['x y']}
        page.keyboard.press('Escape')
        if width<=800:page.click('#browse')
        page.click('#pairs')
        verdict=get('.pairVerdict')
        assert '0 of 2 work' in verdict.inner_text()
        shot('pair-memory')
        press('Change one input')
        assert '2 of 2 work' in verdict.inner_text()
        assert 'Earlier AB again|?a|AD|quiet' in download('Save these rows')
        shot('pair-changed')
        press('All three rows')
        assert '0 of 2 work' in verdict.inner_text()
        press('Inspect the calculation as rows')
        assert 'have to differ' in get('.blankResult').inner_text()
        page.keyboard.press('Escape')
        if width<=800:page.click('#browse')
        page.click('#blanks')
        press('A chain of three')
        result=get('.blankResult')
        assert 'No filling works' in result.inner_text()
        shot('blank-worksheet')
        press('An earlier difference')
        assert 'No shared value works' in result.inner_text()
        press('What if any fresh label is allowed?')
        assert 'have to differ' in result.inner_text()
        result.scroll_into_view_if_needed()
        shot('difference')
        answer=json.loads(download('Download this derivation'))
        assert answer['comparison']['status']=='different' and answer['rules']==DB['logic']
        press('Remove the extra permission')
        assert 'No shared value works' in result.inner_text()
        for name,phrase in [('Shared value','No filling works'),('Independent values','unknown'),
                            ('Two values','0 of 2'),('Three values','1 of 3'),
                            ('One range missing','All 2 choices')]:
            press(name)
            assert phrase in result.inner_text(),result.inner_text()
        get('#blankTable').fill('Row|in|out\nA|?x|?x\nB|?x|?x')
        press('Check these rows')
        assert 'unknown' in result.inner_text()
        press('Open the archived arrival example')
        hypotheses=get('.hypothesis')
        assert hypotheses.count()==2
        tied=hypotheses.first
        assert 'Every filling fails' in tied.inner_text() and '24' not in tied.inner_text()
        assert 'Range missing' in hypotheses.last.inner_text()
        tied.scroll_into_view_if_needed()
        shot('same-step')
        press('Hide one time')
        assert 'at 24' in tied.inner_text() and '0 of 1' in tied.inner_text()
        pick('partners')
        get('#file').set_input_files(SAVED)
        get('#modal').get_by_text('Recalculate this question?').wait_for()
        page.keyboard.press('Escape')
        assert DB['cases'][0]['title']==get('h1').inner_text()
        get('#file').set_input_files(SAVED)
        press('Recalculate')
        assert 'Recalculated from rules' in get('#alert').inner_text()
        press('Gaps')
        assert 'Every filling fails' in tied.inner_text()
        press('Save')
        text=download('Download report')
        assert DB['logic'] in text and json.loads(SAVED.read_bytes())['logic'] in text
    assert not errors,errors
    page.close()


def illustrated(br, width, dest):
    errors=[]
    page=br.new_page(viewport={'width':width,'height':884},offline=True)
    page.set_default_timeout(5000)
    page.on('request',lambda r:errors.append(r.url))
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('console',lambda m:errors.append(m.text[:220]) if m.type=='error' else None)
    page.route('**/*',lambda r:r.abort())
    page.set_content((ROOT/'reports/trace-revised/Read.html').read_text())
    get=page.locator
    def shot(name):
        assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'),(name,width)
        if dest:page.screenshot(path=dest/f'article-{name}-{width}.png')
    shot('start')
    assert not errors,errors
    get('#entryFigure').evaluate("e=>e.scrollIntoView({block:'center'})")
    shot('entry')
    get('.oeSwitches button').last.click()
    assert get('.oeReplies strong').all_inner_texts()==['1','1']
    get('#messageFigure').evaluate("e=>e.scrollIntoView({block:'center'})")
    shot('messages')
    get('.oeChoose button').last.click()
    assert get('.oeTable tr').count()==9
    written=get('#writeFigure')
    written.evaluate("e=>e.scrollIntoView({block:'center'})")
    shot('writes')
    assert 'Selected writes · 2.' in written.inner_text()
    written.locator('.oeOptional button').click()
    assert 'Selected writes · 2, 4.' in written.inner_text()
    written.get_by_text('Eight',exact=True).click()
    assert '8 possible write histories' in written.inner_text()
    written.get_by_text('Later 1',exact=True).click()
    assert 'Last write could be at · 5' in written.inner_text()
    get('#writeFigure input').last.fill('-1101')
    assert 'No history fits' in written.inner_text()
    for route,selector in [('occasion','.oeReplies'),('messages','.oeChoose'),('starts','.orderGrid'),('writes','.oeOptional'),
                           ('pairs','.pairChoices'),('blanks','.blankSheet'),('copies','.hypothesis')]:
        get('[data-example="'+route+'"]').first.click()
        frame=page.frame_locator('#interactive iframe')
        frame.locator(selector).first.wait_for(state='visible')
        if route=='writes':
            frame.locator('.oeOptional button').click()
            assert 'Selected writes · 2, 4.' in frame.locator('.oeResult').inner_text()
        if route=='starts':
            shot('embedded')
            with page.expect_download() as doc:
                frame.get_by_role('button',name='Save this comparison').click()
            record=json.loads(Path(doc.value.path()).read_bytes())
            assert record['rules']==DB['logic'] and record['comparison']['minimumCycle']==4
        get('#leave').click()
    assert not errors,errors
    page.close()


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--screens',type=Path)
    parser.add_argument('--widths',type=int,nargs='+',default=[1280,375,320,768,900])
    args=parser.parse_args()
    if args.screens:args.screens.mkdir(parents=True,exist_ok=True)
    with sync_playwright() as pw:
        browser=pw.chromium.launch(executable_path=which('chromium'),headless=True)
        for w in args.widths:
            illustrated(browser,w,args.screens)
            for flag in (False,True):
                exercise(browser,w,args.screens,flag)
            print(w,'px original and changed evidence passed',flush=True)
        browser.close()
