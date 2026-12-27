"""Independent, fixed-centre comparisons. Run after test_dates.py, same cache directory."""
from pathlib import Path
import sys,hashlib,urllib.request
import pandas as pd
import numpy as np
from scipy.special import ndtr
cache=Path(sys.argv[1] if len(sys.argv)>1 else 'cache')
out=Path(__file__).resolve().parents[1]/'docs/data'
def read(name,digest,**kw):
 p=cache/name
 if hashlib.sha256(p.read_bytes()).hexdigest()!=digest:raise ValueError(name)
 return pd.read_csv(p,**kw)
if not (cache/'trace.csv').exists():
 urllib.request.urlretrieve('https://raw.githubusercontent.com/cverdel/zircon_petrochronology/dd7da35e477fee208fa1b04e0d023e107b5e42c8/zircon_data_table_v0.csv',cache/'trace.csv')
r=read('trace.csv','393d92d0961d062e3ed53ca0ac9692da3f6e3e94992b4771b4687557f939fd98',encoding='latin1')
r=r[(r.Lu>0)&(r.Dy>0)&r.Selected_age.between(1800,2500)].copy()
clean='--clean' in sys.argv
if clean:
 r=r[~r.Analysis.fillna('').str.contains('DS24',case=False)&~r.Sample.fillna('').astype(str).str.contains('DS24',case=False)].copy()
r['ratio']=(r.Lu/r.Dy)/(.0254/.254)
r['low']=(r.Lu<20)&(r.ratio<3.5)
r['strict']=(r.Lu<10)&(r.ratio<3.5)
r['age']=r.Selected_age
g=read('grains.gz','96dc1d6de622f2043b336a5ea1a5c555c80c58cf5941da90da5cb3cbfdbd4b25',skiprows=3)
s=read('samples.gz','19183f450a9caf39d0d3fdf9551063819819be7c01551acb0e59dfdd26aa5fd7',skiprows=3)
g=g[g.age_ma.between(1800,2500)&g.eps_hf_t.notna()].merge(s[['sample_key','continent']],on='sample_key',validate='many_to_one')
if clean:
 g=g[~g.sample_key.isin(s.loc[s.country.str.contains('Mongol',case=False,na=False)|s.geol_subunit.str.contains('Khavchig|DS24',case=False,na=False),'sample_key'])].copy()
g['age']=g.age_ma
A,B=1972.949127,1955.885127
def choose(d,t,w):
 return d[(d.age>=t-w)&(d.age<t+w)]
def calc(t,w):
 z=choose(r,t,w)
 d=choose(g,t,w)
 det=d[d.rock_class=='detrital']
 ig=d[d.rock_class=='igneous']
 sample=det.groupby('sample_key').eps_hf_t.median()
 return dict(age=t,width=w,n=len(z),hits=z.low.sum(),dual=z.low.mean(),strict=z.strict.mean(),lu=z.Lu.median(),ratio=z.ratio.median(),balanced=z.groupby('Reference').low.mean().mean(),uncertainty=z.Age_2s_error.median(),studies=z.Reference.nunique(),det_n=len(det),det=det.eps_hf_t.median(),sample_n=len(sample),sample=sample.median(),negative=(sample<0).mean(),ign_n=len(ig),ign=ig.groupby('sample_key').eps_hf_t.median().median())
def save(rows,name):
 pd.DataFrame(rows).to_csv(out/(('clean-' if clean else '')+name+'.csv'),index=False,float_format='%.8f')
trials=[];loo=[];results=[];summary=[];changes=[]
for w in (5,10,20):
 # Non-overlapping, floor-aligned control blocks, excluding windows overlapping either target.
 controls=pd.DataFrame([calc(t,w) for t in range(1800+w,2501-w,2*w) if min(abs(t-A),abs(t-B))>=2*w])
 trials+=controls.to_dict('records')
 for label,t in [('A',A),('B',B)]:
  z=choose(r,t,w);d=choose(g,t,w);det=d[d.rock_class=='detrital']
  row=calc(t,w)
  a=r.dropna(subset=['Age_2s_error']);a=a[a.Age_2s_error>0]
  prob=ndtr(2*(t+w-a.age)/a.Age_2s_error)-ndtr(2*(t-w-a.age)/a.Age_2s_error)
  row.update(label=label,soft=np.average(a.low,weights=prob),expected_n=prob.sum(),shared=len(choose(z,B if label=='A' else A,w)),spans_both=((z.age-z.Age_2s_error<=B)&(z.age+z.Age_2s_error>=A)).sum())
  results.append(row)
  for col in ['dual','strict','lu','ratio','balanced','det','sample','negative','ign']:
   c=controls[col].dropna()
   summary.append(dict(label=label,width=w,metric=col,value=row[col],controls=len(c),median=c.median(),at_least=sum(c>=row[col]),at_most=sum(c<=row[col])))
  for group in z.Reference.dropna().unique():
   rest=z[z.Reference!=group]
   loo.append(dict(label=label,width=w,metric='dual',excluded=group,removed=len(z)-len(rest),value=rest.low.mean()))
  for group in det.continent.dropna().unique():
   rest=det[det.continent!=group]
   loo.append(dict(label=label,width=w,metric='sample',excluded=group,removed=len(det)-len(rest),value=rest.groupby('sample_key').eps_hf_t.median().median()))
  for direction,mid in [('younger',t-w/2),('older',t+w/2)]:
   changes.append(dict(label=label,side=direction,**calc(mid,w/2)))
save(trials,'blocks');save(loo,'sensitivity');save(results,'epochs');save(summary,'ranks');save(changes,'halves')
save([calc(t,10) for t in range(1810,2500,20)],'profile')
print(pd.DataFrame(results).round(3).to_string(index=False))
# Primary contrast: younger minus older. Compare to the same split in each complete block.
contrast=[]
for t in [A,B]+[q['age'] for q in trials if q['width']==10]:
 y,o=calc(t-5,5),calc(t+5,5)
 contrast.append(dict(age=t,**{k:y[k]-o[k] for k in ['dual','balanced','sample','ign']}))
save(contrast,'contrasts')
# Check which study supplies the low-Lu signals; no identifying sample data exported.
refs=[]
for label,t in [('A',A),('B',B)]:
 for study,z in choose(r,t,10).groupby('Reference'):
  refs.append(dict(label=label,study=study,n=len(z),low=z.low.sum(),strict=z.strict.sum()))
save(refs,'studies')
# Verify the dominant source against the analysis labels, then recompute matched controls.
ds=(r.Reference=='Bold et al 2016 Lith')&r.Analysis.str.startswith('DS24 ',na=False)
audit=[]
for t in [A,B]+[q['age'] for q in trials if q['width']==10]:
 z=choose(r,t,10);d=z[~ds.loc[z.index]]
 audit.append(dict(age=t,without=len(d),remaining_hits=d.low.sum(),share=d.low.mean(),removed=len(z)-len(d),removed_hits=z.low.sum()-d.low.sum()))
if not clean: save(audit,'ds24')
