"""Only this step introduces calendar dates. Draws for age errors are stress tests."""
from align import *
assert (D/'shared.csv').exists() and (D/'change_tests.csv').exists()
M=4.32;step=71.4*M
start=(27.9*M)+np.arange(7)*step
names=['Vaivasvata','Cakshusha','Raivata','Tamasa','Uttama','Svarochisha','Svayambhuva']
rows=[];details=[];tab=[]
for lab,dt in [('deep',25),('deep',50),('young',10),('young',20)]:
 for offset,alt in [(0,False),(dt/2,False),(0,True)]:
  z=changes(lab,dt,offset,alt)
  x=z.index.to_numpy();v=score(z.values)
  # select nearest scored age grid position. No optimizing over adjacent ages.
  keep=(start>=x.min()-dt/2)&(start<=x.max()+dt/2)
  m=start[keep];i=np.argmin(abs(x[:,None]-m),axis=0)
  marks=np.zeros(len(x));marks[i]=1
  actual=v[i].mean()
  s=np.array([v[(i+j)%len(x)].mean() for j in range(len(x))])
  s=s[np.isfinite(s)]
  p=(s>=actual-1e-10).mean() if np.isfinite(actual) else np.nan
  rows.append((lab,dt,offset,alt,len(i),actual,np.mean(s),len(s),p))
  if not alt and not offset:
   for k,ii in enumerate(i):details.append((lab,dt,np.array(names)[keep][k],m[k],x[ii],v[ii],100*np.nanmean(v[np.isfinite(v)]<=v[ii])))
   if lab=='deep':
    # translate all seven equally spaced dates as a single unit, no wrapping within observed age range
    starts=np.arange(0,step,.01)
    u=starts[:,None]+step*np.arange(7)
    ok=(u[:,0]>=x.min()-dt/2)&(u[:,-1]<x.max()+dt/2)
    j=np.argmin(abs(x[:,None,None]-u[ok]),axis=0)
    scores=v[j].mean(axis=1);scores=scores[np.isfinite(scores)]
    tab.append((dt,len(scores),actual,scores.mean(),(scores>=actual-1e-10).mean()))
for key,a,head in [('boundaries',details,'span dt name start nearest score percentile'),('random_origin',rows,'span dt offset variant n observed null_mean allowed fraction_ge'),('nowrap',tab,'dt gridpoints observed null_mean fraction_ge')]:
 r=pd.DataFrame(a,columns=head.split());r.to_csv(D/(key+'.csv'),index=False);print(key,r.round(3).to_string(index=False))
rows=[]
for label,G in GROUPS.items():
 L=SPAN[label];low,high=pd.read_csv(D/'shared.csv').set_index('span').loc[label,['lower','upper']]
 for v in [27*M,54*M,270,71*M,step]:
  if v<low or v>high:continue
  powers=[]
  for name,ids in G.items():
   a=[]
   for k in ids:
    t,y=obs[k];y=y[t<L];t=t[t<L];q=basis(t)
    a.append(power(resid(y,q),projection(t,np.array([1/v]),q))[0,0])
   powers.append(np.mean(a))
  rows.append((label,v,np.mean(powers)))
pd.DataFrame(rows,columns=['span','period','mean_R2']).to_csv(D/'after_scan.csv',index=False)
