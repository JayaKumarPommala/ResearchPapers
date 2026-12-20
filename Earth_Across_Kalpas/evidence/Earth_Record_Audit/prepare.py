"""Regenerate compact series in data/ using source files in work/."""
from pathlib import Path
import pandas as pd, numpy as np, scipy.io, re
p=Path('work')
df=pd.read_csv('data/base.csv')
use='Pressure Temperature Highland Highland20 Highland50 Precise_high Collision Ophiolite LIP LIP_group Mafic_geo Felsic_geo Volume3000 Soil Sulfate O2_Mid Sediment_flux Marine_genera First Last sea_level'.split()
series=[df[df.id.isin(use)]]
def add(k,x,y,dt,n,desc,s='plain'):
 a=pd.DataFrame(dict(age=x,y=y)).dropna()
 assert a.age.is_unique
 print(k,n,len(a),a.age.min(),a.age.max())
 series.append(a.assign(id=k,dt=dt,N=n,description=desc,transform=s).sort_values('age'))
def group(k,x,y,dt,end,desc,site=None):
 a=pd.DataFrame(dict(x=x,y=y,site=site)).dropna(subset=['x','y']);a=a[(a.x>=0)&(a.x<end)]
 b=a.groupby(a.x//dt).y.median()
 if site is not None:
  b=a.groupby([a.x//dt,a.site.fillna('unknown')]).y.median().groupby(level=0).median()
 add(k,b.index*dt+dt/2,b.values,dt,len(a),desc)
a=pd.read_csv(p/'dz_selected.csv.gz')
for k,w in [('DZ',None),('DZ_equal',1/a.groupby('sample_key').age_ma.transform('size'))]:
 h=np.histogram(a.age_ma,np.arange(0,3001,5),weights=w)[0]
 add(k,np.arange(2.5,3000,5),h,5,len(a),'detrital zircon counts'+(' weighted equally per sample' if w is not None else ''),'sqrt')
group('Hf',a.age_ma,a.eps_hf_t,10,3000,'median initial epsilon Hf')
d=scipy.io.loadmat(p/'data.mat',simplify_cells=True)
for var,k in [('sr','Sr'),('d13c','C13'),('d34s','S34')]:
 x=-d[var+'_x'];y=d[var+'_y']
 group(k,x,y,5,540,'COPSE median '+var)
 group(k+'_long',x,y,20,3500,'COPSE median '+var)
a=pd.read_excel(p/'anoxia.xlsx',sheet_name=1)
for k in ['U','V']:
 b=a[(a[k+'_ppm']>0)&(a['Al_%']>0)]
 group(k+'Al',b.num_age,b[k+'_ppm']/b['Al_%'],10,540,'median by location then age bin, ppm per wt%',b.location)
a=pd.read_csv(p/'ice_LIP_suture_lengths.csv')
for k,col in [('Ice','ice_extent'),('Tropical','within_15_suture'),('Total','total_suture'),('Polar','greater_40_suture')]:
 add(k,a.age_Ma,a[col],5,len(a),'Macdonald '+col)
d=scipy.io.loadmat(p/'Scotese_GAT_2021.mat',simplify_cells=True)
add('Climate',-d['Scotese_2021_age'],d['Scotese_2021_GAT'],1,541,'Scotese reconstructed mean global temperature')
a=np.loadtxt(next(p.glob('Haq*.dat')))
group('Haq',a[:,0],a[:,1],2,206,'hybrid sea level median')
m=[]
for line in (p/'a17').read_text().split('Table 1. List of 26 impacts')[1].splitlines():
 r=re.search(r'([0-9.]+)±([0-9.]+)\s*\([0-9.]+%\)',line)
 if r:m.append([line[:23].strip().replace('*',''),*map(float,r.groups())])
 if len(m)==26:break
assert len(m)==26 and m[-1][1]==2023
cr=pd.DataFrame(m,columns=['site','age','two_SE']);cr.to_csv('data/impacts.csv',index=False)
c=cr[cr.age<500];add('Crater',np.arange(2.5,500,5),np.histogram(c.age,np.arange(0,501,5))[0],5,len(c),'2017 curated ages under 500 Ma, count','sqrt')
pd.concat(series).to_csv('data/series.csv',index=False)
