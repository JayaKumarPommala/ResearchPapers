"""Replay archived B2/B3 cells in existing DBM and native phase model.
No natal/planetary constants, phase origins, or absolute calendar dates changed.
Each chronology alternative is explicitly conditional, not a new hard textual rule.
"""
import base64,gzip,hashlib,json,logging
from collections import defaultdict,Counter
from pathlib import Path
import numpy as np
from location_linked_trajectory import site,MATHURA,DBM
from native_model import D,REV
from chronology import mono_band
import vj as V

P=Path(__file__).resolve().parent
src=P/'derived/location_linked_trajectory'
out=P/'derived/appendix67_bidirectional_audit';out.mkdir(exist_ok=True)
logging.basicConfig(filename=out/'audit.log',filemode='w',level=logging.INFO,format='%(message)s',force=True)
frozen=['native_model.py','phase_model.py','variable_phase.py','vj.py','dbm.py','libdbm.so','chronology.py','location_linked_trajectory.py','grammar_linked_trajectory.py']
def hashes():return {f:hashlib.sha256((P/f).read_bytes()).hexdigest() for f in frozen}
before=hashes()
raw=gzip.decompress(base64.b64decode(''.join(p.read_text() for p in sorted(src.glob('witnesses.json.gz.b64.part*')))))
sha=hashlib.sha256(raw).hexdigest();assert sha==json.loads((src/'archive_manifest.json').read_text())['uncompressed_sha256']
rows=[r for r in json.loads(raw) if r['tag']=='fixed48_local_day_native_varana'];assert len(rows)==192
Y,B,K,H,A,O,F,X=1,2,3,4,5,6,7,10 # X = Varana departure, NOT escape
sy=D/REV['Sun'];sm=D/(REV['Moon']-REV['Sun']);vm=360/V.E
clocks={'VJ_solar':(V.Y,vm),'SS_solar':(sy,sm),'VJ_12_lunations':(12*vm,vm),'SS_12_lunations':(12*sm,sm),'VJ_13_lunations':(13*vm,vm),'SS_13_lunations':(13*sm,sm),'schematic_360':(360.,30.)}
m=site(MATHURA)
records=[];agg=defaultdict(lambda:dict(tested=0,passed=0,lower=[],upper=[]))
def bounds(q,i,j):return [float(t) for t in q.bounds(i,j)[:2]]
def report(r,key,passed,val=None):
    s=agg[f"B{r['branch']}|{key}"];s['tested']+=1;s['passed']+=int(passed)
    if val is not None:s['lower'].append(val[0]);s['upper'].append(val[1])
    logging.info('B%s lat=%s lon=%s %s %s %s',r['branch'],r['lat'],r['lon'],key,passed,val)
def fix(q,i,j,d):q.interval(i,j,d,d,False,False)
def extended(q,n):
    z=DBM(len(q.q)+n);k=len(q.q);z.q[:k,:k]=q.q;z.o[:k,:k]=q.o
    return z,list(range(k,k+n))
def test_band(q,i,j,l,u):
    z=q.copy();z.interval(i,j,l,u,False,l!=u);return z.close()==1
def inter(xs,ys):
    return [(max(a,c),min(b,d)) for a,b in xs for c,d in ys if max(a,c)<min(b,d)]
def native_moon(t):return float(m.lum(t,'Moon'))
def vj_moon(t,o):return float(V.lon(t-o,V.M))
def inband(x,ab):return ab[0]<=x<ab[1]
push=(93+1/3,106+2/3);shr=(280.,293+1/3)
# Check projections excluding Y: exact equality to 1e-8 days, open flags intact.
paired=0
b2=[r for r in rows if r['branch']==2];b3=[r for r in rows if r['branch']==3]
idx=[i for i in range(len(b2[0]['matrix'])) if i!=Y]
for a in b2:
    matches=[b for b in b3 if a['lat']==b['lat'] and a['lon']==b['lon'] and np.allclose(np.array(a['matrix'])[np.ix_(idx,idx)],np.array(b['matrix'])[np.ix_(idx,idx)],rtol=0,atol=1e-8) and np.array_equal(np.array(a['open'])[np.ix_(idx,idx)],np.array(b['open'])[np.ix_(idx,idx)])]
    if matches:paired+=1
