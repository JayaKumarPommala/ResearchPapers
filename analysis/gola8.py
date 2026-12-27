"""From repository root: python analysis/gola8.py ../rate
Python 3.10+, standard library. Checks frozen inputs and writes only docs/gola8.
If an upstream file changes, verify the source version before rerunning."""
import csv, hashlib, io, json, math, statistics, subprocess, sys, urllib.request
from pathlib import Path
from collections import defaultdict
from fractions import Fraction
for f in ['frozen.sha256','texts-frozen.sha256']:
 subprocess.run(['sha256sum','--quiet','-c',f],check=True)
out=Path('docs/gola8')
out.mkdir(exist_ok=True)
cache=Path(sys.argv[1] if len(sys.argv)>1 else '../rate')
cache.mkdir(exist_ok=True)
src={
'basins.csv':('https://zenodo.org/records/17595767/files/basin_denudation_predictors.csv?download=1','81b9e4378ac0fb07f47969f031e99b1071388374565b9bceb6f12fef644bed39'),
'lr.tsv':('https://doi.pangaea.de/10.1594/PANGAEA.701577?format=textfile','b0cc53af7c5debaf4b0a502d1966b8bd62420f19905dc04e83c5449c6f408473')}
def fetch(name):
 url,digest=src[name]
 file=cache/name
 if not file.exists(): urllib.request.urlretrieve(url,file)
 raw=file.read_bytes()
 assert hashlib.sha256(raw).hexdigest()==digest,name
 return raw.decode('latin1' if name.endswith('csv') else 'utf8').splitlines()
def save(name,head,data):
 with (out/name).open('w',encoding='utf8',newline='') as f:
  w=csv.writer(f,lineterminator='\n')
  w.writerow(head);w.writerows(data)
# Magnitude per one day or one equal night. A negative sign denotes net loss.
D=14*72*12000*360
assert D==4354560000
R=6371.0084 # JPL volumetric mean radius, km. Explicit external mapping only.
Y=2*R/1050
rate=Y*1e9/D # m/Myr
assert math.isclose(rate, Y*1e6/D*1000)
assert Fraction(8000,D)==Fraction(1,544320)
vol=4*math.pi*((R+Y)**3-R**3)/3
assert 525+1==526 and 2*526==1052
phase=Fraction(6*72+27,1008)+Fraction(3,4*1008)
assert phase*D==1986120000
assert math.isclose(2*R/1050*1e6/D,rate/1000)
def model(label,days):
 return [label,days,str(Fraction(1,days)),str(Fraction(8000,days)),Y,Y*1e9/days,-Y*1e9/days,Y*1e6/days,vol/days]
save('rates.csv',['reading','years_per_phase','yojana_per_year_gain','dhanus_per_year_gain','external_km_per_yojana','gain_m_Myr','loss_m_Myr','gain_mm_yr','uniform_shell_km3_yr'],[model('Aryabhatiya 3.8',D),model('Gola gloss literal thousand only',1000*4320000)])
raw=list(csv.DictReader(fetch('basins.csv')[5:]))
obs=[(r['SMPID'],float(r['LON']),float(r['LAT']),float(r['EBE_MMKYR'])) for r in raw if r['EBE_MMKYR']]
assert len(obs)==3967 and all('DS24' not in k.upper() and y>0 for k,a,b,y in obs)
assert all(abs(math.log(float(r['EBE_MMKYR']))-float(r['log_denud']))<1e-7 for r in raw if r['EBE_MMKYR'])
lr=[(float(a),10*float(b)) for a,b,c in csv.reader(fetch('lr.tsv')[12:],delimiter='\t')]
assert len(lr)==2644 and all(b[0]-a[0]==2 for a,b in zip(lr,lr[1:]))
def group(key):
 bins=defaultdict(list)
 for k,a,b,v in obs:bins[key(k,a,b)].append(v)
 return [statistics.median(x) for x in bins.values()]
M=statistics.median
samples=group(lambda k,a,b:k)
coords=group(lambda k,a,b:(a,b))
cells=group(lambda k,a,b:(math.floor(a),math.floor(b)))
marine=[x[1] for x in lr]
def summary(label,x):
 q1,m,q3=statistics.quantiles(x,n=4,method='inclusive')
 return [label,len(x),min(x),q1,m,q3,max(x),m/rate,sum(t<=rate for t in x),sum(t<=Y*1e9/4320000000 for t in x)]
stats=[summary(label,x) for label,x in [('Marine time steps',marine),('Basin rows', [x[-1] for x in obs]),('Sample IDs',samples),('Location pairs',coords),('Occupied 1° cells',cells)]]
assert len(samples)==3923 and stats[2][8]==90 and min(marine)>rate
save('comparison.csv',['population','n','min_m_Myr','q25','median','q75','max','median_over_model','at_or_below_1008','at_or_below_1000'],stats)
# Group by age for audit. Trapezoid over actual time span, avoiding an extra endpoint interval.
ts=[(lr[0][0],0,0)]
for (a,x),(b,y) in zip(lr,lr[1:]):
 ts.append((b,ts[-1][1]+(x+y)/2*(b-a)/1000,rate*(b-lr[0][0])/1000))
save('marine.csv',['age_ka_BP','stack_m_per_Myr','integrated_stack_m','linear_model_m'],[[a,b,c,e] for (a,b),(_,c,e) in zip(lr,ts)])
save('quantiles.csv',['percentile','marine_m_Myr','sample_m_Myr','coordinate_m_Myr','cell_m_Myr'],[[i,*r] for i,r in enumerate(zip(*[[min(x),*statistics.quantiles(x,n=100,method='inclusive'),max(x)] for x in [marine,samples,coords,cells]]))])
p=dict(phase_at_three_quarters=float(phase),diameter_at_three_quarters=float(1050+2*phase),days=D,km=Y,rate=rate,rate1000=Y*1e9/4320000000,volume=vol,annual=vol/D,geodesy_ratio=0.2/(rate/1000),interval=ts[-1],stats=stats,hashes=src,epochs_unchanged=[1972.949127,1955.885127])
(out/'results.json').write_text(json.dumps(p,indent=2,ensure_ascii=False)+'\n')
print(stats,ts[-1],rate,Y,vol/D)
if Path('analysis/gola8.html').exists():
 template=Path('analysis/gola8.html').read_text()
 (out/'index.html').write_text(template.replace('%%R%%',json.dumps(p,ensure_ascii=False)).replace('%%T%%',json.dumps(ts[::10]+[ts[-1]])))
