from pathlib import Path
import subprocess,time,wave,shutil,os
from playwright.sync_api import sync_playwright
P=Path(__file__).resolve().parent; T=P/'_record';T.mkdir(exist_ok=True)
segments=[('A breast cytology classifier can miss a malignant record while giving a low score. Cytoguard asks when it should defer rather than force a label.','intro'),('On 114 held-out records, the conventional threshold misses four malignant labels. Lowering the threshold misses one but produces three false positives.','compare'),('Deferral also misses one, avoids those three false positives and sends six cases for simulated review. Each square is a real test record.','defer'),('Case seventeen has a score of zero point four two three five. The browser calculates it from thirty features. The reference label is malignant.','case'),('The contributions describe the model, not biological causes. Acknowledging review does not diagnose the case or change the benchmark.','queue'),('Case sixty-six is the remaining missed malignant record. A low score must not be treated as reassurance.','miss'),('Both alternatives cost sixteen assumed units. Increase the review cost and the lower binary threshold becomes preferable. These are not clinical costs.','cost'),('A five percent validation review cap still produces six reviews on test data. Human review can also make mistakes.','capacity'),('Across twenty overlapping splits, missed labels fell in nine, but cost increased in nine. We have not proved clinical benefit.','stress'),('Cytoguard uses archived data only. Source code, model weights, tests and case-level results are included for independent reproduction.','end')]
for i,(s,_) in enumerate(segments):subprocess.run(['espeak','-v','en-gb','-s','165','-w',str(T/f'{i}.wav'),s],check=True)
durations=[]
for i in range(len(segments)):
 with wave.open(str(T/f'{i}.wav')) as w:durations.append(w.getnframes()/w.getframerate()+.7)
for i,d in enumerate(durations):subprocess.run(['ffmpeg','-loglevel','error','-y','-i',str(T/f'{i}.wav'),'-af','apad','-t',str(d),str(T/f'{i}-pad.wav')],check=True)
(T/'concat.txt').write_text(''.join(f"file '{i}-pad.wav'\n" for i in range(len(segments))))
subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i',str(T/'concat.txt'),str(T/'narration.wav')],check=True)
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path=shutil.which('chromium'),headless=False,args=['--no-sandbox','--kiosk','--disable-infobars','--no-first-run','--window-size=1440,900'])
 page=browser.new_page(viewport={'width':1440,'height':900});page.set_content((P/'standalone.html').read_text());page.wait_for_selector('#capacity-result');page.evaluate('''() => {const c=document.createElement('div');c.id='video-caption';c.style='position:fixed;bottom:0;left:0;right:0;background:#10262e;color:#fff;padding:12px 50px;font:19px/1.35 Arial;z-index:99999;text-align:center;min-height:60px;pointer-events:none';document.body.append(c); const d=document.createElement('div');d.className='cursor-demo';d.style.display='block';document.body.append(d);document.addEventListener('mousemove',e=>{d.style.left=e.clientX-8+'px';d.style.top=e.clientY-8+'px'});document.querySelector('main').style.paddingBottom='100px';}''')
 page.select_option('#policy','0');page.wait_for_timeout(400)
 rec=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','x11grab','-draw_mouse','0','-framerate','20','-video_size','1440x900','-i',os.environ['DISPLAY'],'-c:v','libx264','-preset','ultrafast','-crf','23','-pix_fmt','yuv420p',str(T/'screen.mp4')],stdin=subprocess.PIPE)
 start=time.monotonic()
 def move(sel):
  loc=page.locator(sel).first;loc.scroll_into_view_if_needed();b=loc.bounding_box();page.mouse.move(b['x']+b['width']/2,b['y']+b['height']/2,steps=12)
 def click(sel):move(sel);page.locator(sel).first.click()
 def select(sel,value):move(sel);page.select_option(sel,value)
 def scroll(sel):page.locator(sel).evaluate('(e)=>e.scrollIntoView({behavior:"smooth",block:"start"})');page.wait_for_timeout(650)
 for i,(text,action) in enumerate(segments):
  page.evaluate('(s)=>document.getElementById("video-caption").textContent=s',text)
  if action=='intro':scroll('#benchmark')
  elif action=='compare':select('#policy','0');page.wait_for_timeout(2600);select('#policy','1')
  elif action=='defer':select('#policy','2');select('#grid-filter','review');page.wait_for_timeout(800);click('#matrix button:nth-child(17)')
  elif action=='case':click('#inspect-selected');page.wait_for_timeout(1100);click('#reveal')
  elif action=='queue':click('#acknowledge');page.wait_for_timeout(500);scroll('#review-queue')
  elif action=='miss':select('#case','66');click('#run');click('#reveal')
  elif action=='cost':scroll('#workload');page.wait_for_timeout(2100);move('#cost-review');page.fill('#cost-review','3')
  elif action=='capacity':select('#capacity','2');page.wait_for_timeout(1600);scroll('#review-scenario');select('#review-sensitivity','0.75')
  elif action=='stress':scroll('#stress-test');page.wait_for_timeout(2100);scroll('#seed-plot')
  elif action=='end':scroll('#methods')
  print(i,action,flush=True);deadline=start+sum(durations[:i+1]);page.wait_for_timeout(max(0,int((deadline-time.monotonic())*1000)))
 rec.stdin.write(b'q\n');rec.stdin.flush();rec.wait(timeout=20);browser.close()
OUT=P.parent/'cytoguard-competition-demo.mp4';subprocess.run(['ffmpeg','-loglevel','error','-y','-i',str(T/'screen.mp4'),'-i',str(T/'narration.wav'),'-c:v','libx264','-preset','fast','-crf','22','-c:a','aac','-b:a','128k','-movflags','+faststart','-shortest',str(OUT)],check=True)
(P/'DEMO_SCRIPT.txt').write_text('Synthetic English narration; continuous Chromium capture with scripted interactions.\n\n'+'\n\n'.join(s for s,_ in segments)+'\n')
print(OUT,sum(durations))
