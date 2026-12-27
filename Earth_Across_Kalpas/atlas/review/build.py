"""Join the contextual assessment to the immutable text by record ID."""
import csv,json,hashlib
from pathlib import Path
here=Path(__file__).resolve().parent
source=here.parent/'texts/combined.csv'
assert hashlib.sha256(source.read_bytes()).hexdigest()=='aab152f1c712e9f502edc3e9fea3acd11fe083fd5224d712681cc1f16a977488'
questions=[s.split('. ',1)[1] for s in (here.parent/'METHODOLOGY.md').read_text().strip().split('\n\n')[-1].splitlines()]
assert len(questions)==8
def read(path):
 with path.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
a,b=read(source),read(here/'assessment.csv')
assert len(a)==len(b)==782 and len(set(x['unit'] for x in b))==64
assert sum(x['context_check']=='Partial' for x in b)==12
pool={}
def key(s):
 assert s.strip()
 return pool.setdefault(s,len(pool))
rows=[]
for n,(t,r) in enumerate(zip(a,b),1):
 assert t['id']==r['id']==str(n)
 rows.append([key(v) for v in [t['source'],t['number'],t['text'],t['translation'],t['edition'] or 'Unspecified',r['chapter'],r['context_check'],r['gloss_check'],r['context_url'],*[r['q'+str(i)] for i in range(1,9)]]])
data=json.dumps([questions,list(pool),rows],ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
html=(here/'sections.html').read_text().replace('REVIEW_PAYLOAD',data)
