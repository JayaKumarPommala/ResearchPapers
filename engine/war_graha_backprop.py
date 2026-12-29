"""Epoch-free all-17 archived family replay, using existing SS kernel and DBM.
No planetary constants, historical dates, commentary or external ephemeris inputs.
Positive-duration sector intervals numerically bracketed; two-resolution check,
not a formal interval-arithmetic proof. VJ supplies calendar only.
"""
import base64,gzip,hashlib,json,logging,math,csv
from pathlib import Path
from collections import Counter
import numpy as np
from scipy.optimize import brentq
from native_model import D,REV,EPS,ROOT_DEG_TOL,wrap,mod,inside
from variable_phase import FreePhase
from audit_scan import roots_for_boundary,stats_init
from grammar_linked_trajectory import make_base
from dbm import DBM
import vj as V
P=Path(__file__).resolve().parent
OUT=P/'derived/war_graha_backprop';OUT.mkdir(exist_ok=True)
logging.basicConfig(filename=OUT/'audit.log',filemode='w',level=logging.INFO,format='%(message)s',force=True)
FILES=['native_model.py','phase_model.py','variable_phase.py','vj.py','chronology.py','dbm.py','dbm.cpp','audit_scan.py','solver_guards.py','grammar_linked_trajectory.py','location_linked_trajectory.py']
def hashes():return {x:hashlib.sha256((P/x).read_bytes()).hexdigest() for x in FILES}
before=hashes()
prior=P/'derived/appendix_exaltation_audit/results.json'
gram=P/'derived/grammar_linked_trajectory/results.json'
fams=json.loads(prior.read_text())['families'];assert [r['family'] for r in fams]==list(range(1,18))
gr={r['family']:r for r in json.loads(gram.read_text())['families']}
assert set(gr)=={r['family'] for r in fams if r['conditional_combos']}
arc=P/'derived/location_linked_trajectory'
raw=gzip.decompress(base64.b64decode(''.join(p.read_text() for p in sorted(arc.glob('witnesses.json.gz.b64.part*')))))
assert hashlib.sha256(raw).hexdigest()==json.loads((arc/'archive_manifest.json').read_text())['uncompressed_sha256']
locrows=[r for r in json.loads(raw) if r['tag']=='fixed48_local_day_native_varana']
assert Counter(r['branch'] for r in locrows)=={2:96,3:96}
SY=D/REV['Sun']; SM=D/(REV['Moon']-REV['Sun']);VM=360/V.E
# Existing relative war screen [25000,28000); extend by +/-30 days for
# planet observation dates. Lifetime diagnostic through day 40000 is ONLY
# a broad relative search, not a claim of war chronology.
WAR=(24970.,28030.);LIFE=(0.,40000.)
from ray_lookup import BODIES, STAR, VIK, ray_lookup
def gaps(a,b): # intervals, no false simultaneity from separate witnesses
    return [(max(l,x),min(h,y)) for l,h in a for x,y in b if max(l,x)<min(h,y)]
def clip(a,wh):return gaps(a,[wh])
def total(a):return sum(h-l for l,h in a)
def cuts_clean(a):
    out=[]
    for x in sorted(map(float,a)):
        if not out or x-out[-1]>1e-8:out.append(x)
    return out
def intervals(cuts,pred):
    ans=[]
    for a,b in zip(cuts,cuts[1:]):
        if b>a and pred((a+b)/2):
            if ans and abs(a-ans[-1][1])<1e-8:ans[-1]=(ans[-1][0],b)
            else:ans.append((a,b))
    return ans
def longitude_windows(m,body,lo,hi,step,bands,stats):
    g=np.linspace(lo,hi,int(math.ceil((hi-lo)/step))+1);v=m.graha(g,body)
    assert np.max(np.abs(wrap(np.diff(v))))<10
    res={}
    for name,a,b in bands:
        c=[lo,hi]
        for e in [a,b]:c+=roots_for_boundary(m,body,e,g,v,stats)
        res[name]=intervals(cuts_clean(c),lambda t:bool(inside(m.graha(t,body),a,b)))
    return res
