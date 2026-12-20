"""Search a common frequency with no required sign or phase across records."""
from scan import *
GROUPS={
'deep':{'Zircon':['DZ_equal','Hf'],'Burial':['Pressure'],'Terrain':['Highland'],'Magmas':['Mafic_geo','Felsic_geo','LIP_group'],'OceanCrust':['Ophiolite'],'Sediment':['Volume3000']},
'young':{'Tectonics':['Tropical'],'Climate':['Ice','Climate'],'Sediment':['Sediment_flux'],'OceanLevel':['sea_level'],'Atmosphere':['O2_Mid'],'Isotopes':['Sr','C13','S34'],'Redox':['UAl','VAl'],'Fossils':['Marine_genera','Last']}}
SPAN={'deep':2000,'young':500}
def run_joint():
 obs={k:(t,y,g.dt.iloc[0]) for k,g,t,y in series()}
 out=[];curves=[];sens=[]
 for label,G in GROUPS.items():
  n=4999;L=SPAN[label];rng=np.random.default_rng(917)
  low=100 if label=='deep' else 40
  # Require 3 full cycles even in the shortest included record
  high=min(np.ptp(t[t<L])/3 for v in G.values() for k in v for t in [obs[k][0]])
  f=np.linspace(1/high,1/low,int(np.ceil(12*L*(1/low-1/high)))+1)
  block=100 if label=='deep' else 50
  shifts=rng.random((n,1))*block
  signs=rng.choice([-1,1],size=(n,int(L/block)+2))
  scores={};nullar=np.zeros((n,len(f)));nullsign=np.zeros_like(nullar)
  for name,ids in G.items():
   scores[name]=np.zeros(len(f))
   for k in ids:
    a,b,dt=obs[k];t=a[a<L];y=b[a<L]
    q=basis(t);r=resid(y,q);P=projection(t,f,q)
    scores[name]+=power(r,P)[0]/len(ids)
    rho,A,_=null(t,y,q,dt,n,int(rng.integers(10**9)))
    idx=((t+shifts)//block).astype(int)
    B=resid(signs[np.arange(n)[:,None],idx]*r,q)
    for z,base in [(A,nullar),(B,nullsign)]:
     base+=power(z,P)/(len(ids)*len(G))
  m=pd.DataFrame(scores);avg=m.mean(axis=1).values;j=avg.argmax()
  out.append((label,len(G),low,high,1/f[j],avg[j],pval(nullar.max(1),avg[j]),pval(nullsign.max(1),avg[j])))
  for k in G:
   v=m.drop(columns=[k]).mean(axis=1);sens.append((label,k,1/f[v.argmax()],v.max()))
  curves.append(m.assign(span=label,period=1/f,mean_R2=avg))
 a=pd.DataFrame(out,columns='span families lower upper peak_Myr mean_R2 p_ARmax p_sameSignMax'.split());print(a.to_string(index=False))
 a.to_csv(D/'shared.csv',index=False)
 pd.concat(curves).to_csv(D/'shared_power.csv',index=False)
 pd.DataFrame(sens,columns=['span','omit','peak','mean_R2']).to_csv(D/'omit.csv',index=False)
if __name__=='__main__':run_joint()
