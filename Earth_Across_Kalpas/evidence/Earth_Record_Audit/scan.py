"""Discovery only. No imposed physical or textual periods. Ages in Ma."""
import pandas as pd,numpy as np
from scipy.signal import find_peaks
from pathlib import Path
D=Path('results');D.mkdir(exist_ok=True)
def series():
 for k,g in pd.read_csv('data/series.csv').groupby('id',sort=False):
  t=g.age.values;y=g.y.values;how=g['transform'].iloc[0]
  if how=='sqrt':y=np.sqrt(y+.375)
  if how=='log':y=np.log1p(y)
  yield k,g,t,y
def basis(t,deg=1):
 return np.linalg.qr(np.vander((t-t.mean())/np.ptp(t),deg+1))[0]
def resid(y,q):return y-(y@q)@q.T
def projection(t,fs,q):
 a=2*np.pi*fs[:,None]*t; H=np.stack([np.cos(a),np.sin(a)],axis=1)
 return np.linalg.qr(resid(H,q).transpose(0,2,1))[0].transpose(0,2,1).reshape(-1,len(t))
def power(v,P):
 v=np.atleast_2d(v);return np.sum((v@P.T).reshape(len(v),-1,2)**2,axis=2)/np.sum(v*v,axis=1)[:,None]
def null(t,y,q,dt,n,seed):
 rng=np.random.default_rng(seed);r=resid(y,q);gap=np.diff(t)
 mask=gap<=1.6*dt
 rho=np.clip(np.corrcoef(r[:-1][mask],r[1:][mask])[0,1],0,.99) if mask.sum()>=5 else 0
 z=rng.normal(size=(n,len(t)))
 for j,a in enumerate(rho**(gap/dt)):z[:,j+1]=z[:,j]*a+z[:,j+1]*np.sqrt(1-a*a)
 L= max(3*dt,50 if np.ptp(t)<750 else 100)
 idx=((t[None,:]-t.min()+rng.random((n,1))*L)//L).astype(int)
 signs=rng.choice([-1,1],size=(n,idx.max()+1))
 v=signs[np.arange(n)[:,None],idx]*r
 return rho,resid(z,q),resid(v,q)
def pval(v,x):return (1+np.sum(v>=x-1e-10))/(len(v)+1)
def holm(a):
 a=np.array(a);o=np.argsort(a);r=np.empty_like(a)
 r[o]=np.minimum(1,np.maximum.accumulate(a[o]*np.arange(len(a),0,-1)));return r
def band(t,dt):
 L=np.ptp(t);lo=max(dt*4,24 if L<750 else 60);hi=min(L/3,1000)
 return lo,hi,np.linspace(1/hi,1/lo,int(np.ceil(12*L*(1/lo-1/hi)))+1)
def run():
 rows=[];curves=[];sensitivity=[]
 for i,(k,g,t,y) in enumerate(series()):
  dt=g.dt.iloc[0];lo,hi,f=band(t,dt);q=basis(t);r=resid(y,q)
  if len(t)<20 or hi<=lo or np.std(r)==0: continue
  P=projection(t,f,q);v=power(r,P)[0];j=v.argmax()
  peaks=find_peaks(v)[0];ii=peaks[np.argsort(-v[peaks])]
  rho,A,B=null(t,y,q,dt,4999,5123+i)
  p1,p2=[pval(power(z,P).max(1),v[j]) for z in (A,B)]
  rows.append([k,g.N.iloc[0],len(t),dt,np.ptp(t),np.diff(t).max(),lo,hi,1/f[j],v[j],j in (0,len(f)-1),rho,p1,p2,' '.join('%.1f'%(1/f[l]) for l in ii[:4])])
  curves.append(pd.DataFrame(dict(id=k,period=1/f,r2=v)))
  for label,sel,deg in [('quadratic',t>=0,2),('cubic',t>=0,3),('younger',t<=np.median(t),1),('older',t>np.median(t),1),('no_recent',t>=.1*t.max(),1)]:
   a=t[sel];b=y[sel]
   if len(a)<15 or np.ptp(a)<3*lo:continue
   u=np.linspace(3/np.ptp(a),1/lo,500);u=u[u>=.001]
   Q=basis(a,deg);w=power(resid(b,Q),projection(a,u,Q))[0];l=w.argmax()
   sensitivity.append((k,label,1/u[l],w[l],l in [0,len(u)-1]))
 df=pd.DataFrame(rows,columns='id N bins dt span maxgap lo hi peak_Myr r2 edge rho p_AR p_sign strongest_interior_Myr'.split())
 df['holm_AR']=holm(df.p_AR);df['holm_sign']=holm(df.p_sign)
 df.to_csv(D/'scan.csv',index=False);pd.concat(curves).to_csv(D/'spectra.csv',index=False)
 pd.DataFrame(sensitivity,columns=['id','check','peak','r2','edge']).to_csv(D/'sensitivity.csv',index=False)
 print(df[['id','bins','peak_Myr','edge','p_AR','p_sign','strongest_interior_Myr']].round(4).to_string(index=False))
if __name__=='__main__':run()
