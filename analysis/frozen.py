"""Frozen scope. Run after cratons.py and occurrences.py with same cache directory."""
from pathlib import Path
import hashlib,sys,pandas as pd,numpy as np,json
root=Path(__file__).resolve().parents[1]
out=root/'docs/data'
cache=Path(sys.argv[1] if len(sys.argv)>1 else 'cache')
A,B=1972.949127,1955.885127
names=['Oceanology','Crustal reworking','Mountain-root mineralogy','Oxygenation','Mountain building','Sedimentology','Geochemistry','Geological evidence']
config=dict(scope=names,targets_Ma=[A,B],primary_half_width_Myr=10,sensitivity=[5,20],domain=[1800,2500],window='lower inclusive, upper exclusive',grid='2w blocks starting at 1800, no overlap with either target',exclude='DS24',Lu_ppm_lt=20,normalized_Lu_Dy_lt=3.5,normalization=[0.0254,0.254],input_baseline='664e05ff18b0df4925d28fec548cccd7c52ec406')
(root/'atlas/freeze.json').write_text(json.dumps(config,indent=2)+'\n')
(out/"freeze.json").write_bytes((root/"atlas/freeze.json").read_bytes())
load=lambda k:pd.read_csv(out/(k+'.csv'))
hfile=cache/'heights.csv'
assert hashlib.sha256(hfile.read_bytes()).hexdigest()=='0ea2848202d263918a01aef1186086cc111296814585dd7dc9e70814146f01b6'
h=pd.read_csv(hfile)
h=h[h.Age_Ma.between(1800,2500)&h.Lat.notna()&h.Lon.notna()&~(h.Lat.between(41,53)&h.Lon.between(87,120))].copy()
h['cell']=(h.Lat//5)*100+(h.Lon//5)
ctx=load('context')
pt=load('clean-sites')
blocks=load('clean-blocks')
epochs=load('clean-epochs')
assert set(epochs.age)=={A,B}
assert list(epochs.query('width==10').hits)==[1,5]
metrics=[('S34_long',1,'δ³⁴S series','‰'),('sample',2,'Detrital εHf','ε'),('ign',2,'Igneous εHf','ε'),('dual',3,'Zircon screen','%'),('Sulfate',4,'Sulfate Δ′¹⁷O','‰'),('high',5,'Cell median P95','km'),('crust',5,'Crust median','km'),('Volume3000',6,'Preserved volume','source units'),('Soil',7,'Paleosol CIA','index'),('lu',7,'Zircon Lu','ppm'),('sites',8,'P–T localities','entries'),('outside',8,'Outside North China','entries')]
results=[];controls=[]
for w in [5,10,20]:
 c=blocks[blocks.width==w]
 assert list(c.age)==[x for x in range(1800+w,2501-w,2*w) if min(abs(x-A),abs(x-B))>=2*w]
 def measure(row):
  t=row.age
  def pick(d,a):return d[(a>=t-w)&(a<t+w)]
  s=pick(h,h.Age_Ma);m=pick(pt,pt.age);z=pick(ctx,ctx.age)
  cells=s.groupby('cell').Isostatic_Elevation_absolute_km.median()
  d=dict(age=t,width=w,high=cells.quantile(.95),crust=s.Predicted_Crustal_Thickness.median(),sites=len(m),outside=sum(~m.NCC),sample=row.sample,ign=row.ign,dual=row.dual*100,lu=row.lu)
  for k in ('S34_long','Sulfate','Volume3000','Soil'):
   vals=z[z.id==k].y
   d[k]=vals.mean()
  return d
 comp=pd.DataFrame([measure(row) for row in c.itertuples()])
 controls.extend(comp.to_dict('records'))
 for e in epochs[epochs.width==w].itertuples():
  r=measure(e)
  for k,i,name,unit in metrics:
   v=r[k];a=comp[k].dropna();direction='≤' if k in ('sample','ign','lu') else '≥'
   rank=(a<=v).sum() if direction=='≤' else (a>=v).sum()
   sparse=k in ('S34_long','Sulfate','Soil')
   results.append([names[i-1],name,e.label,w,v,unit,len(a),direction,rank if pd.notna(v) and not sparse else None,'context only' if sparse else 'descriptive'])
pd.DataFrame(results,columns=['field','metric','label','width','value','unit','blocks','direction','tail','use']).to_csv(out/'clean-fields.csv',index=False,float_format='%.8f')
pd.DataFrame(controls).to_csv(out/'clean-field-controls.csv',index=False,float_format='%.8f')
print(pd.read_csv(out/'clean-fields.csv').query('width==10')[['metric','label','value','tail']].to_string(index=False))