def fd(m,t,h=.01):return wrap(m.graha(np.asarray(t)+h,'Mars')-m.graha(np.asarray(t)-h,'Mars'))/(2*h)
def retro_windows(m,bands,step,method):
    # A sign transition of native bhukti can be discontinuous at a jyā
    # table bin. Bracket transition by bisection, not false root residual.
    # Continuous finite differencing is a separate independent diagnostic.
    f=(lambda t:m.native_bhukti(t,'Mars')) if method=='native' else (lambda t:fd(m,t))
    ans=[]
    for lo,hi in bands:
        g=np.linspace(lo,hi,max(2,int(math.ceil((hi-lo)/step))+1));v=f(g);c=[lo,hi]
        for i in np.flatnonzero((v[:-1]<0)!=(v[1:]<0)):
            a,b=map(float,g[i:i+2]);sg=bool(v[i]<0)
            for _ in range(40):
                x=(a+b)/2
                if bool(f(x)<0)==sg:a=x
                else:b=x
            c.append((a+b)/2)
        ans+=intervals(cuts_clean(c),lambda t:bool(f(t)<0))
    return ans
def compare(a,b,tol):
    if len(a)!=len(b):return False,float('inf')
    err=max((abs(x-y) for a0,b0 in zip(a,b) for x,y in zip(a0,b0)),default=0.)
    return err<=tol,err
def earlier(p,s):
    # min possible lead of any strictly earlier Saturn interval, including
    # adjacent interval overlap => zero. Return nearest earlier interval.
    cand=[(max(0.,p[0]-min(p[1],s0[1])),s0) for s0 in s if s0[0]<p[1]]
    return min(cand,key=lambda x:x[0]) if cand else (None,None)
def project(q,yr,mo,reign=(35,36),serial=False,joined=False):
    # Prior scenario, including inherited Y completed 108, C->T reign/
    # final six months, W->G [18,48], one mean mourning month G->C.
    # P is observation near W (±30 days), not necessarily war start.
    n=len(q.q);z=DBM(n+5);z.q[:n,:n]=q.q;z.o[:n,:n]=q.o
    C,G,W,T,P0=range(n,n+5)
    z.interval(1,T,108*yr,109*yr)
    z.interval(C,T,reign[0]*yr+(6*mo if serial else 0),reign[1]*yr+6*mo,False,reign[0]!=reign[1])
    z.interval(W,G,18.,48.,False,False);z.interval(G,C,mo,mo,False,False)
    z.interval(W,P0,-30.,30.,False,False)
    if joined:z.add(C,10,-(42*yr+7*mo),False)
    return tuple(map(float,z.bounds(0,P0)[:2])) if z.close()==1 else None
def broad(yr,mo):
    # -740<=Y<0 inherited at base. Least restrictive ordinal and
    # overlapping six-month chronology, plus 30-day observation allowance.
    return (-740+(108-36)*yr-7*mo-48-30,(109-35)*yr-mo-18+30)
def chron_summary(qs,jm,yr,mo,joined=False):
    out={}
    for reign in [(36,36),(35,36)]:
        for serial in [True,False]:
            name=f'{reign[0]}to{reign[1]}_{"serial" if serial else "overlap"}'
            ranges=[a for q in qs if (a:=project(q,yr,mo,reign,serial,joined)) is not None]
            hit=sum(bool(gaps([a],jm)) for a in ranges)
            out[name]=dict(cells=len(qs),chronology_pass=len(ranges),planet_pass=hit,
                observation_hull=[min(x[0] for x in ranges),max(x[1] for x in ranges)] if ranges else None)
    return out
