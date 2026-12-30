"""Optional browser check. Requires Chromium and Python Playwright.

Exercise all 32 film settings and both payload orders at each width.
Compare every displayed path with independent physical calculations in
reader.json. No network, live input or saved session data.
"""
from pathlib import Path
from playwright.sync_api import sync_playwright
from shutil import which
import argparse
import json

base = Path(__file__).resolve().parents[1]
page_html = (base / 'reports/field-of-view/Which-way.html').read_text()
truth = json.loads((base / 'experiments/field-of-view/evidence/reader.json').read_text())
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--screens', type=Path)
options = parser.parse_args()
if options.screens:
    options.screens.mkdir(parents=True, exist_ok=True)
with sync_playwright() as driver:
    browser = driver.chromium.launch(executable_path=which('chromium'), headless=True)
    for width in (390, 1040, 320, 570):
        p = browser.new_page(viewport=dict(width=width, height=1120))
        p.route('**/*', lambda route: route.abort())
        errors = []
        p.on('pageerror', lambda e: errors.append(str(e)))
        p.set_content(page_html)
        p.set_default_timeout(4500)
        if options.screens:
            p.screenshot(path=options.screens / f'first-{width}.png')
        p.click('[data-mode=bright]')
        assert p.inner_text('#inc') == "Can receive from 2"
        assert "a decrease" in p.inner_text('#compare')
        p.click('#new')
        assert p.inner_text('#outneed') == 'Required at 0.'
        assert 'Only 1 can supply' in p.inner_text('#reason')
        p.click('#new')
        p.click('#swap')
        assert "an increase" in p.inner_text('#compare')
        p.click('#reset')
        p.click('#old')
        p.click('#new')
        assert p.inner_text('#outneed') == 'No one path required.'
        assert p.inner_text('#incneed') == 'Required from 3.'
        if options.screens:
            p.screenshot(path=options.screens / f'extras-{width}.png')
        p.select_option('#k', '3')
        p.click('[data-mode=crop]')
        p.click('[data-mode=missing]')
        p.click('#reset')
        assert p.inner_text('#out') == 'Can reach 2'
        states = p.evaluate("""list=>list.flatMap(q=>[false,true].map(swap=>{
          state={mode:q.mode,k:q.k,old:q.old,new:q.new,swap};
          by("k").value=q.k;
          const m=render();
          return [m.edges,by('compare').textContent,
            [...document.querySelectorAll('#diagram svg path[marker-end]')].map(
                e=>[e.getAttribute('marker-end'),e.getAttribute('d')]),
            document.documentElement.scrollWidth<=innerWidth &&
            [...document.querySelectorAll('main,figure,.answer,button,summary')].every(
               e=>e.scrollWidth<=e.clientWidth+2)];
        }))""", truth)
        assert not errors and len(states) == 64, errors
        for i, (edges, comparisons, drawn, fits) in enumerate(states):
            target = truth[i//2]
            assert edges == target["edges"], (target, edges)
            assert len(edges) == len(drawn)
            for (a, b, forced), (marker, track) in zip(edges, drawn):
                assert marker == ('url(#yes)' if forced else 'url(#may)')
                start, sy, end, ey = track.split()
                # Each arrow begins at an earlier box and ends on the
                # later side. Verify the column at each end independently.
                assert int(sy) == 112 and int(ey) == 219
                assert abs(int(start.removeprefix('M'))-(38+74*a)) <= 20
                assert abs(int(end.removeprefix('L'))-(38+74*b)) <= 20
            assert fits, (width, target)
            values = (0, 3, 1, 4) if i%2 else (0, 1, 3, 4)
            messages = []
            for a, b, required in edges:
                if b == 2:
                    term = 'an increase' if values[a] < 2 else 'a decrease'
                    messages.append(f'From {a}, {values[a]} → 2 is {term}.')
            assert ' '.join(messages) == comparisons
        print(width, "pixels. All 64 states matched.")
        p.close()
    browser.close()
