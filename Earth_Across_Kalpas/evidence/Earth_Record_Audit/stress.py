"""Sensitivity to ice episodes, latitude belt and dating. Lag tests use forward geological time."""
from align import *
def corr(a,b):return np.corrcoef(a,b)[0,1]
s=pd.read_csv('data/belts.csv')
rows=[]
for cut in [10,15,20]:
 for zone in ['within','greater']:
  a=s[zone+'_'+str(cut)+'_suture'].values;b=s.ice_extent.values;t=s.age_Ma.values
  for lo,hi in [(-99,-1),(0,35),(260,335),(360,365),(440,455),(250,370)]:
   ok=(t<lo)|(t>hi);diff=ok[1:]&ok[:-1]
   rows.append((zone,cut,lo,hi,corr(a[ok],b[ok]),corr(np.diff(a)[diff],np.diff(b)[diff])))
df=pd.DataFrame(rows,columns='zone width omit_min omit_max r r_diff'.split())
print(df[df.width==15].round(3).to_string(index=False));df.to_csv(D/'belts.csv',index=False)
rng=np.random.default_rng(5335);n=4999
rows=[]
for x,y in [('Tropical','Ice'),('Sediment_flux','O2_Mid'),('O2_Mid','Marine_genera'),('Sediment_flux','Marine_genera'),('C13','O2_Mid'),('Climate','Marine_genera')]:
 # Uniform spacing, younger values later. Use mean rates of change, testing both signs.
 if x=='Tropical':a,b=[np.diff(obs[k][1][::-1]) for k in [x,y]]
 else:a,b=[np.diff(grid(k,np.arange(2.5,520,5),5)[::-1]) for k in [x,y]]
 def lags(v):return np.array([corr(a[:len(a)-i],v[i:]) for i in range(7)])
 r=np.array([lags(np.roll(b,i)) for i in range(len(b))]);j=np.argmax(abs(r[0]))
 rows.append([x,y,j*5,r[0,j],np.mean(np.max(abs(r),axis=1)>=abs(r[0,j])-1e-9),*r[0]])
df=pd.DataFrame(rows,columns='x y lag r p_max r0 r5 r10 r15 r20 r25 r30'.split());df['holm']=holm(df.p_max)
print(df.iloc[:,[0,1,2,3,4,-1]].round(3).to_string(index=False));df.to_csv(D/'lags.csv',index=False)
# multiply dated craters may lie effectively at the same age
c=pd.read_csv('data/impacts.csv').query('age<500')
f=band(obs['Crater'][0],5)[2];q=basis(obs['Crater'][0]);P=projection(obs['Crater'][0],f,q)
b=rng.normal(c.age.values,c.two_SE.values/2,(1000,len(c)))
h=np.array([np.histogram(v,np.arange(0,501,5))[0] for v in b])
a=power(resid(np.sqrt(h+.375),q),P)
pd.DataFrame({'peak':1/f[a.argmax(1)],'power':a.max(1)}).to_csv(D/'impact_trials.csv',index=False)
# Date perturbations are calculated in terrain.py. Re-score synchrony on all realizations.
m=pd.read_csv('data/terrain_trials.csv')
z=changes('deep',25,0)
w=np.abs(np.diff(m.to_numpy(),axis=1))
tr=(rankdata(w,axis=1)-.5)/w.shape[1]
assert np.allclose(tr[0],z.Terrain)
s=np.repeat(z.values[None],len(tr),axis=0);s[:,:,list(z).index('Terrain')]=tr;v=score(s)
pd.DataFrame(dict(peak_age=z.index.to_numpy()[np.nanargmax(v,axis=1)],amplitude=np.nanmax(v,axis=1))).to_csv(D/'terrain_peaks.csv',index=False)
print('Most common change dates',pd.Series(z.index.to_numpy()[np.nanargmax(v[1:],axis=1)]).value_counts().head())
