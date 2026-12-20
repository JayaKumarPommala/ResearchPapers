"""Optional, needs network access, curl, pdftotext and space for the publisher files."""
from pathlib import Path
import subprocess as sp,hashlib,json,sys
import pandas as pd
P=Path('work');P.mkdir(exist_ok=True)
for d in json.load(open('data/sources.json'))+json.load(open('data/additions.json')):
 p=P/d['file']
 if not p.exists():
  args=['curl','-fsSL','--retry','2','--max-time','240']
  if 'post' in d:args+=['--data',d['post']]
  sp.run(args+[d['url'],'-o',str(p)],check=True)
 if hashlib.sha256(p.read_bytes()).hexdigest()!=d['sha256']:raise ValueError(str(p)+' has changed')
sp.run(['pdftotext','-layout','work/impact17.pdf','work/a17'],check=True)
a=pd.read_csv('work/hf.csv.gz',skiprows=3)
a=a[(a.rock_class=='detrital')&(a.age_ma>=0)&(a.age_ma<3000)]
a[['age_ma','sample_key','eps_hf_t']].to_csv('work/dz_selected.csv.gz',index=False)
pd.read_csv('work/ice_LIP_suture_lengths.csv').iloc[:,:10].to_csv('data/belts.csv',index=False)
for s in ['base.py','prepare.py','terrain.py','losses_data.py']:sp.run([sys.executable,s],check=True)