assert paired==96
for r in rows:
    q=DBM(q=r['matrix'],o=r['open']);assert q.close()==1
    y=q.bounds(0,Y)[0];o=q.bounds(0,O)[0]
    # Exact year spacing is not enforced when years are nominal labels.
    for clock,(yr,mo) in clocks.items():
        for name,i,j in [('Y-H',Y,H),('H-A',H,A)]:
            report(r,f'{clock}/exact_one_year/{name}',test_band(q,i,j,yr,yr),bounds(q,i,j))
        for name,i,j in [('B-K',B,K),('K-A',K,A)]:
            for typ,target in [('synodic',3*mo),('civil',90.),('solar',yr/4)]:
                report(r,f'{clock}/three_months/{typ}/{name}',test_band(q,i,j,target,target),bounds(q,i,j))
                slack=mo if typ=='synodic' else 30 if typ=='civil' else yr/12
                report(r,f'{clock}/three_months_counted/{typ}/{name}',test_band(q,i,j,target-slack,target+slack),bounds(q,i,j))
        for label,ages in [('completed',(16,15,14)),('mixed_locatives',(16,14,13)),('running',(15,14,13))]:
            z=q.copy()
            for i,n in zip((Y,H,A),ages):z.interval(i,F,n*yr,(n+1)*yr)
            report(r,f'{clock}/arrival/{label}',z.close()==1,bounds(q,Y,F))
        report(r,f'{clock}/arrival_to_departure/exact13',test_band(q,F,X,13*yr,13*yr),bounds(q,F,X))
        report(r,f'{clock}/arrival_to_departure/completed13',test_band(q,F,X,13*yr,14*yr),bounds(q,F,X))
        # App.67 lines 52-56: 6m after escape, 6m Ekacakra, 1y Panchala,
        # 5y with Dhartarashtras, 23y Indraprastha, 12+1y exile.
        # End of exile <= late battle event <= start of reign. No forced zero gaps.
        # 36y reign plus 6m before final milestone T (conditional serial sum).
        for jar in ('include_lac_year','omit_lac_year'):
            lac=yr if jar=='include_lac_year' else 0.
            for overlap in ('serial','overlap_six_months'):
                pre=42*yr+(12 if overlap=='serial' else 6)*mo
                post=36*yr+6*mo
                # Bounds on minimum time needed from Y birth via departure.
                minimum=[v+lac+pre+post for v in bounds(q,Y,X)]
                report(r,f'{clock}/{jar}/{overlap}/minimum_age_minus_108y',minimum[0]<=108*yr,[v-108*yr for v in minimum])
                for life,lo,hi in [('exact108',108*yr,108*yr),('completed108',108*yr,109*yr),('ordinal108',107*yr,108*yr)]:
                    z,ids=extended(q,4);E,W,R,T=ids
                    fix(z,X,E,lac+pre)
                    z.add(W,E,0,False);z.add(R,W,0,False);fix(z,R,T,post)
                    z.interval(Y,T,lo,hi,False,lo!=hi)
                    st=z.close()==1
                    key=f'{clock}/{jar}/{overlap}/{life}'
                    report(r,key,st,bounds(z,0,W) if st else None)
                    # Native/VJ Moon pair Puṣya -> Śravaṇa 42 elapsed days.
                    # This is separately an exact interval trial; day-label tolerance below.
                    if st and clock in ('VJ_solar','SS_solar'):
                        l,u=bounds(z,0,W)
                        assert u-l<1500
                        roots=Counter()
                        ss=mono_band(m,lambda t:m.lum(t,'Moon'),l,u, *shr,roots,step=.5) if u>l else []
                        vv=list((a+o,b+o) for a,b in V.starwins(l-o,u-o,*shr))
                        for timemode in ('exact42','daylabel_41_43'):
                            for engine,wins in [('SS',ss),('VJ',vv),('both',inter(ss,vv))]:
                                if timemode=='exact42':
                                    dep_ss=mono_band(m,lambda t:m.lum(t-42,'Moon'),l,u,*push,roots,step=.5) if u>l else []
                                    dep_vj=[(a+o+42,b+o+42) for a,b in V.starwins(l-o-42,u-o-42,*push)]
                                else:
                                    dep_ss=[(a+41,b+43) for a,b in mono_band(m,lambda t:m.lum(t,'Moon'),l-43,u-41,*push,roots,step=.5)]
                                    dep_vj=[(a+o+41,b+o+43) for a,b in V.starwins(l-o-43,u-o-41,*push)]
                                dep=dep_ss if engine=='SS' else dep_vj if engine=='VJ' else inter(dep_ss,dep_vj)
                                # Both-clock day-label trial requires same departure instant;
                                # intersect original departure windows before expanding.
                                if engine=='both' and timemode!='exact42':
                                    dep=[(a+41,b+43) for a,b in inter(mono_band(m,lambda t:m.lum(t,'Moon'),l-43,u-41,*push,roots,step=.5),[(a+o,b+o) for a,b in V.starwins(l-o-43,u-o-41,*push)])]
                                feasible=inter(wins,dep)
                                report(r,key+f'/war_star/{timemode}/{engine}',bool(feasible),[min(a for a,b in feasible),max(b for a,b in feasible)] if feasible else None)
    # Independent backwards exact closure only, ignores prewar chronology.
    for clock,(yr,mo) in {k:clocks[k] for k in ('VJ_solar','SS_solar')}.items():
        w=y+72*yr-6*mo
        for en,fun in [('SS',native_moon),('VJ',lambda t:vj_moon(t,o))]:
            ret=fun(w);dep=fun(w-42)
            report(r,f'{clock}/reverse_exact/{en}/Moon_return',inband(ret,shr),[ret,ret])
            report(r,f'{clock}/reverse_exact/{en}/Moon_departure',inband(dep,push),[dep,dep])
            report(r,f'{clock}/reverse_exact/{en}/joint',inband(ret,shr) and inband(dep,push),[w,w])
        # Independently relax lifespan to 108 completed years, with the same
        # artificial zero-gap war/reign join. No prewar serial closure imposed.
        # Root windows on both models; exact simultaneous use of both only
        # when intervals intersect at the very same instant.
        l,u=w,w+yr;roots=Counter()
        ssret=mono_band(m,lambda t:m.lum(t,'Moon'),l,u,*shr,roots,step=.5)
        vret=[(a+o,b+o) for a,b in V.starwins(l-o,u-o,*shr)]
        ssdep=mono_band(m,lambda t:m.lum(t-42,'Moon'),l,u,*push,roots,step=.5)
        vdep=[(a+o+42,b+o+42) for a,b in V.starwins(l-o-42,u-o-42,*push)]
        a1=inter(ssret,ssdep);a2=inter(vret,vdep)
        for en,ws in [('SS',a1),('VJ',a2),('both',inter(a1,a2))]:
            report(r,f'{clock}/reverse_completed108/{en}/joint',bool(ws),[min(a for a,b in ws),max(b for a,b in ws)] if ws else None)
    records.append(dict(branch=r['branch'],lat=r['lat'],lon=r['lon'],Y_to_departure=bounds(q,Y,X),arrival_to_departure=bounds(q,F,X),Y_to_arrival=bounds(q,Y,F),H_to_A=bounds(q,H,A),B_to_K=bounds(q,B,K),K_to_A=bounds(q,K,A)))
for s in agg.values():
    s['bounds']=[min(s['lower']),max(s['upper'])] if s['lower'] else None
    del s['lower'],s['upper']
assert before==hashes()
result=dict(cells=len(rows),paired_projections_without_Y=paired,archive_sha256=sha,hashes_unchanged=True,existing_engine_hashes=before,clocks=clocks,results=dict(agg),cells_detail=records,
  notes=['Full Appendix offsets are hard-fail on current frozen cells.','Lifespan closure is conditional on interpretation of serial intervals, lac-year inclusion, six-month overlap, and final milestone.','War event from 9.33.5 is relative; no absolute war/birth year.','42 day-label trial expands interval by +/-1 civil day; this is a sensitivity, not independent text.','Return windows tested on the inherited fixed phase family, not all earlier rejected families.'])
(out/'results.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
print('cells',len(rows),'paired',paired,'tests',sum(s['tested'] for s in agg.values()))
for key,s in agg.items():
    if ('VJ_solar' in key or 'SS_solar' in key) and ('/minimum_' in key or '/reverse_' in key or '/war_star/' in key or '/arrival/' in key or '/arrival_to_' in key):
        print(key,s)
