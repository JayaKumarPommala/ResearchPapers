"""Read the publisher and repository tables. Only needed to recreate the compact inputs."""
import pandas as pd,numpy as np,openpyxl,pyreadr,warnings
from pathlib import Path
warnings.filterwarnings("ignore",category=UserWarning,module="openpyxl")
P=Path('work')
S=[]
def add(k,t,y,dt,n,kind='',how='plain'):
 d=pd.DataFrame(dict(age=t,y=y)).dropna()
 assert d.age.is_unique and np.isfinite(d.y).all()
 d['id']=k; d['dt']=dt;d['N']=n;d['description']=kind;d['transform']=how
 S.append(d.sort_values('age'));print(k,len(d),n,round(d.age.min(),1),round(d.age.max(),1))
def med(k,a,y,dt,end,kind,qt=.5):
 d=pd.DataFrame(dict(a=np.asarray(a),y=np.asarray(y))).apply(pd.to_numeric,errors='coerce').dropna()
 d=d[(d.a>=0)&(d.a<end)]
 g=d.groupby(d.a//dt)
 add(k,g.a.median().values,(g.y.mean() if k=='Above4500' else g.y.quantile(qt)).values,dt,len(d),kind)
def counts(k,a,dt,end,kind,w=None):
 t=np.arange(0,end+dt,dt);a=np.asarray(a);i=(a>=0)&(a<end)
 add(k,t[:-1]+dt/2,np.histogram(a[i],t,weights=None if w is None else np.asarray(w)[i])[0],dt,i.sum(),kind,'sqrt')
b=pd.concat([pd.read_excel(P/'brown4.xlsx',sheet_name=j,header=2).iloc[:,[0,3,4]].assign(group=j) for j in [1,2,3]],ignore_index=True)
b.columns=['ga','T','p','group'];b=b.apply(pd.to_numeric,errors='coerce').dropna()
assert len(b)==564
b['age']=1000*b.ga
print('Brown classes',b.groupby('group').size())
med('Pressure',b.age,b.p,25,3000,'GPa all P-T classes')
med('Pressure90',b.age,b.p,50,3000,'GPa upper decile',.9)
med('Temperature',b.age,b['T'],25,3000,'deg C')
med('P_no_cold',b.age[b.group<3],b.p[b.group<3],25,3000,'GPa high + intermediate T/P')
counts('Meta_counts',b.age,25,3000,'P-T observations')
counts('Cold_counts',b.age[b.group==3],25,2200,'low T/P observations')
m=pd.read_csv(P/'mountain.csv');m['e']=m.Isostatic_Elevation_absolute_km
print('mountain rows',len(m))
med('Highland',m.Age_Ma,m.e,25,2100,'95th percentile model elevation km',.95)
med('Highland_long',m.Age_Ma,m.e,25,3500,'95th percentile model elevation km',.95)
med('Elevation',m.Age_Ma,m.e,25,2100,'median model elevation km')
med('Crust',m.Age_Ma,m.Predicted_Crustal_Thickness,25,2100,'predicted thickness km')
med('Above4500',m.Age_Ma,(m.e>4.5).astype(float),25,2100,'fraction over 4.5 km')
mm=m[m['Age error']<=10]
med('Precise_high',mm.Age_Ma,mm.e,25,2100,'subset reported error <=10 Myr elevation p95',.95)
for dt in (20,50):med('Highland'+str(dt),m.Age_Ma,m.e,dt,2100//dt*dt,'model elevation km p95',.95)
cells=m.groupby([m.Age_Ma//25,m.rlat//5,m.rlon//5])[['Age_Ma','e']].median()
med('Cell_high',cells.Age_Ma,cells.e,25,2100,'p95 of 5 degree paleocell medians km',.95)
t=pd.read_excel(P/'orog2.xlsx',sheet_name=2)
for name,i in [('Subduction',11),('Transition',12),('Collision',13)]:
 a=t.iloc[:,[i,i+5]].dropna();a.columns=['age','area']
 print(name,a.age.min(),a.age.max(),len(a))
 v=a.groupby('age').area.sum().reindex(np.arange(0,2501,50),fill_value=0)
 add(name,v.index,v.values,50,len(a),'mapped km2 in phase, includes fragments','sqrt')
 if i==12:
  h=t.dropna(subset=[t.columns[12]]).groupby(t.columns[1])[t.columns[12]].median()
  v=h.value_counts().reindex(np.arange(0,2501,50),fill_value=0)
  add('Orogens',v.index,v.values,50,len(h),'one transition per numbered orogen/terrane, median fragment age','sqrt')
def sheet(file,n,mx):
 s=openpyxl.load_workbook(P/file,read_only=True,data_only=True).worksheets[n]
 return pd.DataFrame(s.iter_rows(min_row=2,max_col=mx,values_only=True)).apply(pd.to_numeric,errors='coerce')
l=sheet('orog6.xlsx',2,21).dropna(subset=[3])
print('large igneous province rows',len(l),l[20].nunique())
counts('LIP',l[3],20,3800,'igneous province phase ages')
counts('LIP_land',l[3],20,3800,'non-submarine spatial weights',l[12].fillna(0))
counts('LIP_group',l.groupby(20)[3].median(),20,3800,'median per LIP group')
o=sheet('orog8.xlsx',1,2)
counts('Ophiolite',o[1],20,2000,'dated ophiolites')
for k,s,c in [('Mafic',2,7),('Felsic',3,6)]:
 d=sheet('orog7.xlsx',s,18).dropna(subset=[c]);print(k,len(d),d[c].min(),d[c].max(),d[17].count())
 counts(k,d[c],20,3800,'magmatic ages')
 counts(k+'_geo',d[c],20,3800,'spatially weighted ages',d[17].fillna(0))
v=pd.read_csv(P/'macrostrat.csv')
for col in ['Volume','Coverage']:
 for L in [2000,3000]:
  a=v.iloc[:L].groupby(v.Time//10)[col].mean()
  add(col+str(L),a.index*10+5,a.values,10,L,'North American preserved sediment '+col,'log')
s=pd.read_excel(P/'soil1.xlsx',sheet_name=0)
med('Soil',s.iloc[:,2],s.CIA,50,3100,'paleosol chemical index of alteration')
s=pd.read_excel(P/'soil1.xlsx',sheet_name=1)
med('Mud',s.iloc[:,2],s.CIA,50,2250,'sedimentary CIA')
d=pd.read_excel(P/'o171.xlsx',sheet_name=None);a,_,r=d.values()
ab=[a.iloc[:,[0,5]].values]
for i in [0,7]:
 z=r[r.iloc[:,i+1].isin(['CaSO4','BaSO4','CAS'])]
 ab.append(z.iloc[:,[i,i+2]].values)
u=pd.DataFrame(np.vstack(ab),columns=['age','delta']).apply(pd.to_numeric,errors='coerce').dropna()
print('sulfate',len(u),u.age.nunique())
med('Sulfate',u.age,u.delta,25,2500,'sulfate delta prime 17O per mil')
med('Sulfate50',u.age,u.delta,50,2500,'sulfate delta prime 17O per mil')
z=u.groupby('age').delta.median()
med('Sulfate_age',z.index,z.values,25,2500,'equal exact age medians')
z=pd.read_excel(P/'o172.xlsx',sheet_name=1)
med('Carbon',-z.Time,z['mean'],10,1600,'smoothed carbon isotope model input')
z=pd.read_excel(P/'o2.xlsx')
for c in ['Mid','Min','Max']:add('O2_'+c,-z.Time,z[c],1,len(z),'Mills '+c+' atmospheric oxygen %')
d=pd.read_csv(P/'sedflux_vs_marinebio.csv')
for i,k in [(1,'Sediment_flux'),(2,'Marine_families')]:
 add(k,-d.iloc[:,0],d.iloc[:,i],1,len(d),['','model sediment flux km3/yr','marine family curve'][i],'log')
d=pd.read_csv(P/'phanerozoic_data_raw.csv')
for c in ['sea_level','87Sr-86Sr','del-34S','del-18O','del-13C','genera_global','Collections']:
 add(c,d.age,d[c],8,len(d),'Phanerozoic compilation '+c)
f=pyreadr.read_r(str(P/'sepkoski.rda'))['sepkoski']
f=f[f.max_ma>f.min_ma]
age=np.arange(1,540,2)
add('Marine_genera',age,[((f.max_ma>=a)&(f.min_ma<=a)).sum() for a in age],2,len(f),'range-through richness','log')
counts('First',f.max_ma,5,540,'first range boundaries')
counts('Last',f.min_ma[f.min_ma>0],5,540,'last range boundaries excluding extant')
# Ages too coarse to treat the ancient fossil occurrences as an evenly sampled curve.
p=pd.read_csv(P/'old.csv');p['mid']=(p.min_ma+p.max_ma)/2;p['width']=p.max_ma-p.min_ma
print('PBDB',len(p),p.collection_no.nunique(),p.genus.nunique(),p.width.median(),p.drop_duplicates('collection_no').width.median(),(p.width>100).sum())
p.groupby(p.mid//100*100).agg(occurrences=('mid','size'),collections=('collection_no','nunique'),genera=('genus','nunique'),median_age_width=('width','median')).reindex(range(500,2100,100)).to_csv('data/ancient_fossils.csv')
pd.concat(S).to_csv('data/base.csv',index=False)
