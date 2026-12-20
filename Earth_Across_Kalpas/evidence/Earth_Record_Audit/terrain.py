"""500 draws of reconstruction ages. Original dates occupy first row."""
import numpy as np,pandas as pd
m=pd.read_csv('work/mountain.csv')
a,lo,hi,e=[m[k].values for k in ['Age_Ma','Age_Min','Age_Max','Isostatic_Elevation_absolute_km']]
rng=np.random.default_rng(5731)
_,q=np.unique(np.stack([a,lo,hi],axis=1),axis=0,return_inverse=True)
rows=[]
for j in range(501):
 t=a if not j else lo+(hi-lo)*rng.random(q.max()+1)[q]
 i=(t>=0)&(t<2000)
 b=pd.Series(e[i]).groupby(t[i]//25).quantile(.95)
 assert len(b)==80
 rows.append(b.values)
pd.DataFrame(rows,columns=np.arange(12.5,2000,25)).to_csv('data/terrain_trials.csv',index=False)
