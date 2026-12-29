"""Exhibition event extension of all frozen B2/B3 cells. No year or constants changed.
Sunset = existing geometric horizon. Literary Hasta/Mars hypotheses are diagnostic,
not observations; only sunset and event precedence are primary. No external ephemeris.
"""
import base64,csv,gzip,hashlib,json,logging
from pathlib import Path
from collections import Counter
import numpy as np
from dbm import DBM
from location_linked_trajectory import site,HASTINA,dawn_dusk,mono_band,wrap,V,SY
P=Path(__file__).resolve().parent
SRC=P/'derived/location_linked_trajectory'; OUT=P/'derived/karna_exhibition_audit';OUT.mkdir(exist_ok=True)
log=logging.getLogger('exhibition');log.setLevel(logging.INFO);log.propagate=False;log.addHandler(logging.FileHandler(OUT/'audit.log',mode='w'))
raw=gzip.decompress(base64.b64decode(''.join(p.read_text() for p in sorted(SRC.glob('witnesses.json.gz.b64.part*')))))
sha=hashlib.sha256(raw).hexdigest();assert sha==json.loads((SRC/'archive_manifest.json').read_text())['uncompressed_sha256']
R=[r for r in json.loads(raw) if r['tag']=='fixed48_local_day_native_varana'];assert len(R)==192
Q=[DBM(q=r['matrix'],o=r['open']) for r in R];assert all(q.close()==1 for q in Q)
Y=1;OR=6;ARR=7;VAR=10;IDS=[i for i in range(11) if i!=Y]
def pair_equal(x,y):
    return R[x]['lat']==R[y]['lat'] and R[x]['lon']==R[y]['lon'] and R[x]['month']==R[y]['month'] and np.allclose(Q[x].q[np.ix_(IDS,IDS)],Q[y].q[np.ix_(IDS,IDS)],rtol=0,atol=1e-8) and np.array_equal(Q[x].o[np.ix_(IDS,IDS)],Q[y].o[np.ix_(IDS,IDS)])
B2=[i for i,r in enumerate(R) if r['branch']==2];B3=[i for i,r in enumerate(R) if r['branch']==3]
unused=set(B3);pairs=[]
for i in B2:
    j=next(j for j in sorted(unused) if pair_equal(i,j));unused.remove(j);pairs.append((i,j))
assert not unused and len(pairs)==96
shifts=[Q[j].bounds(0,Y)[0]-Q[i].bounds(0,Y)[0] for i,j in pairs]
m=site(HASTINA);lo=min(q.bounds(0,ARR)[0] for q in Q);hi=max(q.bounds(0,VAR)[1] for q in Q)
days=np.arange(np.floor(lo)-1,np.ceil(hi)+1)
dawn,dusk=dawn_dusk(m,days);ns=m.lum(dusk,'Sun');nm=m.lum(dusk,'Moon');nphase=m.ph(dusk)
mars=m.graha(dusk,'Mars');marsep=np.abs(wrap(mars-ns));moonalt=m.hclock(dusk,'geo')
a,b=160.,173+1/3
stats=Counter();native=mono_band(m,lambda t:m.lum(t,'Moon'),float(dawn[0]),float(dusk[-1]),a,b,stats,step=.5)
# For chronological window, dusk lies after arrival and before Varana; a
# daylight instant must also follow arrival and precede this dusk.
def daylight_hits(origin,arr,var):
    # Intersect both continuous Hasta windows with daylight. VJ origin is
    # fixed in every retained cell; model starwin uses exact linear crossings.
    vw=[(u+origin,v+origin) for u,v in V.starwins(float(dawn[0])-origin,float(dusk[-1])-origin,a,b)]
    flag=np.zeros(len(days),dtype=bool);example={};min_gap=np.inf
    for l,h in native:
        for u,v in vw:
            if h<=arr or l>=var or v<=arr or u>=var:continue
            l2=max(l,u,arr);h2=min(h,v,var)
            min_gap=min(min_gap,max(0.,l2-h2))
            if l2>=h2:continue
            idx=np.flatnonzero((dawn<h2)&(dusk>l2)&(dusk<var))
            for k in idx:
                left=max(l2,dawn[k]);right=min(h2,dusk[k])
                if left<right:
                    flag[k]=True;example[int(k)]=(left+right)/2
    return flag,example,float(min_gap)
