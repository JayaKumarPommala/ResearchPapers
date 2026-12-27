"""From project root: python analysis/coincidence.py ../cache --clean
Same dependencies and inputs as cratons.py. Only writes inside docs/coincidence."""
from pathlib import Path
import subprocess,sys
subprocess.run(['sha256sum','--quiet','-c','frozen.sha256'],check=True)
assert '--clean' in sys.argv
# Reuse the frozen loaders and spatial join, stopping before any output.
exec(Path('analysis/roots.py').read_text().split('def calc(')[0])
exec('import shapefile,shapely'+Path('analysis/cratons.py').read_text().split('import shapefile,shapely')[1].split("save(m,'sites')")[0])
dest=Path('docs/coincidence')
regions={i for i,l in labels.items() if i>=0 and l[1] not in ('Kalahari Craton','Congo Craton') and i!=75}
ages={'A':A,'B':B,'R':1974}
minerals=pd.read_csv('atlas/minerals.csv')
assert not minerals.region.str.contains('DS24|Mongol|Khavchig',case=False).any()
minerals['scope']=np.select([minerals.region.str.contains('Limpopo|Ntem|Tanzania'),~minerals.Ma.between(1800,2500)],['held','outside'],'retain')
minerals['phase']=np.where(minerals.clock.str.startswith('Rutile'),'rutile','garnet')
rows=[];stats=[]
for w in (5,10,20):
 controls=[t for t in range(1800+w,2501-w,2*w) if min(abs(t-A),abs(t-B))>=2*w]
 def measure(t):
  z=choose(g,t,w).groupby(['unit','rock_class','sample_key']).eps_hf_t.median()
  return z.groupby(level=[0,1]).agg(['count','median']).to_dict('index'),choose(m,t,w).unit.value_counts().to_dict()
 pool={t:measure(t) for t in controls}
 for tag,t in ages.items():
  cs=[q for q in controls if abs(q-t)>=2*w]
  d,z=measure(t)
  for i,l in labels.items():
   if i<0:continue
   row=dict(id=i,province=l[0],group=l[1],continent=l[2],scope='retain' if i in regions else 'held',label=tag,width=w,sites=z.get(i,0),site_ge=sum(pool[q][1].get(i,0)>=z.get(i,0) for q in cs),blocks=len(cs))
   for lith,k in [('igneous','ig'),('detrital','det')]:
    key=i,lith
    v=d.get(key,dict(count=0,median=np.nan))
    c=[pool[q][0][key]['median'] for q in cs if pool[q][0].get(key,{}).get('count',0)>=3]
    row.update({k+'_n':v['count'],k:v['median'],k+'_blocks':len(c),k+'_le':sum(x<=v['median'] for x in c) if v['count']>=3 and len(c)>=5 else None})
   rows.append(row)
  for phase in ['rutile','garnet']:
   u=minerals.query("scope=='retain' and phase==@phase").assign(age=lambda x:x.Ma)
   def count(q):return choose(u,q,w).url.nunique()
   stats.append(dict(label=tag,width=w,phase=phase,rows=len(u),sources=u.url.nunique(),in_window=len(choose(u,t,w)),source_hits=count(t),ge=sum(count(q)>=count(t) for q in cs),blocks=len(cs),intervals=sum(abs(u.Ma-t)<=u.error),both=sum(abs(choose(u,t,w).Ma-t)<=choose(u,t,w).error)))
  minerals[tag+str(w)]=(minerals.Ma>=t-w)&(minerals.Ma<t+w)
  minerals[tag+'_interval']=abs(minerals.Ma-t)<=minerals.error
df=pd.DataFrame(rows)
keys=['id','label','width']
old=pd.read_csv(out/'clean-cratons.csv').query('id>=0').set_index(keys).sort_index()
new=df.query("label!='R'").set_index(keys).sort_index()
pd.testing.assert_frame_equal(old[new.columns.drop('scope')].fillna(''),new.drop(columns='scope').fillna(''),check_dtype=False,atol=1e-7)
for name,table in [('features',df),('minerals',minerals),('controls',pd.DataFrame(stats))]:
 table.to_csv(dest/(name+'.csv'),index=False,float_format='%.8g')
print(len(regions),len(df))
print(pd.DataFrame(stats).query('width==10'))
print(df.query("scope=='retain' and width==10 and sites>0")[['province','label','sites']])
# Separate sensitivity. Table 2 of Skublov et al., each system separately.
import json
extra=[]
for sample,clocks in [('SM-215/10/19',[(1907,50),(1941,35),(1978,49)]),('MU-08/4/2/1',[(1794,40),(1795,25),(1796,28)]),('MU-08/4/2/20',[(1837,47),(1845,27),(1855,22)])]:
 for system,(age,err) in zip(['206Pb/238U','207Pb/235U','207Pb/206Pb'],clocks):
  extra.append(dict(sample=sample,clock=system,Ma=age,error_2s=err,**{tag+str(w):1800<=age<=2500 and t-w<=age<t+w for tag,t in ages.items() for w in (5,10,20)},**{tag+'_interval':abs(age-t)<=err for tag,t in ages.items()}))
pd.DataFrame(extra).to_csv(dest/'timan.csv',index=False)
# Embed short arrays to support offline filtering
tables=[df[['id','province','group','continent','scope','label','width','sites','site_ge','blocks','ig_n','ig','ig_le','ig_blocks','det_n','det','det_le','det_blocks']],minerals[['region','clock','Ma','error','interpretation','url','scope']],pd.DataFrame(stats)]
payload='['+','.join(x.to_json(orient='values',force_ascii=False) for x in tables)+']'
(dest/'index.html').write_text(Path('analysis/coincidence.html').read_text().replace('%%DATA%%',payload))
