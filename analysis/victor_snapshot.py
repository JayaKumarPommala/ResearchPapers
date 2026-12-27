"""Optional source refresh. python analysis/victor_snapshot.py CACHE from repository root.
CACHE contains allunits, land.zip and its extracted Natural Earth land shapefile.
"""
from pathlib import Path
import pandas as pd, shapefile, shapely, hashlib, sys
from shapely.geometry import Point,Polygon
p=Path(sys.argv[1]);d=Path('docs/victor');b=d.parent/'bangiomorpha'
d.mkdir(exist_ok=True)
def write(name,df):df.to_csv(d/(name+'.csv'),index=False)
f=pd.read_csv(b/'fossils.csv');m=pd.read_csv(b/'units.csv');g=pd.read_csv(b/'shales.csv')
land=[]
for shape in shapefile.Reader(str(p/'ne_10m_land.shp')).shapes():
    ends=list(shape.parts)+[len(shape.points)]
    for i,k in zip(ends,ends[1:]):
        if k-i>100:
            poly=Polygon(shape.points[i:k])
            if poly.contains(Point(-75,70)):land.append(poly)
assert len(land)==1
bf=land[0]
def on(frame,x,y):return shapely.contains_xy(bf,frame[x],frame[y])
f['land_mask']=on(f,'lng','lat')
f['withdraw']=f.land_mask | f.collection_name.str.contains('Milne Inlet|Borden Peninsula',case=False)
f['correlated']=~f.withdraw & f.collection_name.str.contains('Bylot Island|Somerset Island')
f['treatment']=f.apply(lambda x:'Baffin excluded' if x.withdraw else 'Related succession' if x.correlated else 'Other basins',axis=1)
assert set(f[f.withdraw].collection_no)==set(range(227546,227556))
assert not on(m,'clng','clat').any() and on(g,'ModLon','ModLat').all()
write('locations',f[['collection_no','cc','collection_name','formation','polygon','records','land_mask','treatment']])
polys=pd.read_csv(b/'coverage.csv')[['id','province','group','continent']]
for key,frame in [('excluded_fossils',f[f.withdraw]),('related',f[f.correlated]),('other',f[~f.withdraw&~f.correlated]),('marine_units',m[m.setting=='marine']),('nonmarine_units',m[m.setting=='non-marine'])]:
    polys[key]=polys.id.map(frame.polygon.value_counts()).fillna(0).astype(int)
polys['chemistry_inside_off_island']=0
assert g.inside.sum()==5
write('inventory',polys)
t=pd.read_csv(d.parent/'six/comparison.csv').iloc[2]
l,h=t.younger_Ma,t.older_Ma
u=pd.read_csv(p/'allunits')
u=u[~on(u,'clng','clat')&u.lith.str.contains(r'\bsedimentary\b',na=False)].copy()
assert set(u[(u.t_age<=h)&(u.b_age>=l)].unit_id)==set(m.unit_id)
def terrain(x):return 'non-marine' if 'non-marine' in str(x) else 'marine' if 'marine' in str(x) else 'unknown'
u['setting']=u.environ.map(terrain)
write('unit_links',u[['unit_id','col_id','unit_name','clat','clng','t_age','b_age','units_above','units_below','environ','setting']])
sources=[]
for filename,url in [('land.zip','https://naturalearth.s3.amazonaws.com/10m_physical/ne_10m_land.zip'),('allunits','https://macrostrat.org/api/v2/units?age_top=1044.149127&age_bottom=1049.333127&response=long&format=csv')]:
    sources.append([filename,hashlib.sha256((p/filename).read_bytes()).hexdigest(),url])
write('sources',pd.DataFrame(sources,columns=['file','sha256','url']))
print(f.groupby('treatment').records.agg(['sum','size']),len(u))
print(polys[polys[['marine_units','nonmarine_units','related','other']].sum(axis=1)>0].to_string(index=False))
