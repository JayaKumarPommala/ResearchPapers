"""Extend all 192 frozen B2/B3 cells using the existing DBM and native site clock.
No constants, phase origins, or original birth positions are modified.
Numeric alternatives to CE 1.107.22 are isolated hypotheses.
"""
import base64,csv,gzip,hashlib,json,logging
from collections import defaultdict
from pathlib import Path
import numpy as np
from location_linked_trajectory import site,dawn_dusk,HASTINA,DBM
from native_model import D,REV
import vj as V

P=Path(__file__).resolve().parent
src=P/'derived/location_linked_trajectory'
out=P/'derived/gandhari_kunti_audit';out.mkdir(exist_ok=True)
logging.basicConfig(filename=out/'audit.log',filemode='w',level=logging.INFO,format='%(message)s',force=True)
files=['native_model.py','phase_model.py','variable_phase.py','vj.py','dbm.py','libdbm.so','chronology.py','location_linked_trajectory.py']
def hashes():
    return {f:hashlib.sha256((P/f).read_bytes()).hexdigest() for f in files}
before_hash=hashes()
raw=gzip.decompress(base64.b64decode(''.join(p.read_text() for p in sorted(src.glob('witnesses.json.gz.b64.part*')))))
sha=hashlib.sha256(raw).hexdigest()
assert sha==json.loads((src/'archive_manifest.json').read_text())['uncompressed_sha256']
R=[r for r in json.loads(raw) if r['tag']=='fixed48_local_day_native_varana'];assert len(R)==192
Y,H=1,4
syn={'VJ':360/V.E,'SS':D/(REV['Moon']-REV['Sun'])}
# Durations, not calendar epochs. Twelve-lunation and 360-day years are
# separate non-promoted sensitivity tests, not translations of samvatsara.
clocks={'VJ_solar':(V.Y,syn['VJ']), 'SS_mean_solar':(D/REV['Sun'],syn['SS']),
        'VJ_12_lunations':(12*syn['VJ'],syn['VJ']), 'SS_12_lunations':(12*syn['SS'],syn['SS']),
        'VJ_13_lunations':(13*syn['VJ'],syn['VJ']), 'SS_13_lunations':(13*syn['SS'],syn['SS']),
        'schematic_360':(360.,30.)}
scens=['order_only','same_day_years_jar_free','jar_same_two_years','jar_at_least_two_years',
       'jar_one_year_trial','jar_one_year_trial_gestation_9_10_months',
       'jar_second_running_year_trial']
def fixed(q,i,j,v):q.interval(i,j,v,v,False,False)
def order(q,a,b,strict=True):q.add(b,a,0.,strict)
def bounds(q,a,b):return [float(v) for v in q.bounds(a,b)[:2]]
def extend(q,num):
    n=len(q.q);z=DBM(n+num);z.q[:n,:n]=q.q;z.o[:n,:n]=q.o
    return z,range(n,n+num)
def same_projection(q,z):
    n=len(q.q)
    return np.allclose(q.q,z.q[:n,:n],rtol=0,atol=1e-8) and np.array_equal(q.o,z.o[:n,:n])
def same_day(m,ht,t,mode):
    # H local midday is an exact inherited coordinate. Identify local day at
    # Shatashringa proxy, transfer the same day label to Hastinapura.
    ds=np.arange(np.floor(t)-2,np.floor(t)+3,dtype=float)
    ud,us=dawn_dusk(m,ds);hd,hs=dawn_dusk(ht,ds)
    if mode=='simultaneous':return t,t,False
    if mode=='sunrise':
        k=np.flatnonzero((ud[:-1]<=t)&(t<ud[1:]))
        assert len(k)==1
        i=int(k[0]);return float(hd[i]),float(hd[i+1]),True
    if mode=='midnight':
        um=m.solar_event(ds);hm=ht.solar_event(ds)
        k=np.flatnonzero((um[:-1]<=t)&(t<um[1:]))
        assert len(k)==1
        i=int(k[0]);return float(hm[i]),float(hm[i+1]),True
    if mode=='daylight':
        k=np.flatnonzero((ud<=t)&(t<us))
        assert len(k)==1
        i=int(k[0]);return float(hd[i]),float(hs[i]),True
    raise ValueError(mode)