def extend(q,t,one_year=None):
    old=len(q.q);z=DBM(old+5);z.q[:old,:old]=q.q;z.o[:old,:old]=q.o
    birth,prep,show,end,next_event=range(old,old+5)
    def order(*seq):
        for i,j in zip(seq,seq[1:]):z.add(j,i,0,True)
    order(birth,Y,ARR,prep,show,end,next_event,VAR)
    z.interval(0,end,t,t,False,False)
    if one_year is not None:
        # After exhibition, guru-dakshina precedes installation; one year
        # from that narrative event is a sensitivity. E -> V > year necessary.
        z.add(VAR,next_event,-one_year,True)
    assert z.close()==1
    return bool(np.allclose(z.q[:old,:old],q.q,rtol=0,atol=1e-8) and np.array_equal(z.o[:old,:old],q.o))
def tithi(p):return np.floor(np.mod(p,360)/12).astype(int)+1
rows=[];cache={}
for i,r in enumerate(R):
    q=Q[i];arr,arrh,*_=q.bounds(0,ARR);origin,oh,*_=q.bounds(0,OR);varl,var,*_=q.bounds(0,VAR);yl,yh,*_=q.bounds(0,Y)
    assert arr==arrh and origin==oh and yl==yh
    key=(origin,arr,var)
    if key not in cache:
        dayflag,example,min_gap=daylight_hits(origin,arr,var)
        vm=V.lon(dusk-origin,V.M);vp=np.mod(V.E*(dusk-origin),360)
        cache[key]=(dayflag,example,vm,vp,min_gap)
    dayflag,example,vm,vp,min_gap=cache[key]
    window=(dusk>arr)&(dusk<var)
    hasta_ss=(nm>=a)&(nm<b);hasta_vj=(vm>=a)&(vm<b)
    t_ss,t_vj=tithi(nphase),tithi(vp)
    masks={'core_sunset':window,'any_daylight_joint_hasta':window&dayflag,
        'sunset_SS_hasta':window&hasta_ss,'sunset_VJ_hasta':window&hasta_vj,
        'sunset_joint_hasta':window&hasta_ss&hasta_vj,
        'sunset_joint_hasta_same_tithi':window&hasta_ss&hasta_vj&(t_ss==t_vj),
        'sunset_joint_hasta_moon_above_horizon':window&hasta_ss&hasta_vj&(moonalt>0),
        'sunset_joint_hasta_mars_within_10deg':window&hasta_ss&hasta_vj&(marsep<=10),
        'sunset_joint_hasta_mars_within_5deg':window&hasta_ss&hasta_vj&(marsep<=5),
        'SS_hasta_mars_within_5deg':window&hasta_ss&(marsep<=5),
        'SS_hasta_moon_above_horizon':window&hasta_ss&(moonalt>0),
        'core_app80_VJ_year':window&(dusk+V.Y<var),
        'core_app80_SS_year':window&(dusk+SY<var),
        'daylight_joint_hasta_app80_VJ_year':window&dayflag&(dusk+V.Y<var),
        'daylight_joint_hasta_app80_SS_year':window&dayflag&(dusk+SY<var)}
    row={'cell':i,'branch':r['branch'],'lat':r['lat'],'lon':r['lon'],'VJ_origin_days':origin,'nearest_SS_VJ_Hasta_window_gap_days':min_gap,'SS_minus_VJ_Moon_at_first_window_dusk_deg':float(wrap(nm[window][0]-vm[window][0])),'SS_minus_VJ_Moon_at_last_window_dusk_deg':float(wrap(nm[window][-1]-vm[window][-1]))}
    for name,mask in masks.items():
        idx=np.flatnonzero(mask);row[name]=int(len(idx))
        if len(idx):
            # representative exact DBM extension strictly below earliest Varana
            j=next((int(k) for k in idx if dusk[k]+(V.Y if name.endswith('VJ_year') else SY if name.endswith('SS_year') else 0)<varl),None)
            if j is not None:
                assert extend(q,float(dusk[j]),V.Y if name.endswith('VJ_year') else SY if name.endswith('SS_year') else None),(i,name)
    jx=np.flatnonzero(masks['sunset_joint_hasta']);row['joint_hasta_tithi_SS']=','.join(map(str,sorted(set(t_ss[jx]))));row['joint_hasta_tithi_VJ']=','.join(map(str,sorted(set(t_vj[jx]))))
    jx=np.flatnonzero(masks['sunset_joint_hasta_same_tithi']);row['common_hasta_tithis']=','.join(map(str,sorted(set(t_ss[jx]))))
    # A stipulated exact Karna age implies X=E-age < Y; no upper bound on X.
    # No such numerical age is asserted by the verse.
    for yy in (18,20,22,25,28,30,32,35,40):
        for clock,year in [('VJ',V.Y),('SS',SY)]:
            row[f'age_{yy}_{clock}_core']=int(np.sum(window&(dusk<yl+yy*year)))
            row[f'age_{yy}_{clock}_SS_hasta']=int(np.sum(masks['sunset_SS_hasta']&(dusk<yl+yy*year)))
    row['all_possible_tithis_SS']=','.join(map(str,sorted(set(t_ss[window]))));row['all_possible_tithis_VJ']=','.join(map(str,sorted(set(t_vj[window]))));row['SS_hasta_tithis']=','.join(map(str,sorted(set(t_ss[window & hasta_ss]))));row['VJ_hasta_tithis']=','.join(map(str,sorted(set(t_vj[window & hasta_vj]))))
    row['conditional_min_age_at_first_possible_sunset_VJ_years']=float((dusk[np.flatnonzero(window)[0]]-yl)/V.Y)
    rows.append(row);log.info('%s',row)
