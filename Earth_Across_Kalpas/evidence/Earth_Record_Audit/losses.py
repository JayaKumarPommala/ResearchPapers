"""Compare fraction of older-boundary-crossing fossil genera ending within a bin with activity."""
from scan import *
from scipy.signal import detrend
a=pd.read_csv('data/igneous.csv');c=pd.read_csv('data/impacts.csv').query('age<500')
rng=np.random.default_rng(92679); rows=[]
for dt in [5,10]:
 d=pd.read_csv(f'data/loss{dt}.csv')
 r=d.lost/d.exposed
 for k,t,e in [('groups',a.groupby('group').age.median(),a.groupby('group').err.median()),('phases',a.age,a.err),('craters',c.age,c.two_SE/2)]:
  # Same signs for phases of one group. Age error definitions vary. Use bounded shifts as sensitivity only.
  v=rng.normal(size=(500,len(t))) if k=='craters' else rng.uniform(-1,1,size=(500,len(t)))
  if k=='phases':v=v[:,np.unique(a.group,return_inverse=True)[1]]
  u=np.vstack([t,t.values+e.values*v])
  counts=np.array([np.histogram(z,np.arange(0,501,dt))[0] for z in u])
  for end in (500,450):
   y=detrend(r[d.age<end].values)
   x=detrend(np.sqrt(counts[:,:len(y)]+.375),axis=1)
   corrs=x@y/np.linalg.norm(x,axis=1)/np.linalg.norm(y)
   p=np.mean([abs(np.roll(x[0],i)@y)>=abs(x[0]@y)-1e-10 for i in range(len(y))])
   rows.append([k,dt,end,len(t),corrs[0],p,*np.quantile(corrs[1:],[.025,.975])])
z=pd.DataFrame(rows,columns='dataset bin end N r p_shift jitter_low jitter_high'.split());z['holm']=holm(z.p_shift)
z.to_csv(D/'losses.csv',index=False);print(z.round(3).to_string(index=False))
