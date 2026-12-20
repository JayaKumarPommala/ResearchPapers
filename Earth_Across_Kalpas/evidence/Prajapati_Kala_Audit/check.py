"""Targeted proximity screen, not a claim of completeness. Use UTF-8."""
from pathlib import Path
import re,csv,hashlib,unicodedata as ud,subprocess,sys
from decimal import Decimal as D
def clean(t):
 t=re.sub('<[^>]+>',' ',t)
 t=ud.normalize('NFC',''.join(s for s in ud.normalize('NFD',t.lower()) if s not in '\u0300\u0301\u0951\u0952'))
 t=re.sub('[\\u2010-\\u2014-]','',t)
 return re.sub(r'\s+',' ',t)
# Stripping acute accents can also turn ś into s, so allow both.
num=r'ṣo[ḍḷ]a[śsṣ]|ṣo[ḍḷ]ha[śs]|ṣoḍas|ṣo[ḍḷ]a[sś]āṃ[sś]|ṣo[ḍḷ]a[sś]āṁ[sś]'
scale=r'manvantar|manv[aā]ntar|manukāl|kalpa|kalpā|kalpī|kalpe|kalpo|brāhmam ?ah|brahmaṇ[aoḥśs]+ ?(?:rātr|dina|divas|aha|āha)|brahm[aā]h|brāhmarātr|brāhm[īi] ?rātr|brahm[aā]din|brahm[aā]divas|sahasraṃ? ?(?:catur)?yug|yuga ?sahasr|yugānāṃ ?sahasr|sahasr[aā] ?(?:catur)?yug'
kala=r'kalā|kalayā|kala[mḥṃ]|kalas[tvy]|kala[śs] |kalo |kalasya|kalatva|kalau'
if 'fetch' in sys.argv:
 Path('txt').mkdir(exist_ok=True)
 for u in Path('urls.txt').read_text().splitlines():
  p=Path('txt',u.split('/')[-1])
  if not p.exists():subprocess.run(['curl','-fsSL','--max-time','90',u,'-o',str(p)],check=True)
if Path('txt').exists():
 rows=[];hits=[]
 for u in Path('urls.txt').read_text().splitlines():
  p=Path('txt',u.split('/')[-1]);s=clean(p.read_text(encoding='utf8'))
  a,b,c=[[m.start() for m in re.finditer(r,s)] for r in (num,scale,kala)]
  pair=[i for i in a if any(abs(i-j)<=350 for j in b)]
  tri=[i for i in pair if any(abs(i-j)<=120 for j in c)]
  rows.append((p.name,hashlib.sha256(p.read_bytes()).hexdigest(),len(s),len(a),len(pair),len(tri)))
  for i in pair:hits.append((p.name,i,i in tri,s[max(0,i-180):i+240]))
 for label,head,data in [('inventory','file sha256 characters numeral near_scale near_both',rows),('candidates','file index near_both context',hits)]:
  with open(label+'.csv','w',encoding='utf8',newline='') as f:
   w=csv.writer(f);w.writerow(head.split());w.writerows(data)
 print(len(rows),len(hits),sum(h[2] for h in hits))
Y=D('4.32');S=Y*D('0.4');M=71*Y;K=1000*Y
assert K==14*M+15*S
print('Millions of solar years')
print('Half Kalpa',K/2,'seven start intervals',7*(M+S),'difference',K/2-7*(M+S))
for case,span in [('Day',K),('Day and night',2*K),('Day excluding a central junction',K-S),('Reigns only',14*M),('One start interval',M+S)]:
 print(case,span,'conditional duration when scaled by the ritual count',span/(8+8))
print('Equal-day interpretation in Mahayugas',K/(8+8)/Y)