def apply(q,lo,hi,op,yr,mm,sc):
    z,ids=extend(q,6)
    G,C,X,J,Du,CB=ids
    # G Gandhari conception; C Kunti Dharma invocation (conception proxy);
    # X expulsion; J first vessel deposition; Du Duryodhana birth;
    # CB Kunti Vayu invocation (conception proxy). No exact time for either.
    for a,b in [(G,C),(C,Y),(Y,X),(X,J),(J,Du),(Y,CB),(CB,H)]:
        order(z,a,b,strict=(a,b)!=(X,J))
    z.interval(0,Du,lo,hi,False,op)
    if sc!='order_only':
        fixed(z,G,C,yr);fixed(z,G,X,2*yr)
    if sc=='jar_same_two_years':fixed(z,J,Du,2*yr)
    elif sc=='jar_at_least_two_years':z.add(Du,J,-2*yr,False)
    elif sc.startswith('jar_one_year_trial'):
        fixed(z,J,Du,yr)
        if sc.endswith('9_10_months'):z.interval(C,Y,9*mm,10*mm,False,False)
    elif sc=='jar_second_running_year_trial':z.interval(J,Du,yr,2*yr,False,True)
    return z,(G,C,X,J,Du,CB)

ht=site(HASTINA)
rows=[];stats=defaultdict(lambda:{'tested':0,'pass':0,'fail':0,'unchanged':0,'jar_bounds':[],'Kunti_invocation_to_birth_bounds':[],'Y_to_D_bounds':[]})
site_rows=[]
for i,r in enumerate(R):
    q=DBM(q=r['matrix'],o=r['open']);assert q.close()==1
    assert q.witness() is not None
    t,tu,*_=q.bounds(0,H);assert t==tu
    m=site((r['lat'],r['lon']))
    # Native noon and inherited natal stars must remain consistent.
    assert abs(float(m.loc(t)[0])-12)<1e-6
    assert 120<=float(m.lum(t,'Moon'))<133+1/3
    assert 120<=float(m.graha(t,'Jupiter'))<150
    y,yu,*_=q.bounds(0,Y);assert y==yu
    assert 226+2/3<=float(m.lum(y,'Moon'))<240
    k,ku,*_=q.bounds(0,3);assert k==ku
    assert 40<=float(m.lum(k,'Moon'))<53+1/3
    v,vu,*_=q.bounds(0,6);assert v==vu
    for mode in ['sunrise','midnight','daylight','simultaneous']:
        lo,hi,op=same_day(m,ht,t,mode)
        assert lo<=t<=hi
        site_rows.append(dict(cell=i,branch=r['branch'],lat=r['lat'],lon=r['lon'],mode=mode,
            Y_to_Bhima=t-y,Y_to_D_min=lo-y,Y_to_D_max=hi-y,upper_open=op,
            native_moon=[float(ht.lum(a,'Moon')) for a in (lo,hi)],native_elongation=[float(ht.ph(a)) for a in (lo,hi)],
            VJ_moon=[float(V.lon(a-v,V.M)) for a in (lo,hi)],VJ_elongation=[float(V.E*(a-v)%360) for a in (lo,hi)]))
        for clock,(yr,mm) in clocks.items():
            for sc in scens:
                z,ids=apply(q,lo,hi,op,yr,mm,sc)
                status=z.close();assert status in (0,1,-1)
                G,C,X,J,Du,CB=ids
                key=f"B{r['branch']}|{mode}|{clock}|{sc}"
                s=stats[key];s['tested']+=1;s['pass']+=int(status==1);s['fail']+=int(status!=1)
                row=dict(cell=i,branch=r['branch'],day_mode=mode,clock=clock,scenario=sc,status=status,
                    Y_Bhima=t-y,min_required_jar=2*yr if sc in ('jar_same_two_years','jar_at_least_two_years') else None,
                    minimum_excess_days=2*yr-(hi-y) if sc in ('jar_same_two_years','jar_at_least_two_years') else None)
                if status==1:
                    same=bool(same_projection(q,z));s['unchanged']+=int(same)
                    # New absolute coordinates can be unbounded in order-only.
                    # Relative quantities below remain finite except C->Y there.
                    row.update(projection_unchanged=same,Y_to_D=bounds(z,Y,Du),jar=bounds(z,J,Du),Kunti_invocation_to_birth=bounds(z,C,Y))
                    for label,col in [('Y_to_D_bounds','Y_to_D'),('jar_bounds','jar'),('Kunti_invocation_to_birth_bounds','Kunti_invocation_to_birth')]:s[label].append(row[col])
                    assert same,(i,key)
                rows.append(row);logging.info('%s cell=%d %s',key,i,row)