countkeys=list(masks)+[k for k in rows[0] if k.startswith('age_')]
summary={}
for br in (2,3):
    rr=[r for r in rows if r['branch']==br]
    summary[str(br)]={k:{'surviving_cells':sum(r[k]>0 for r in rr),'candidate_days_range':[min(r[k] for r in rr),max(r[k] for r in rr)]} for k in countkeys}
    summary[str(br)]['nearest_SS_VJ_Hasta_window_gap_days_range']=[min(r['nearest_SS_VJ_Hasta_window_gap_days'] for r in rr),max(r['nearest_SS_VJ_Hasta_window_gap_days'] for r in rr)]
    summary[str(br)]['conditional_min_age_at_first_possible_sunset_VJ_years_range']=[min(r['conditional_min_age_at_first_possible_sunset_VJ_years'] for r in rr),max(r['conditional_min_age_at_first_possible_sunset_VJ_years'] for r in rr)]
    for col in ['all_possible_tithis_SS','all_possible_tithis_VJ','SS_hasta_tithis','VJ_hasta_tithis']:
        summary[str(br)][col]=sorted(set(int(t) for r in rr for t in r[col].split(',') if t))
    summary[str(br)]['union_common_tithis']=sorted(set(int(t) for r in rr for t in r['common_hasta_tithis'].split(',') if t))
assert all(rows[i][k]==rows[j][k] for i,j in pairs for k in list(masks)), 'later-event counts differ unexpectedly'
result={'archive_sha256':sha,'unchanged_kernel_hashes':{f:hashlib.sha256((P/f).read_bytes()).hexdigest() for f in ['native_model.py','phase_model.py','variable_phase.py','vj.py','dbm.py','chronology.py','location_linked_trajectory.py']},
    'cells':len(R),'paired_projections_identical_except_Y':len(pairs),'Y_shift_days_range':[min(shifts),max(shifts)],'Hastinapura_existing_site':HASTINA,'unique_sunset_dates_computed':len(days),'chronological_envelope_days_from_K_reference':[lo,hi],
    'native_hasta_intervals':len(native),'angular_root_audit':dict(stats),
    'status':'primary: sunset and arrival/preparation/exhibition/Varana precedence. Hasta, same tithi, Moon altitude, Mars angular proximity, App80 year and hypothetical Karna ages are isolated sensitivities, not text attested.',
    'summary':summary}
(OUT/'results.json').write_text(json.dumps(result,indent=2)+'\n')
with (OUT/'cells.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
print(json.dumps(result,indent=2))
