"""python analysis/test_dates.py [cache_directory] with pandas and numpy. Public source inputs pinned by hash."""
from pathlib import Path
import hashlib,sys,urllib.request
import numpy as np
import pandas as pd
cache=Path(sys.argv[1] if len(sys.argv)>1 else 'cache')
cache.mkdir(exist_ok=True)
out=Path(__file__).resolve().parents[1]/'docs/data'
out.mkdir(parents=True,exist_ok=True)
raw='https://raw.githubusercontent.com/'
hf='EarthByte/GPlately-pyGMT-tutorials/ed9ee24ac9eac42496e5756bc5c089664f200407/data/hf_nd_isotopes/hf_zircon_'
def source(name,url,digest):
 p=cache/name
 if not p.exists(): urllib.request.urlretrieve(raw+url,p)
 assert hashlib.sha256(p.read_bytes()).hexdigest()==digest,name
 return pd.read_csv(p,skiprows=3 if name.endswith('.gz') else 0)
h=source('heights.csv','EarthByte/Paleo-topography-in-deep-time/9ffd37bfc7cb5f36da16d62f583f509418161141/Global_crustal_thickness_with_paleo_coords%20copy.csv','0ea2848202d263918a01aef1186086cc111296814585dd7dc9e70814146f01b6')
g=source('grains.gz',hf+'grains.csv.gz','96dc1d6de622f2043b336a5ea1a5c555c80c58cf5941da90da5cb3cbfdbd4b25')
s=source('samples.gz',hf+'samples.csv.gz','19183f450a9caf39d0d3fdf9551063819819be7c01551acb0e59dfdd26aa5fd7')
a=source('prior.csv','JayaKumarPommala/ResearchPapers/fba736dfb0651d89122051286ca1aa0de775a7db/Earth_Across_Kalpas/evidence/Earth_Record_Audit/data/series.csv','fd81ac9c25d9ccd9e584c1c7ba0b4c33dc2b6f93d96d8f57ad2424401f789264')
A,B=1972.949127,1955.885127
assert round(A-B,6)==17.064
h=h[h.Age_Ma.between(1800,2500)].copy()
h['cell']=(h.Lat//5)*100+(h.Lon//5)
h['z']=h.Isostatic_Elevation_absolute_km
g=g[g.age_ma.between(1800,2500)].merge(s[['sample_key','continent']],validate='many_to_one',on='sample_key')
ig=g[g.rock_class=='igneous']
dt=g[g.rock_class=='detrital']
v=a[a.id=='Volume3000']
a[a.age.between(1800,2500)&a.id.isin(['Pressure','Sulfate','S34_long','Soil','Volume3000','Collision','Hf'])].to_csv(out/'context.csv',index=False)
def window(d,t,w,col='age_ma'):
 x=d[col];return d[(x>=t-w)&(x<t+w)]
regions=[]
def metrics(t,w):
 r=window(h,t,w,'Age_Ma')
 i=window(ig,t,w)
 d=window(dt,t,w)
 if t in [A,B]:
  for k,b in i.groupby('continent'):
   regions.append([t,w,k,len(b),b.sample_key.nunique()])
 cell=r.groupby('cell').z.median()
 return dict(age=t,rows=len(r),cells=len(cell),height=r.z.quantile(.95),cell95=cell.quantile(.95),crust=r.Predicted_Crustal_Thickness.median(),positive=(r.z>0).mean(),igneous=len(i),samples=i.sample_key.nunique(),regions=i.continent.nunique(),detrital=d.sample_key.nunique(),hafnium=d.eps_hf_t.median(),sediment=window(v,t,w,'age').y.mean())
scores=[]
for w in (5,10,20):
 # translated pairs retain their exact separation. No control touches either primary window.
 shifts=[k for k in range(-200,550) if B+k-w>=1800 and A+k+w<=2500 and abs(k)>=2*w+A-B]
 for t in (A,B):
  df=pd.DataFrame([metrics(t+k,w) for k in [0]+shifts])
  df.insert(0,'shift',[0]+shifts)
  df.to_csv(out/f'{int(t)}-w{w}.csv',index=False,float_format='%.8f')
  for col in df.columns[2:]:
   x=df.iloc[0][col];controls=df[col].iloc[1:].dropna()
   scores.append([t,w,col,x,len(controls),sum(controls>=x),sum(controls<=x)])
pd.DataFrame(regions,columns=['age','halfwidth','region','grains','samples']).to_csv(out/'regions.csv',index=False)
z=pd.DataFrame(scores,columns=['age','halfwidth','metric','value','controls','at_least','at_most'])
z.to_csv(out/'summary.csv',index=False,float_format='%.8f')
print(z[z.halfwidth==10].to_string(index=False))
# Directional contrast across the central date. Compare absolute size in either direction.
changes=[]
for t in (A,B):
 df=pd.read_csv(out/f'{int(t)}-w10.csv')
 def contrast(x):
  return np.array([metrics0(x-5),metrics0(x+5)])
 def metrics0(x):
  r=window(h,x,5,'Age_Ma')
  return [r.z.quantile(.95),r.Predicted_Crustal_Thickness.median(),window(ig,x,5).sample_key.nunique(),window(dt,x,5).eps_hf_t.median(),window(v,x,5,'age').y.mean()]
 delta=np.array([np.subtract(*contrast(x)) for x in df.age])
 for col,q in zip(['height','crust','samples','hafnium','sediment'],delta.T):
  c=q[1:][np.isfinite(q[1:])]
  changes.append([t,col,q[0],len(c),sum(abs(c)>=abs(q[0]))])
j=pd.DataFrame(changes,columns=['age','metric','younger_minus_older','controls','abs_at_least'])
print(j.to_string(index=False));j.to_csv(out/'changes.csv',index=False)
# Compare pairs jointly and examine sensitivity to individual modern sampling cells.
joint=[]
for w in (5,10,20):
 u,vv=[pd.read_csv(out/f'{int(t)}-w{w}.csv') for t in (A,B)]
 assert u['shift'].equals(vv['shift'])
 for col in ['height','cell95','crust','positive','samples','hafnium','sediment']:
  both=pd.concat([u[col],vv[col]],axis=1)
  y=both.mean(axis=1,skipna=False)
  c=y.iloc[1:].dropna()
  joint.append([w,col,y.iloc[0],len(c),sum(c>=y.iloc[0]),sum(c<=y.iloc[0])])
pd.DataFrame(joint,columns=['halfwidth','metric','pair_mean','controls','at_least','at_most']).to_csv(out/'paired.csv',index=False)
tests=[]
for t in [A,B]:
 x=window(h,t,10,'Age_Ma')
 for k in x.cell.unique():
  r=x[x.cell!=k]
  tests.append([t,int(k),len(x)-len(r),r.z.quantile(.95),r.groupby('cell').z.median().quantile(.95),r.Predicted_Crustal_Thickness.median()])
pd.DataFrame(tests,columns=['age','excluded_cell','excluded_rows','height','cell95','crust']).to_csv(out/'omit.csv',index=False)
# Uniform unsynchronized comparison dates against igneous sample medians.
ages=np.sort(s.loc[(s.rock_class=='igneous')&s.age_ma.between(1800,2500),'age_ma'].to_numpy())
def gaps(x):
 j=np.searchsorted(ages,x)
 return np.minimum(abs(x-ages[np.maximum(j-1,0)]),abs(x-ages[np.minimum(j,len(ages)-1)]))
x=np.arange(1800.005,2500,.01)
x=x[(x<B-20)|(x>A+20)]
dist=gaps(x)
pd.DataFrame([[t,float(gaps(t)),len(x),sum(dist<=gaps(t)+1e-10),sum(dist<=.114873),sum(dist<=5)] for t in (A,B)],columns=['age','nearest_sample_gap','controls','as_close','within_0.114873','within_5']).to_csv(out/'nearest.csv',index=False)
