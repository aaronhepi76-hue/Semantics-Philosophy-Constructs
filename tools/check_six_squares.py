"""Optional offline browser check. Requires Playwright and Chromium.

From the root run python3 -B tools/check_six_squares.py. Recompute all
4 grants x 2 starts x 729 = 5,832 mark answers
per width. Verify key changes in the visible explanation separately.
"""
from playwright.sync_api import sync_playwright
from pathlib import Path
import json
from shutil import which
base = Path(__file__).resolve().parents[1]
root = base / "experiments/open-camera/evidence"
expected=json.loads((root/"six_reference.json").read_text())["maps"]
with sync_playwright() as driver:
    b=driver.chromium.launch(executable_path=which('chromium'),headless=True)
    for width in [1040,390,320,768]:
        p=b.new_page(viewport=dict(width=width,height=1000))
        p.route('**/*',lambda route:route.abort())
        errors=[]
        p.on('pageerror',lambda e:errors.append(str(e)))
        p.set_content((base/"reports/camera-edges/Six-squares.html").read_text())
        p.set_default_timeout(5000)
        def check():
            assert not errors,errors
            assert p.evaluate("""()=>document.documentElement.scrollWidth<=innerWidth &&
            [...document.querySelectorAll('main,figure,button,td,.panel,summary')].every(x=>x.scrollWidth<=x.clientWidth+2)"""),width
        check()
        for grant in ["36","4","6"]:
            p.select_option('select',grant)
            p.click('[data-set="122111"]')
            check()
            assert p.locator(".closed").count()==1
            p.click('[data-set="100111"]')
            assert p.locator('.closed').count()==1
            for pos in (0,3,4,5):
                cell=p.locator('#latest button').nth(pos)
                cell.click()
                assert p.locator('.closed').count()==0
                cell.click()
                assert p.locator('.closed').count()==0
                cell.click()
                assert p.locator('.closed').count()==1
            p.click('[data-set="000000"]')
            assert p.locator('.closed').count()==0
            check()
            for i,label in enumerate("AB"):
                ans=p.evaluate("""i=>Array.from({length:729},(_,n)=>arrive(pre[i],pixels.map(j=>Math.floor(n/3**j)%3)))""",i)
                assert ans==expected[grant+'-'+label]
        p.select_option('select','84')
        exp=json.loads((root/"reader_control.json").read_text())["third"]["masks_both_films"]
        for i in [0,1]:
            assert p.evaluate("""i=>Array.from({length:729},(_,n)=>arrive(pre[i],pixels.map(j=>Math.floor(n/3**j)%3)))""",i)==exp
        p.click('[data-set="122111"]')
        assert p.locator(".closed").count()==0
        assert not p.is_visible('#twoOnly')
        check()
        for g in ('4','6','36','84'):
            p.select_option("select",g)
            assert p.evaluate("""()=>{
              for(let n=0;n<729;n++){
                state=pixels.map(j=>Math.floor(n/3**j)%3);draw();
                const original=state.join("")==="122111", extra=$("grant").value==="84", blocked=state[1]===1;
                if(!$("original").hidden!==original||$("twoOnly").hidden!==extra)return false;
                if(!state[1]&&!$("replacement").textContent.includes("unmeasured"))return false;
                if(blocked&&!$("replacement").textContent.includes("now dark"))return false;
                const lost=!extra&&!blocked&&[0,3,4,5].every(j=>state[j]===1);
                if(document.querySelectorAll(".closed").length!==(blocked?2:lost?1:0))return false;
                if($("verdict").textContent.includes("needs a different light")!==(lost&&state[1]===2))return false;
              }
              return true;
            }"""
            )
        p.select_option('select','36')
        p.click('[data-set="122111"]')
        p.locator("summary").nth(1).click()
        p.locator("summary").nth(2).click()
        check()
        print(width, 'passed')
        p.close()
    b.close()
