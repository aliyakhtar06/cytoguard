from pathlib import Path
import shutil
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=shutil.which('chromium') or None,headless=True,args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1280,'height':1000})
    errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
    html=(root/'index.html').read_text()
    for name in ('model.js','audit-data.js','app.js','enhancements.js'):
        html=html.replace(f'<script src="{name}"></script>', '<script>'+ (root/name).read_text()+'</script>')
    page.set_content(html)
    check=page.evaluate('''() => {const M=MODEL,A=Cytoguard,R=M.result; return {n:M.cases.length,error:Math.max(...M.cases.map(c=>Math.abs(A.score(c.x).p-c.p))),policies:[[.5,.5],[R.low,R.low],[R.low,R.high]].map(([a,b])=>A.evaluate(a,b)),expected:R.policies}}''')
    assert check['error']<1e-12 and check['policies']==check['expected']
    for case,expected in [('17','DEFER'),('66','LOWER-SCORE')]:
        page.select_option('#case',case);page.click('#run');assert expected in page.locator('#prediction').inner_text();page.click('#reveal');assert 'malignant' in page.locator('#ref').inner_text()
    assert page.locator('#matrix button').count()==114
    for policy,miss,fp,review in [('0',4,0,0),('1',1,3,0),('2',1,0,6)]:
        page.select_option('#policy',policy)
        assert page.locator('.cell.miss').count()==miss
        assert page.locator('.cell.falsepositive').count()==fp
        assert page.locator('.cell.review').count()==review
    page.locator('#matrix button').nth(65).click()
    assert '066' in page.locator('#gridinfo').inner_text()
    assert '0.0220' in page.locator('#caltext').inner_text()
    page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert not errors, errors
    print(f"PASS: {check['n']} case scores, all 114 benchmark score/label comparisons, two case interactions; max error {check['error']:.3g}")
    browser.close()
