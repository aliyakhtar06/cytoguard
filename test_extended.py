"""Functional checks for the enhanced research workstation."""
import json, shutil, time, csv
from pathlib import Path
from playwright.sync_api import sync_playwright
P=Path(__file__).resolve().parent
A=json.loads((P/'audit.json').read_text())
assert A['checks']['split_disjoint'] and A['checks']['scaler_training_mean_matches']
assert A['checks']['duplicate_rows']==0 and A['checks']['missing']==0
assert A['binary_threshold']==.2 and A['policies'][3]['cost']==16
assert len(A['capacity'])==9 and len(A['cost'])==60 and len(A['review_scenarios'])==15
assert len(A['seed_results'])==20 and len(A['calibration']['bins'])==10
assert sum(b['n'] for b in A['calibration']['bins'])==114
assert all(s['tp']+s['tn']+s['fn']+s['fp']+s['review']==114 for s in A['policies'])
assert len(list(csv.DictReader((P/'case_results.csv').open())))==114
passed=[]
def check(label,condition):
 assert condition,label
 passed.append(label)
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path=shutil.which('chromium') or None,headless=True,args=['--no-sandbox']);ctx=browser.new_context(viewport={'width':1440,'height':900},offline=True,accept_downloads=True);page=ctx.new_page();errors=[]; external=[]
 page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda r:external.append(r.url) if r.url.startswith(('https:','http:')) else None)
 page.set_content((P/'standalone.html').read_text());page.wait_for_selector('#capacity-result');
 check('all 114 feature vectors bundled',page.locator('#case option').count()==114)
 check('all 114 grid tiles',page.locator('#matrix button').count()==114)
 check('six queue buttons',page.locator('#queue-list button').count()==6)
 for i,fn,fp,rv in [('0',4,0,0),('1',1,3,0),('2',1,0,6)]:
  page.select_option('#policy',i)
  check(f'policy {i} miss count',page.locator('.cell.miss').count()==fn);check(f'policy {i} false positive count',page.locator('.cell.falsepositive').count()==fp);check(f'policy {i} review count',page.locator('.cell.review').count()==rv)
 check('dynamic coverage 94.7%',page.locator('#coverage').inner_text()=='94.7%')
 check('miss rate denominator 42',page.locator('#miss-rate').inner_text()=='2.4');check('review rate denominator 114',page.locator('#review-rate').inner_text()=='5.3')
 page.select_option('#grid-filter','review');check('highlight review',page.locator('.cell.review').first.evaluate('e=>e.style.opacity')=='1');check('dim non-review',page.locator('.cell.correct').first.evaluate('e=>e.style.opacity')=='0.23')
 page.locator('#matrix button').nth(16).click();page.click('#inspect-selected');check('case link selection',page.input_value('#case')=='17');check('real inference', '0.4235' in page.locator('#prediction').inner_text());check('reference initially concealed',page.locator('#ref').inner_text()=='');page.click('#reveal');check('reveal reference','malignant' in page.locator('#ref').inner_text());check('all features explained',page.locator('#all-factors tr').count()==30);check('signed top terms',page.locator('.factorbar').count()==4)
 page.click('#acknowledge');check('queue acknowledgement','1 of 6' in page.locator('#queue-status').inner_text());check('repeat acknowledgement prevented',page.locator('#acknowledge').is_disabled());check('review does not change inference','DEFER' in page.locator('#prediction').inner_text());check('review does not change benchmark',page.locator('.cell.review').count()==6)
 with page.expect_download() as dl:page.click('#export-case')
 audit=json.loads(Path(dl.value.path()).read_text());check('audit JSON has 30 features',len(audit['features'])==30);check('audit JSON actual score',abs(audit['score']-.4234850617892776)<1e-12);check('audit JSON is research-only',audit['research_only'] and audit['acknowledged']);check('audit JSON reference correct',audit['reference']==1)
 page.select_option('#case','66');check('case change clears stale reference',page.locator('#ref').inner_text()=='');check('case change disables export',page.locator('#export-case').is_disabled());page.click('#run');page.click('#reveal');check('residual miss remains visible','LOWER-SCORE' in page.locator('#prediction').inner_text() and 'malignant' in page.locator('#ref').inner_text());check('nondeferred case cannot be acknowledged',page.locator('#acknowledge').is_disabled())
 page.click('#queue-reset');check('queue reset','0 of 6' in page.locator('#queue-status').inner_text())
 with page.expect_download() as dl:page.click('#export-cases')
 check('CSV export rows',len(list(csv.DictReader(Path(dl.value.path()).open())))==114)
 check('cost tie exposed','Binary 0.20 and Deferral' in page.locator('#cost-note').inner_text());page.fill('#cost-review','3');check('higher review cost reverses tie','Lowest assumed cost: Binary 0.20.' in page.locator('#cost-note').inner_text());page.click('#cost-reset');check('cost reset',page.input_value('#cost-review')=='1')
 page.select_option('#capacity','0');check('zero cap no review','Test: 0/114' in page.locator('#capacity-result').inner_text());page.select_option('#capacity','2');check('5 percent cap exceeds on test','Test: 6/114' in page.locator('#capacity-result').inner_text())
 page.select_option('#review-sensitivity','0');check('review sensitivity zero','4.00 of 42' in page.locator('#review-scenario').inner_text());page.select_option('#review-sensitivity','1');check('perfect sensitivity hypothetical','1.00 of 42' in page.locator('#review-scenario').inner_text());page.select_option('#review-specificity','0.5');check('imperfect review specificity','1.50 of 72' in page.locator('#review-scenario').inner_text())
 check('all bins present',page.locator('#calibration-bins tbody tr').count()==10);check('all split rows present',page.locator('#seed-table tbody tr').count()==20);check('noise rows',page.locator('#noise-table tbody tr').count()==4);check('ablation rows',page.locator('#block-table tbody tr').count()==4);check('bootstrap interval visible','4,000' in page.locator('#bootstrap-text').inner_text());check('no external network request',not external)
 check('numeric equivalence',page.evaluate('Math.max(...MODEL.cases.map(c=>Math.abs(Cytoguard.score(c.x).p-c.p)))')<1e-12)
 check('exact inclusive boundary',page.evaluate('Cytoguard.decision(.2,.2,.5)===-1 && Cytoguard.decision(.5,.2,.5)===1 && Cytoguard.decision(.199999,.2,.5)===0'))
 check('invalid feature vectors rejected',page.evaluate('''()=>[null,[],Array(30).fill(NaN),Array(30).fill(Infinity),Array(30).fill("1")].every(x=>{try{Cytoguard.score(x);return false}catch{return true}})'''))
 check('all grid buttons accessible names',page.locator('#matrix button[aria-label]').count()==114)
 for w in [390,768,1024,1440]:
  page.set_viewport_size({'width':w,'height':844});check(f'no page horizontal overflow at {w}px',page.evaluate('document.documentElement.scrollWidth<=innerWidth'))
 check('reference matrix contains six rows',page.locator('#reference-matrix tbody tr').count()==6)
 check('score scale alignment',page.evaluate('''()=>{const t=document.querySelector('.ticks');const a=t.getBoundingClientRect();const b=t.children[1].getBoundingClientRect();const c=t.children[2].getBoundingClientRect();return Math.abs(b.x+b.width/2-a.x-.2*a.width)<1&&Math.abs(c.x+c.width/2-a.x-.5*a.width)<1}'''))
 check('no uncaught browser errors',not errors);browser.close()
(P/'test_report.json').write_text(json.dumps({'count':len(passed),'passed':passed,'browser':'Chromium','offline':True},indent=2)+'\n')
print('PASS',len(passed),'extended checks')