def metrics(m,p):
    t=sum(p)/2
    allp={k:float(m.graha(t,k)) for k in BODIES}
    return dict(interval=list(p),duration_days=p[1]-p[0],sample_day=t,positions=allp,
      mars_native_bhukti=float(m.native_bhukti(t,'Mars')),mars_fd_deg_per_day=float(fd(m,t)),
      sun_ray=ray_lookup(m,t,'Sun'),moon_ray=ray_lookup(m,t,'Moon'))
results=[];maxerr=0;comparison_failures=[]
for f in fams:
    i=f['family'];slow,sign,anchor=map(int,f['seed'].split(':'))
    m=FreePhase('table',sign,anchor,slow,float(np.degrees(EPS)))
    mid=float(m.solar_event(0));k=brentq(lambda x:float(m.hclock(x,'limb')),mid-48/1440,mid+48/1440,xtol=2e-11,rtol=9e-16)
    assert abs(float(m.hclock(k,'limb')))<ROOT_DEG_TOL
    st=stats_init()
    def run(step):
        j=longitude_windows(m,'Jupiter',*LIFE,step,[('j',280,293+1/3)],st)['j']
        s=longitude_windows(m,'Saturn',*LIFE,step,[('s',40,53+1/3),('bhagya',133+1/3,146+2/3)],st)
        ma=longitude_windows(m,'Mars',*LIFE,step,[('m',120,133+1/3),('jye_an',213+1/3,240)],st)
        mr=retro_windows(m,ma['m'],step,'native');mf=retro_windows(m,ma['m'],step,'fd')
        return dict(J=j,S=s['s'],Saturn_Bhagya=s['bhagya'],Mars=ma['m'],M_native=mr,M_fd=mf,M_Jye_Anu=retro_windows(m,ma['jye_an'],step,'native'))
    coarse=run(.5);fine=run(.25);maxerr=max(maxerr,st['max_root_error'])
    cmp={}
    for a in fine:
        good,err=compare(coarse[a],fine[a],.002)
        cmp[a]=dict(stable=good,max_endpoint_difference_days=err if np.isfinite(err) else None)
        if not good:comparison_failures.append([i,a,cmp[a]])
    J,S,M=fine['J'],fine['S'],fine['M_native'];JM=gaps(J,M);JMfd=gaps(J,fine['M_fd'])
    common=gaps(JM,JMfd);triple=gaps(JM,S)
    war={name:clip(fine[name],WAR) for name in ['J','S','M_native','M_fd','Saturn_Bhagya']}
    war['JM']=clip(JM,WAR);war['JM_both']=clip(common,WAR);war['JMS']=clip(triple,WAR)
    events=[]
    for q in JM:
        z=metrics(m,q);lead,s0=earlier(q,S)
        z.update(Saturn_earlier_min_days=lead,Saturn_earlier_interval=s0,
          same_time_Saturn_Rohini=bool(gaps([q],S)),same_time_Saturn_Bhagya=bool(gaps([q],fine['Saturn_Bhagya'])),
          prior_Mars_Jye_Anu_and_Saturn_Rohini_min_days=earlier(q,gaps(S,fine['M_Jye_Anu']))[0],
          within_broad_SS=bool(clip([q],broad(SY,SM))),within_broad_VJ=bool(clip([q],broad(366.,VM))),
          fd_confirmed=bool(gaps([q],JMfd)))
        events.append(z)
    cs={}
    if i in gr:
        base=make_base(m,k,f['conditional_combos'][0],Counter(),.25);assert len(base)==gr[i]['base'],(i,len(base),gr[i]['base'])
        qs=[v[-1] for v in base]
        cs={'SS':chron_summary(qs,JM,SY,SM),'VJ_calendar_only':chron_summary(qs,JM,366.,VM)}
    if i==5:
        cs['joined_local_B2B3']={}
        for b in [2,3]:
            qs=[DBM(q=r['matrix'],o=r['open']) for r in locrows if r['branch']==b]
            cs['joined_local_B2B3'][f'B{b}']={'SS':chron_summary(qs,JM,SY,SM,True),'VJ_calendar_only':chron_summary(qs,JM,366.,VM,True)}
    row=dict(family=i,seed=f['seed'],archived_witness_count=f['witness_count'],conditional_combos=f['conditional_combos'],
        natal_base_count=gr[i]['base'] if i in gr else None,natal_same_night_count=gr[i]['same_night'] if i in gr else None,
        natal_48min_count=gr[i]['elapsed_48min'] if i in gr else None,
        K_t=k,K_grahas={b:float(m.graha(k,b)) for b in BODIES},K_sun_ray=ray_lookup(m,k,'Sun'),K_moon_ray=ray_lookup(m,k,'Moon'),
        broad_SS_observation_hull=broad(SY,SM),broad_VJ_observation_hull=broad(366.,VM),
        broad_SS_JM=clip(JM,broad(SY,SM)),broad_VJ_JM=clip(JM,broad(366.,VM)),
        life={**fine,'JM':JM,'JM_both':common,'JMS':triple},war=war,events=events,chronology=cs,grid_validation=cmp,root_stats=st)
    results.append(row)
    logging.info('family %d chart %s war pairs %s triple %s life pair %s chron %s',i,row['K_grahas'],war['JM'],war['JMS'],JM,cs)
    print('family',i,'war J/M',war['JM'],'strict triple',war['JMS'],'life pairs',len(JM),'reverse SS',row['broad_SS_JM'],'reverse VJ',row['broad_VJ_JM'],'grid',all(v['stable'] for v in cmp.values()),flush=True)
