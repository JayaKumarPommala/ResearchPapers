"""Usage python analysis/baffin_snapshot.py ../bange ../six ../prov . Read-only analysis of the acquired data."""
import pandas as pd,numpy as np,shapefile,shapely,sys,hashlib
from pathlib import Path
from shapely.geometry import shape
d=Path('docs/bangiomorpha')
src,prev,p=map(Path,sys.argv[1:4])
W=pd.read_csv('docs/six/comparison.csv').iloc[2]
L,H=W.younger_Ma,W.older_Ma
assert (L,H)==(1045.877127,1047.605127)
def save(fname,frame):
 frame.to_csv(d/(fname+'.csv'),index=False)
def load(f,**kw):return pd.read_csv(f,low_memory=False,**kw)
sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
sources=load('docs/six/sources.csv').set_index('input')
urls={'ml':'https://macrostrat.org/api/v2/units?age_top=1045.877127&age_bottom=1047.605127&response=long&format=csv','dmnew':'https://zenodo.org/records/14771859/files/DM-SED%200.0.1.csv?download=1','su':'https://ndownloader.figshare.com/files/23306768'}
data=[[k,sha(src/k),v] for k,v in urls.items()]
for f in ['anc','old.csv']:
 assert sha(prev/f)==sources.loc[f,'sha256']
 data.append([f,sha(prev/f),sources.loc[f,'url']])
assert hashlib.md5((src/'dmnew').read_bytes()).hexdigest()=='2d5e06fbccd05cb74073f0672714a7b8'
prov=p/'plates&provinces/shp/cratons.shp'
for ext in ['.shp','.shx','.dbf']:
 path=prov.with_suffix(ext)
 data.append([path.name,sha(path),'https://github.com/dhasterok/global_tectonics/tree/6cdcbf021178e9adf65e7f9c3d77c5497a976bf4'])
save('sources',pd.DataFrame(data,columns=['file','sha256','source']))
polys=list(shapefile.Reader(str(prov),encoding='latin1').iterShapeRecords())
assert len(polys)==114
def assign(frame,lat,lon):
 x,y=(pd.to_numeric(frame[k],errors='coerce').to_numpy(dtype=float) for k in [lon,lat])
 valid=(abs(x)<=180)&(abs(y)<=90)
 ids=np.where(valid,-1,-3)
 for i,f in enumerate(polys):
  ok=valid&shapely.contains_xy(shapely.make_valid(shape(f.shape.__geo_interface__)),x,y)
  ids[ok]=np.where(ids[ok]==-1,i,-2)
 frame['polygon']=ids
def intersects(df,lo,hi):return df[(df[lo]<=H)&(df[hi]>=L)].copy()
pb=load(prev/'anc',skiprows=2)
oc=load(prev/'old.csv')
pb=intersects(pb,'min_ma','max_ma')
oc=oc[oc.collection_no.isin(pb.collection_no)]
pb['records']=pb.collection_no.map(oc.groupby('collection_no').size())
assign(pb,'lat','lng')
save('fossils',pb[['collection_no','cc','formation','collection_name','min_ma','max_ma','lithology1','environment','lat','lng','polygon','records','reference_no']])
assert (len(pb),len(oc),oc.genus.nunique())==(20,120,52)
assert not ((pb.min_ma>=L)&(pb.max_ma<=H)).any()
ms=intersects(load(src/'ml'),'t_age','b_age')
ms=ms[ms.lith.str.contains(r'\bsedimentary\b',na=False)].copy()
assign(ms,'clat','clng')
ms['setting']=ms.environ.apply(lambda s:'non-marine' if 'non-marine' in str(s) else 'marine' if 'marine' in str(s) else 'unclassified')
save('units',ms[['unit_id','col_id','unit_name','t_age','b_age','lith','environ','setting','clat','clng','polygon']])
assert not ((ms.t_age>=L)&(ms.b_age<=H)).any()
dm=load(src/'dmnew')
assert len(dm)==63627
dm['age']=pd.to_numeric(dm['Age (Ma)'],errors='coerce')
sten=dm[dm.age.between(1000,1200)].copy()
assign(sten,'ModLat','ModLon')
hit=sten[sten.age.between(L,H)]
sw=sten[sten.SiteName=='SW1604'].copy()
sw['inside']=sw.age.between(L,H)
assert len(hit)==5 and hit.SiteName.eq('SW1604').all()
save('shales',sw[['SampleID','SampleName','SiteName','ModLat','ModLon','age','inside','Formation','Facies','polygon','Al (wt%)','Fe(wt%)','Mo (ppm)','U (ppm)','V (ppm)']])
meta=[[i,f.record.prov_name,f.record.prov_group,f.record.continent] for i,f in enumerate(polys)]
meta.extend([[-1,'Outside polygons','',''],[-2,'Multiple polygons','',''],[-3,'Missing coordinates','','']])
m=pd.DataFrame(meta,columns=['id','province','group','continent'])
for key,x in [('PBDB_overlap',pb),('Macrostrat_overlap',ms),('DM_SED_1000_1200',sten),('DM_SED_inside',hit)]:
 m[key]=m.id.map(x.polygon.value_counts()).fillna(0).astype(int)
 assert m[key].sum()==len(x)
save('coverage',m)
print(m[(m.PBDB_overlap+m.Macrostrat_overlap+m.DM_SED_inside)>0].to_string(index=False))
print(ms.setting.value_counts(),ms.col_id.nunique(),min(ms.b_age-ms.t_age))
print(len(sten),m.query('id>=0 and DM_SED_1000_1200>0').shape)
print(sw[['age','Mo (ppm)','U (ppm)','V (ppm)']])
