"""Directional comparisons and coincident changes. Units in Ma and Myr."""
from shared import *
from scipy.stats import rankdata
obs={k:(t,y) for k,g,t,y in series()}
def grid(k,x,dt):
 # local means. Fill only single small gaps by interpolation
 t,y=obs[k]
 y1=np.interp(x,t,y)
 for i,a in enumerate(x):
  ix=(t>=a-dt/2)&(t<a+dt/2)
  if ix.any():y1[i]=np.mean(y[ix])
  elif a<=min(t) or a>=max(t) or t[t>a].min()-t[t<a].max()>2.2*dt:y1[i]=np.nan
 return y1
def changes(label,dt,offset,alt=False):
 L=SPAN[label];x=np.arange(dt/2+offset,L-dt/2+.001,dt)
 G=GROUPS[label];m={}
 for name,ids in G.items():
  w=[]
  for k in ids:
   if alt:k={'Highland':'Precise_high','DZ_equal':'DZ','LIP_group':'LIP','Last':'First','Tropical':'Total','Climate':'Ice'}.get(k,k)
   d=np.abs(np.diff(grid(k,x,dt)));w.append((rankdata(d,nan_policy='omit')-.5)/np.isfinite(d).sum())
  m[name]=np.mean(w,axis=0)
 z=pd.DataFrame(m,index=x[:-1]+dt/2);z.index.name='age'
 return z
def score(z):
 n=np.isfinite(z).sum(-1)
 return np.where(n>=z.shape[-1]-1,np.nansum(z,-1)/np.maximum(1,n),np.nan)
def joint(label,dt,offset,alt=False):
 z=changes(label,dt,offset,alt)
 a=z.values;v=score(a);i=np.nanargmax(v)
 n=9999; rng=np.random.default_rng(122);u=np.arange(len(a))
 sims=np.stack([np.take(col,(u+rng.integers(len(a),size=(n,1)))%len(a)) for col in a.T],axis=2)
 sv=score(sims)
 if not alt and offset==0:
  z.assign(score=v).to_csv(D/f'changes_{label}{dt}.csv')
 return [label,dt,offset,alt,z.index[i],v[i],pval(np.nanmax(sv,axis=1),v[i]),np.nanstd(v),pval(np.nanstd(sv,axis=1),np.nanstd(v))]
def run():
 rows=[]
 for label,dt in [('deep',25),('deep',50),('young',10),('young',20)]:
  for off,alt in [(0,False),(dt/2,False),(0,True)]:rows.append(joint(label,dt,off,alt))
 r=pd.DataFrame(rows,columns='span bin offset alt peak_Ma strength p_max sd p_sd'.split())
 r["holm_max"]=holm(r.p_max);r["holm_sd"]=holm(r.p_sd)
 print(r.round(4).to_string(index=False));r.to_csv(D/'change_tests.csv',index=False)
 # Compare geological pairs. Two-sided exact circular offsets. Sign defined using original units.
 rows=[]
 for k,l in [('Tropical','Ice'),('Total','Ice'),('Polar','Ice'),('Climate','Ice'),('Sediment_flux','Marine_genera'),('Sediment_flux','O2_Mid'),('UAl','VAl'),('Sr','Sediment_flux'),('C13','O2_Mid'),('Climate','Marine_genera'),('O2_Mid','Marine_genera'),('Climate','O2_Mid')]:
  dt=10 if k=='UAl' else 5
  x=np.arange(dt/2,520,dt)
  if l=='Ice':
   x=np.arange(0.,521,5)
   a,b=[np.interp(x,*obs[h]) for h in [k,l]]
  else:a,b=grid(k,x,dt),grid(l,x,dt)
  for method in ['levels','differences']:
   if method=='differences':a,b=np.diff(a),np.diff(b)
   def corr(c):
    sel=np.isfinite(a+c)
    return np.corrcoef(a[sel],c[sel])[0,1]
   r=np.array([corr(np.roll(b,i)) for i in range(len(b))])
   rows.append([k,l,method,len(a),r[0],(abs(r)>=abs(r[0])-1e-9).mean()])
 r=pd.DataFrame(rows,columns='x y method bins r p_shift'.split())
 r['holm']=holm(r.p_shift);r.to_csv(D/'pairs.csv',index=False);print(r.round(3).to_string(index=False))
if __name__=='__main__':run()