assert before==hashes()
summary=dict(families=17,archived_natal_witness_count=sum(f['witness_count'] for f in fams),
    rebuilt_base_cells=sum(r['natal_base_count'] or 0 for r in results),archive_location_SHA256=hashlib.sha256(raw).hexdigest(),
    max_angular_root_residual_deg=maxerr,grid_comparison_failures=comparison_failures,
    life_JM=[r['family'] for r in results if r['life']['JM']],life_JMS=[r['family'] for r in results if r['life']['JMS']],
    war_JM=[r['family'] for r in results if r['war']['JM']],war_JMS=[r['family'] for r in results if r['war']['JMS']],
    broad_SS_JM=[r['family'] for r in results if r['broad_SS_JM']],broad_VJ_JM=[r['family'] for r in results if r['broad_VJ_JM']])
data=dict(scope='all 17 archived phase IDs, relative K day; diagnostic [0,40000] and prior observation window [24970,28030]; no absolute year; native sector + motion, no forced Saturn simultaneity; two-grid numerical validation, not exhaustive global phase space',source_hashes=before,prior_sha256=hashlib.sha256(prior.read_bytes()).hexdigest(),grammar_sha256=hashlib.sha256(gram.read_bytes()).hexdigest(),SS_year=SY,SS_month=SM,VJ_year=366,VJ_month=VM,war_window=WAR,lifetime_window=LIFE,summary=summary,stars=STAR,native_vikshepa=VIK,rows=results)
(OUT/'results.json').write_text(json.dumps(data,indent=2,allow_nan=False,default=lambda x:x.item() if isinstance(x,np.generic) else str(x)))
with (OUT/'family_summary.csv').open('w',newline='') as f:
    w=csv.writer(f);w.writerow(['family','combo','base_cells','same_night','within_48min','J_days_war','Mretro_days_war','S_days_war','JM_days_war','JMS_days_war','JM_lifetime_intervals','JMS_lifetime_intervals','SS_reverse_pair','VJ_reverse_pair'])
    for r in results:
       a=r['war'];w.writerow([r['family'],','.join(r['conditional_combos']),r['natal_base_count'],r['natal_same_night_count'],r['natal_48min_count'],*[total(a[b]) for b in ['J','M_native','S','JM','JMS']],len(r['life']['JM']),len(r['life']['JMS']),bool(r['broad_SS_JM']),bool(r['broad_VJ_JM'])])
print(json.dumps(summary,indent=2),flush=True)
