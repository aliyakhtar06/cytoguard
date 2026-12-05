from pathlib import Path
import json, hashlib, zipfile, sys
P=Path(__file__).resolve().parent
html=(P/'index.html').read_text()
for name in ('model.js','audit-data.js','app.js','enhancements.js'):
 html=html.replace(f'<script src="{name}"></script>',f'<script>\n{(P/name).read_text()}\n</script>')
(P/'standalone.html').write_text(html)
(P.parent/'cytoguard-competition.html').write_text(html)
files=sorted(f for f in P.iterdir() if f.is_file() and f.name not in {'SHA256SUMS.txt','enhance.py'})
(P/'SHA256SUMS.txt').write_text(''.join(hashlib.sha256(f.read_bytes()).hexdigest()+'  '+f.name+'\n' for f in files))
with zipfile.ZipFile(P.parent/'cytoguard-competition-repository.zip','w',zipfile.ZIP_DEFLATED) as z:
 for f in files+[P/'SHA256SUMS.txt']:z.write(f,f.name)
print('Packaged',len(files)+1,'files')
