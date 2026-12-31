"""Offline interface tests. Exercise only the reader, never an experiment."""
from pathlib import Path
from shutil import which
import argparse
import json
from playwright.sync_api import sync_playwright

FOLDER=Path(__file__).resolve().parent
HTML=FOLDER.parents[1]/'reports/ada-as-a-whole/Trace.html'
DB=json.loads((FOLDER/'edition.json').read_bytes())


def inspect(page,width,screens):
    errors=[]
    net=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:net.append(r.url))
    page.route('**/*',lambda r:r.abort())
    page.set_default_timeout(5000)
    page.set_content(HTML.read_text(encoding='utf-8'))
    page.evaluate("document.fonts.ready")
    assert not errors,errors
    small=width<=800
    loc=page.locator
    click=page.click
    def shot(name):
        if screens and width in (1280,375):
            page.screenshot(path=screens/f'{name}-{width}.png')
    def fits():
        width_check=page.evaluate("document.documentElement.scrollWidth<=innerWidth")
        assert width_check,(width,loc('h1').inner_text(),page.evaluate("document.documentElement.scrollWidth"))
    def pick(key):
        if small:click('#browse')
        index=next(i for i,c in enumerate(DB['cases']) if c['id']==key)
        loc('#cases button').nth(index).click()
        assert loc('h1').inner_text()==DB['cases'][index]['title']
        assert not page.evaluate("document.getElementById('main').inert")
    def tab(name):
        loc('#tabs button').get_by_text(name,exact=True).click()
    def shows(part):
        assert part in loc('#answer').inner_text(),(part,loc('#answer').inner_text())
    fits()
    shows('two answers')
    shot('start')
    click('#guide')
    fits()
    page.keyboard.press('Escape')
    assert not loc('dialog').is_visible()
    assert loc('#cases button').count()==len(DB['cases'])
    if small:click('#browse')
    loc('#find').fill('100110')
    assert loc('#cases button').count()>=1
    loc('#find').fill('4K')
    assert loc('#indexList .study').count()>=1
    loc('#indexList .study').first.click()
    page.keyboard.press('Escape')
    loc('#find').fill('')
    if small:click('#done')
    if width in [375,1280]:
        for c in DB['cases']:
            pick(c['id'])
            fits()
            for title in ['Trace','Sources','Records','Question']:
                tab(title)
                if title=='Trace' and not c.get('modes'):
                    assert loc('.check').count()==len(c['checks'])
                if title=='Records':
                    assert loc('tbody tr').count()==len(c['rows'])
                fits()
        pick('arrival')
        tab('Trace')
        loc('details.check').nth(3).locator('summary').click()
        page.get_by_text('shuffled · Restored histories',exact=False).first.click()
        loc('#modal .primary').click()
        assert loc('.check .badge.open').count()==1
        shot('receipt')
        loc('#answer button').get_by_text('Restore rows',exact=False).click()
        assert loc('.check .badge.open').count()==0
    pick('partners')
    tab('Records')
    loc('tbody td button').first.click()
    assert 'SHA-256' in loc('#modal').inner_text()
    click('#modal .primary')
    shows('open')
    assert loc('tbody td button').first.inner_text()=='Withheld'
    click('#save')
    remark='My alternative <button>keep this as plain text</button>'
    loc('#comment').fill(remark)
    with page.expect_download() as d:
        page.get_by_text('Save question',exact=True).click()
    data=d.value.path().read_bytes()
    assert json.loads(data)['note']==remark
    click('#mast .link')
    shows('two answers')
    loc('#file').set_input_files(dict(name='review.json',mimeType='application/json',buffer=data))
    loc('#alert').get_by_text('Rechecked',exact=False).wait_for()
    shows('open')
    click('#save')
    assert loc('#comment').input_value()==remark
    with page.expect_download() as d:
        page.get_by_text('Download trace',exact=True).click()
    assert b'"withheld": true' in d.value.path().read_bytes()
    bad=json.loads(data)
    bad['logic']='tampered'
    loc('#file').set_input_files(dict(name='bad.json',mimeType='application/json',buffer=json.dumps(bad).encode()))
    loc('#alert').get_by_text('unchanged',exact=False).wait_for()
    shows('open')
    pick('camera')
    page.get_by_text('Try spacing alone',exact=True).click()
    shows('two answers')
    page.get_by_text('Use five-row extract',exact=True).click()
    shows('One table')
    page.get_by_text('Challenge with excluded rows',exact=True).click()
    assert '(506, 457)' in loc('#modal').inner_text()
    page.keyboard.press('Escape')
    shows('One table')
    page.get_by_text('Use all 95 rows',exact=True).click()
    shows('two answers')
    page.get_by_text('New question · compare two copies',exact=False).click()
    assert '0 of 2' in loc('#body').inner_text()
    assert '2 of 4' in loc('#body').inner_text()
    pick('packet')
    shows('two answers')
    pick('rail')
    page.get_by_text('Hide both empty references',exact=True).click()
    assert loc('.hypothesis').count()==3
    assert '30 of 64' in loc('#body').inner_text()
    assert '0 of 9' in loc('#body').inner_text()
    assert '0 of 1' in loc('#body').inner_text()
    assert 'Every pair' in loc('#body').inner_text()
    tab('Gaps')
    fits()
    shot('gaps')
    click('#mast .link')
    loc('#outcome').select_option('out')
    shows('One table')
    loc('.chips button').get_by_text('Second destination').click()
    assert loc('#body .permission.later').count()==1
    loc('.chips button').get_by_text('Second destination').click()
    tab('Gaps')
    page.get_by_text('Hide both empty references',exact=True).click()
    assert '36 of 64' in loc('#body').inner_text()
    assert '1 of 9' in loc('#body').inner_text()
    assert '1 of 1' in loc('#body').inner_text()
    tab('Question')
    assert loc('#outcome').input_value()=='out'
    pick('return')
    tab('Trace')
    assert loc('.check .badge.open').count()==0
    pick('access')
    tab('Plan')
    assert 'depends on the first' in loc('.planResult h3').inner_text()
    shot('plan')
    loc('#body .chips button').get_by_text('Entry sent',exact=True).click()
    assert 'No plan' in loc('.planResult h3').inner_text()
    loc('#body .chips button').get_by_text('3 readings',exact=True).click()
    assert 'fixed in advance' in loc('.planResult h3').inner_text()
    fits()
    page.get_by_text('Bring back all nine records',exact=True).click()
    assert 'fall short' in loc('.planResult h3').inner_text()
    shows('two answers')
    if small:click('#browse')
    click('#formula')
    assert '2 possible messages' in loc('#modal').inner_text()
    shot('proofs')
    assert loc('.dots button[aria-pressed=true]').count()==3
    loc('.dots button[aria-pressed=true]').first.click()
    assert 'Select 1 more' in loc('#modal').inner_text()
    loc('.dots button[aria-pressed=false]').last.click()
    assert loc('.block.chosen').count()==1
    page.get_by_text('Read everything',exact=True).click()
    assert '3 possible messages' in loc('#modal').inner_text()
    assert loc('#dialog').evaluate("e=>e.scrollWidth<=e.clientWidth+1")
    page.keyboard.press('Escape')
    if small:click('#done')
    pick('uses')
    tab('Keep')
    shows('4 messages')
    shows('2 messages')
    fits()
    shot('keep')
    loc('#body .chips button').get_by_text('0',exact=True).click()
    shows('would fail')
    loc('#body .chips button').get_by_text('1',exact=True).click()
    page.get_by_text('Check all 5,832 archived rows',exact=True).click()
    shows('23 messages')
    shows('15 messages')
    fits()
    shot('whole')
    page.get_by_text('Why can’t a smaller message work?',exact=True).click()
    page.get_by_text('Show the rows behind every comparison',exact=True).click()
    assert 'lines 2' in loc('.tableNotes').inner_text().splitlines()[0]
    assert len(loc('.tableNotes').inner_text().splitlines())==345
    tab('Records')
    loc('tbody input').first.uncheck()
    tab('Keep')
    shows('selection is still')
    loc('#answer button').get_by_text('Restore rows',exact=False).click()
    shows('23 messages')
    page.get_by_text('Return to the 16 selected rows',exact=True).click()
    loc('#role-usedL').select_option('')
    shows('2 messages')
    loc('#role-usedL').select_option('uses')
    shows('4 messages')
    pick('switches')
    shows('clash')
    shot('switches')
    tab('Records')
    loc('tbody input').first.uncheck()
    shows('meet every')
    loc('tbody input').first.check()
    shows('clash')
    tab('Question')
    page.get_by_text('One reader gets both',exact=True).click()
    shows('meet every')
    shows('only table')
    page.get_by_text('New question · can one set',exact=False).click()
    assert 'Some rule still fits' in loc('#modal').inner_text()
    assert 'particular settings on display cannot extend' in loc('#modal').inner_text()
    shot('extend')
    page.keyboard.press('Escape')
    fits()
    if small:click('#browse')
    click('#customize')
    loc('#tableData').fill('Row|Value|Result\nA|x|y\nB|z')
    page.get_by_text('Compare my rows',exact=True).click()
    assert 'Line 3' in loc('#table-error').inner_text()
    txt='Row|Value|Result\nA|00|<b id="made">plain text</b>\nB|0|–'
    loc('#tableData').fill(txt)
    shot('paste')
    page.get_by_text('Compare my rows',exact=True).click()
    shows('One table')
    assert not loc('#made').count()
    tab('Trace')
    assert '1 separated' in loc('.direct').inner_text()
    loc('.pairsteps summary').first.click()
    loc('.pairsteps button').first.click()
    assert 'Supplied table' in loc('#modal').inner_text()
    loc('#modal .primary').click()
    shows('open')
    click('#save')
    with page.expect_download() as dl:
        page.get_by_text('Save question',exact=True).click()
    content=dl.value.path().read_bytes()
    assert '<b id="made">' in json.loads(content)['source']
    pick('partners')
    loc('#file').set_input_files(dict(name='table.json',mimeType='application/json',buffer=content))
    loc('#alert').get_by_text('Rechecked the table',exact=False).wait_for()
    shows('open')
    tab('Sources')
    assert loc('.tableNotes').count()==1
    assert not loc('#made').count()
    fits()
    if small:click('#browse')
    click('#customize')
    page.get_by_text('Example · three senses',exact=True).click()
    page.get_by_text('Use this table',exact=True).click()
    tab('Keep')
    shows('2 messages')
    page.get_by_text('Why can’t a smaller message work?',exact=True).click()
    assert 'Every pair can share' in loc('#body').inner_text()
    loc('#body .chips button').get_by_text('3',exact=True).click()
    shows('can be constant')
    fits()
    assert not errors and not net,(errors,net)
    print(f'{width}px passed',flush=True)

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--screens',type=Path)
    parser.add_argument('--widths',type=int,nargs='+',default=[1280,375,320,768,900])
    opts=parser.parse_args()
    if opts.screens:opts.screens.mkdir(parents=True,exist_ok=True)
    with sync_playwright() as pw:
        br=pw.chromium.launch(headless=True,executable_path=which('chromium'))
        for w in opts.widths:
            page=br.new_page(viewport={'width':w,'height':882},offline=True)
            inspect(page,w,opts.screens)
            page.close()
        br.close()

if __name__=='__main__':
    main()
