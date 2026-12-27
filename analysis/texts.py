"""Run from repository root with Python 3. Rebuild the offline reader from the frozen register and supplement."""
import csv,json,subprocess
from pathlib import Path
subprocess.run(['sha256sum','--quiet','-c','frozen.sha256'],check=True)
d=Path('docs/texts')
def read(file):
 with open(file,encoding='utf8') as f:return list(csv.DictReader(f))
old=read('docs/data/passages.csv')
new=read(d/'additions.csv')
assert len(old)==600 and len(new)==90
r=old+new
assert all(x['text'] and x['translation'] and x['edition'].startswith('https://') for x in r)
with open(d/'register.csv','w',encoding='utf8') as f:
 w=csv.writer(f);w.writerow(['id','layer',*r[0]])
 for i,x in enumerate(r,1):
  w.writerow([i,'atlas' if i<=542 else 'project witness' if i<=581 else 'parallel extract' if i<=600 else 'commentary' if i>=670 and i!=679 else 'additional text',*x.values()])
data=json.dumps([list(x.values()) for x in r],ensure_ascii=False).replace('</','<\\/')
(d/'index.html').write_text(Path('analysis/texts.html').read_text().replace('%%ROWS%%',data))
