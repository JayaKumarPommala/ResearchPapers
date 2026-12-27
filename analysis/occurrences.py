"""python analysis/occurrences.py ../cache. Clone spielmanlab/dragon into cache/dragon, commit 00cd07f4e807e5814b1a94cd7a9a2b3c4752b2ec. Requires pyreadr."""
import pandas as pd,pyreadr,hashlib,sys
from pathlib import Path
p=Path(sys.argv[1] if len(sys.argv)>1 else 'cache')/'dragon/R/sysdata.rda'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='ef7ed50388cf01397baa5a610f23bc050ad97898e7a978990f3b22d2623c8ef4'
out=Path(__file__).resolve().parents[1]/'docs/data'
d=pyreadr.read_r(str(p),use_objects=['med_data_cache'])['med_data_cache']
g=d[d.mineral_name.isin('Almandine Pyrope Grossular Spessartine Andradite Uvarovite Rutile'.split())&~d.locality_longname.str.contains('DS24|Khavchig|, Mongolia$',na=False,case=False)].copy()
g['lo']=(1000*g.min_age).round(6);g['hi']=(1000*g.max_age).round(6)
g=g[(g.lo<2500)&(g.hi>=1800)].copy()
assert (g.lo<=g.hi).all()
g['family']=g.mineral_name.map(lambda x:'Rutile' if x=='Rutile' else 'Garnet')
g['country']=g.locality_longname.str.split(', ').str[-1]
g.mindat_id=g.mindat_id.astype(int)
A,B=1972.949127,1955.885127
def overlap(z,t,w):return (z.hi>=t-w)&(z.lo<t+w)
def cover(z,t):return (z.lo<=t)&(z.hi>=t)
g['A']=overlap(g,A,10);g['B']=overlap(g,B,10);g['both']=cover(g,A)&cover(g,B)
g[['family','mineral_name','mindat_id','country','locality_longname','age_type','lo','hi','A','B','both']].to_csv(out/'clean-occurrences.csv',index=False)
def count(x):return x.mindat_id.nunique()
rows=[]
for family,z in g.groupby('family'):
 for w in (5,10,20):
  for t in [A,B]+[t for t in range(1800+w,2501-w,2*w) if min(abs(t-A),abs(t-B))>=2*w]:
   u=z[overlap(z,t,w)]
   rows.append(dict(family=family,width=w,age=t,sites=count(u),covers=count(z[cover(z,t)]),contained=count(z[(z.lo>=t-w)&(z.hi<t+w)]),countries=u.country.nunique()))
 print(family,len(z),count(z),count(z[z.both]),count(z[z.A&z.B]))
a=pd.DataFrame(rows);a.to_csv(out/'clean-occurrence-blocks.csv',index=False)
for k,d in a.query('width==10').groupby('family'):
 for _,x in d.head(2).iterrows():print(k,x.to_list(),sum(d.sites.iloc[2:]>=x.sites),sum(d.contained.iloc[2:]>=x.contained))
print(len(g),count(g),g.country.nunique())
# Exact full locality components only. A name match is metadata, never a polygon assignment.
units=pd.read_csv(out/'clean-cratons.csv')
res=[]
for _,row in units[units.id>=0].iterrows():
 z=g[g.locality_longname.apply(lambda s:row.province.casefold() in [part.strip().casefold() for part in s.split(',')])]
 t=A if row.label=='A' else B
 r=dict(id=row.id,province=row.province,label=row.label,width=row.width)
 for family in ('Garnet','Rutile'):
  sub=z[z.family==family]
  r[family+'_names']=count(sub)
  r[family+'_overlap']=count(sub[overlap(sub,t,row.width)]) if len(sub) else None
 res.append(r)
pd.DataFrame(res).to_csv(out/'clean-names.csv',index=False,float_format='%.0f')