# Independent age-policy contradiction: original age() intersects VJ lower
# bounds and SS upper bounds. Even a deliberately broad +/-2-day same-day
# allowance cannot bridge a strict two-solar-year jar. No natal phases used.
age_policy=[]
for mode,ages in [('completed',(16,15)),('running',(15,14))]:
    for clock,(yr,mm) in clocks.items():
        z=DBM(5); F,Y0,H0,Du0,J0=range(5)
        for i,a in zip((Y0,H0),ages):
            z.interval(i,F,a*V.Y,(a+1)*(D/REV['Sun']))
        z.interval(H0,Du0,-2,2,False,False)
        z.add(J0,Y0,0,True)
        assert z.close()==1
        cap=float(z.bounds(Y0,Du0)[1])
        z.add(Du0,J0,-2*yr,False)
        status=z.close()
        age_policy.append(dict(age_mode=mode,clock=clock,upper_Y_to_D_days=cap,jar_min_days=2*yr,deficit_days=2*yr-cap,status=status,same_day_allowance_days=2))
assert before_hash==hashes()
def noninf(x):return x if np.isfinite(x) else None
for s in stats.values():
    for key in ['jar_bounds','Kunti_invocation_to_birth_bounds','Y_to_D_bounds']:
        rr=s[key];s[key]=[noninf(min(x[0] for x in rr)),noninf(max(x[1] for x in rr))] if rr else None
for r in rows:
    for key in ('Y_to_D','jar','Kunti_invocation_to_birth'):
        if key in r:r[key]=[noninf(v) for v in r[key]]
def rng(rows,key):return [min(r[key] for r in rows),max(r[key] for r in rows)]
summary={}
for b in (2,3):
    summary[str(b)]={}
    for mode in ['sunrise','midnight','daylight','simultaneous']:
        rr=[r for r in site_rows if r['branch']==b and r['mode']==mode]
        summary[str(b)][mode]={'cells':len(rr),'Y_to_Bhima':rng(rr,'Y_to_Bhima'),
            'Y_to_D':[min(r['Y_to_D_min'] for r in rr),max(r['Y_to_D_max'] for r in rr)],
            'minimum_deficit_days':{c:2*y-max(r['Y_to_D_max'] for r in rr) for c,(y,mm) in clocks.items()}}
        for key in ['native_moon','native_elongation','VJ_moon','VJ_elongation']:
            # No wrap in this one-day natal arc (checked for each clock).
            assert all(r[key][0]<=r[key][1] for r in rr)
            summary[str(b)][mode][key]=[min(r[key][0] for r in rr),max(r[key][1] for r in rr)]
result=dict(scope='All 192 retained B2/B3 cells, not a re-search of rejected families; twins excluded.',
    cells=len(R),unique_locations=len({(r['lat'],r['lon']) for r in R}),tests=len(rows),archive_sha256=sha,
    existing_engine_hashes=before_hash,hashes_unchanged=True,clock_year_and_month_days=clocks,
    branch_summary=summary,scenarios=dict(stats),age_policy_only=age_policy,
    note='No fixed Kunti gestation or one-year jar duration in stated CE verses. One-year/9–10-month and ordinal interpretations are sensitivity only. Same-day is not exact instant; upper bounds of day intervals open.')
(out/'results.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
for filename,items in [('cells.csv',rows),('same_day.csv',site_rows)]:
    with (out/filename).open('w',newline='') as f:
        keys=list(dict.fromkeys(k for row in items for k in row))
        w=csv.DictWriter(f,fieldnames=keys);w.writeheader();w.writerows(items)
print('tests',len(rows),'hashes unchanged',before_hash==hashes())
for b in ('2','3'):
    print('B'+b,'sunrise',summary[b]['sunrise'])
    for clock in clocks:
        print(clock,{sc:(stats[f'B{b}|sunrise|{clock}|{sc}']['pass'],stats[f'B{b}|sunrise|{clock}|{sc}']['Kunti_invocation_to_birth_bounds']) for sc in scens})
