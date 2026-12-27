"""Run from repository root with Python 3. Rebuild the offline reader from the frozen register and supplement."""
import csv,json,subprocess,html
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
subprocess.run(['sha256sum','--quiet','-c','texts-frozen.sha256'],check=True)
scope=read(d/'coverage.csv')
clues=read(d/'clues.csv')
assert len(scope)==6 and len(clues)==92
assert [int(x['id']) for x in clues]==list(range(691,783))
assert [list(x.values())[2:] for x in read(d/'register.csv')]==[list(x.values()) for x in r]
body=''.join(f'<tr><td><a href="#group-{j}">{html.escape(t["Category"])}</a></td><td>{html.escape(t["Texts covered"])}</td></tr>' for j,t in enumerate(scope,1))
part=Path('analysis/coverage.html').read_text().replace('%%SCOPE%%',body)
for x in clues:
 assert x['text'] and x['translation'] and x['edition'].startswith('https://')
 r.append({k:x[k] for k in old[0]})
with open(d/'combined.csv','w',encoding='utf8') as f:
 w=csv.writer(f);w.writerow(['id','layer',*r[0]])
 for i,x in enumerate(r,1):
  w.writerow([i,'new commentary' if i>=772 else 'new passage' if i>690 else 'atlas' if i<=542 else 'project witness' if i<=581 else 'parallel extract' if i<=600 else 'commentary' if i>=670 and i!=679 else 'additional text',*x.values()])
data=json.dumps([list(x.values()) for x in r],ensure_ascii=False).replace('</','<\\/')
(d/'index.html').write_text(Path('analysis/texts.html').read_text().replace('%%COVERAGE%%',part).replace('%%ROWS%%',data))
