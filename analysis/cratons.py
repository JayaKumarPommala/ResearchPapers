"""python analysis/cratons.py ../cache --clean. Requires pinned files in roots.py, shapely 2, pyshp, openpyxl.
Clone https://github.com/dhasterok/global_tectonics to cache/prov at 6cdcbf021178e9adf65e7f9c3d77c5497a976bf4.
Save EarthChem 1316 (10.1594/IEDA/111316) 1316-1_secularchange.xlsx as cache/brown.xlsx."""
import sys
if '--clean' not in sys.argv: raise ValueError('requires --clean')
from roots import *
import shapefile,shapely
from shapely.geometry import shape
p=cache/'brown.xlsx'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='e7a0eac7f997a71ad92b3eaed19455b1551a070ed7b89e3a1d95bfbf065bfe86'
m=pd.concat([pd.read_excel(p,sheet_name=i,header=2).iloc[:,[0,1,2,3,4,8,9,10]].set_axis(['age','site','stage','C','GPa','lat','lon','cite'],axis=1) for i in [1,2,3]],ignore_index=True)
m.age=(m.age*1000).round(6)
m=m[m.age.between(1800,2500)&~m.site.str.contains('DS24|Mongol|Khavchig',case=False,na=False)].copy()
s=s[s.sample_key.isin(g.sample_key)].copy()
prov=shapefile.Reader(str(cache/'prov/plates&provinces/shp/cratons.shp'),encoding='latin1')
labels={}
for d in [s,m]:
 d['unit']=-1
 for i,f in enumerate(prov.iterShapeRecords()):
  geom=shapely.make_valid(shape(f.shape.__geo_interface__))
  mask=shapely.contains_xy(geom,d.lon,d.lat)
  d.loc[mask,'unit']=np.where(d.loc[mask,'unit']==-1,i,-2)
  labels[i]=[f.record.prov_name,f.record.prov_group,f.record.continent,f.record.reworked]
labels[-1]=['Outside / unlocated','','','']
labels[-2]=['Multiple polygons','','','']
g=g.merge(s[['sample_key','unit']],on='sample_key',validate='many_to_one')
m['polygon']=m.unit.map(lambda x:labels[x][0])
m['NCC']=m.site.str.contains('North China',case=False)
save(m,'sites')
rows=[];met=[]
for w in (5,10,20):
 centres=[A,B]+[t for t in range(1800+w,2501-w,2*w) if min(abs(t-A),abs(t-B))>=2*w]
 summaries=[]
 for t in centres:
  z=choose(m,t,w)
  met.append(dict(width=w,age=t,sites=len(z),outside_NCC=sum(~z.NCC),units=z.unit[z.unit>=0].nunique()))
  d=choose(g,t,w).groupby(['unit','rock_class','sample_key']).eps_hf_t.median()
  summaries.append((d.groupby(level=[0,1]).agg(['count','median']).to_dict('index'),z.unit.value_counts().to_dict()))
 for i,info in labels.items():
  for j in [0,1]:
   row=dict(id=i,province=info[0],group=info[1],continent=info[2],mapped_reworking=info[3],label='AB'[j],width=w,sites=summaries[j][1].get(i,0),site_ge=sum(z.get(i,0)>=summaries[j][1].get(i,0) for _,z in summaries[2:]),blocks=len(centres)-2)
   for lith,prefix in [('igneous','ig'),('detrital','det')]:
    u=[d.get((i,lith),dict(count=0,median=np.nan)) for d,z in summaries]
    v=u[j];c=[q['median'] for q in u[2:] if q['count']>=3]
    row.update({prefix+'_n':v['count'],prefix:v['median'],prefix+'_blocks':len(c),prefix+'_le':sum(x<=v['median'] for x in c) if v['count']>=3 and len(c)>=5 else None})
   rows.append(row)
save(rows,'cratons');save(met,'metamorphism')
print(m[m.age.between(1946,1982)][['site','polygon']].to_string(index=False))
print(pd.DataFrame(met).query('width==10').head())
