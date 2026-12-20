"""Python 3. Optional --full PATH reads the original gzip CSV and checks the extract."""
import csv,sys,gzip,hashlib
from decimal import Decimal as D
from pathlib import Path
if '--full' in sys.argv:
 path=Path(sys.argv[sys.argv.index('--full')+1])
 assert hashlib.sha256(path.read_bytes()).hexdigest()==Path('origin.txt').read_text().split()[0]
 with gzip.open(path,'rt') as f:
  raw=csv.DictReader(s for s in f if not s.startswith('#'))
  source=[(r['sample_key'],D(r['age_ma']),r['rock_class']) for r in raw if 1900<=D(r['age_ma'])<=2020]
with open('ages.csv') as f:
 a=[(r['sample_key'],D(r['age_ma']),r['rock_class']) for r in csv.DictReader(f)]
if '--full' in sys.argv:assert a==source
M=D('4.32');S=M*D('.4');K=1000*M
# Approximately 5,127 elapsed Kali years. Calendar date uncertainty is negligible for these broad rock-age windows.
day=6*(71*M+S)+S+27*M+D('.9')*M+D('.005127')
creation=D(47400)*360/1000000
print('Ma before present')
for label,t in [('start of preceding night',day+K),('start of present day',day),('start of motion calculation',day-creation)]:print(label,t)
print('Myr from start of night to conventional Earth age',day+K-4540)
print('Myr between conventional Earth age and day start',4540-day)
with open('counts.csv','w',newline='') as f:
 out=csv.writer(f)
 out.writerow(['boundary','Ma','width_each_side_Myr','class','side','rows','sample_keys','unique_age_values'])
 for label,t in [('day',day),('calculation',day-creation)]:
  for w in [5,10,25]:
   for kind in ['all','detrital','igneous']:
    for direction in [1,-1]:
     z=[r for r in a if (kind=='all' or kind==r[2]) and 0<(r[1]-t)*direction<=w]
     out.writerow([label,t,w,kind,'older' if direction==1 else 'younger',len(z),len(set(k for k,y,c in z)),len(set(y for k,y,c in z))])
