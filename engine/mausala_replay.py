"""Frozen family-5 replay. No absolute dates, changes to kernels, or modern ephemeris.
SS 4 disk/latitude overlap + spherical topocentric sensitivity, not a contact solver.
"""
import base64,gzip,hashlib,json,logging,math
from pathlib import Path
from collections import Counter,defaultdict
import numpy as np
from scipy.optimize import minimize_scalar
import vj as V
from native_model import D,REV,RATE,wrap,mod,MP,SP
from location_linked_trajectory import site,dawn_dusk,DBM,HASTINA
P=Path(__file__).resolve().parent
out=P/'derived/mausala_replay';out.mkdir(exist_ok=True)
logging.basicConfig(filename=out/'audit.log',filemode='w',level=logging.INFO,format='%(message)s',force=True)
files=['native_model.py','phase_model.py','variable_phase.py','vj.py','chronology.py','dbm.py','dbm.cpp','location_linked_trajectory.py','grammar_linked_trajectory.py','native_month_reign_audit.py']
def hashes():return {f:hashlib.sha256((P/f).read_bytes()).hexdigest() for f in files}
before=hashes()
src=P/'derived/location_linked_trajectory'
raw=gzip.decompress(base64.b64decode(''.join(p.read_text() for p in sorted(src.glob('witnesses.json.gz.b64.part*')))))
sha=hashlib.sha256(raw).hexdigest();assert sha==json.loads((src/'archive_manifest.json').read_text())['uncompressed_sha256']
rows=[r for r in json.loads(raw) if r['tag']=='fixed48_local_day_native_varana'];assert Counter(r['branch'] for r in rows)=={2:96,3:96}
m=site(HASTINA);kur=site((29.97,76.88));dva=site((22.24,68.97));sy=D/REV['Sun'];sm=D/(REV['Moon']-REV['Sun']);vm=360/V.E
origin=-rows[0]['matrix'][O:=6][0];assert all(abs(-r['matrix'][O][0]-origin)<1e-8 for r in rows)
# Same frozen site model, native disk sizes (SS 4.1), relative orbit lengths
# (4.2-3, 12.85-86), daily bhukti, Earth diameter (1.59). In the angular
# calculation, native 21600 arcminutes / 324000 yojana per lunar circuit.
CIR=324000.;SR=REV['Moon']/REV['Sun'];ER=800.
def beta(t):return 4.5*m.sine(m.lum(t,'Moon')-m.mean(t,'Rahu'))
def rates(t):
    return (m.native_bhukti(t,'Sun')/RATE['Sun'],m.native_bhukti(t,'Moon')/RATE['Moon'])
def sizes(t):
    vS,vM=rates(t)
    # Angular radii in degrees (native māna arcminute conversion).
    aS=6500/2*vS/SR*360/CIR;aM=480/2*vM*360/CIR
    # Direct similar-triangle shadow diameter at lunar distance (SS 4.4-5
    # geometry sensitivity), retaining the same native scaled radii.
    # Moon/orbit radius ratio from revolution rates, no modern distance.
    pS=ER*vS/SR*360/CIR;pM=ER*vM*360/CIR
    umbra=pM-(aS-pS)
    return aS,aM,pS,pM,umbra
def eqvec(l,b,e):
    l,b,e=np.deg2rad(l),np.deg2rad(b),np.deg2rad(e)
    return np.stack([np.cos(b)*np.cos(l),np.cos(b)*np.sin(l)*np.cos(e)-np.sin(b)*np.sin(e),np.cos(b)*np.sin(l)*np.sin(e)+np.sin(b)*np.cos(e)],axis=-1)
def solar_overlap(t,s):
    aS,aM,pS,pM,_=sizes(t);a=m.ayana(t)
    theta=np.deg2rad(s.theta(t));phi=np.deg2rad(s.lat)
    z=np.stack([np.cos(phi)*np.cos(theta),np.cos(phi)*np.sin(theta),np.broadcast_to(np.sin(phi),np.shape(theta))],axis=-1)
    sun=eqvec(m.lum(t,'Sun')+a,0,m.eps_deg);moon=eqvec(m.lum(t,'Moon')+a,beta(t),m.eps_deg)
    # sin parallax = observer distance / body distance.
    def top(u,p,r):
        v=u-np.sin(np.deg2rad(p))[...,None]*z;n=np.linalg.norm(v,axis=-1)
        return v/n[...,None],np.rad2deg(np.arcsin(np.sin(np.deg2rad(r))/n))
    su,rs=top(sun,pS,aS);mo,rm=top(moon,pM,aM)
    sep=np.rad2deg(np.arctan2(np.linalg.norm(np.cross(su,mo),axis=-1),np.sum(su*mo,axis=-1)))
    return sep-rs-rm, np.sum(su*z,axis=-1)
def local_solar(t,s):
    # broad ±0.25-day neighborhood, vector sample then refine every minimum
    # inside geometric daylight. Only an overlap proxy, not contact timings.
    ds,ss=dawn_dusk(s,np.arange(math.floor(t)-1,math.floor(t)+2))
    best=999.;bestt=None
    for lo,hi in zip(ds,ss):
        a=max(float(lo),t-.25);b=min(float(hi),t+.25)
        if a>=b:continue
        x=np.linspace(a,b,max(3,int(np.ceil((b-a)*144))+1));y,h=solar_overlap(x,s)
        vals=[(float(y[0]),float(x[0])),(float(y[-1]),float(x[-1]))]
        for j in range(1,len(x)-1):
            if y[j]<=min(y[j-1],y[j+1]):
                r=minimize_scalar(lambda z:float(solar_overlap(z,s)[0]),bounds=(x[j-1],x[j+1]),method='bounded',options={'xatol':1e-9})
                vals.append((float(r.fun),float(r.x)))
        v,u=min(vals)
        if v<best:best,bestt=v,u
    return (None,None) if bestt is None else (best,bestt)
def lunar(t,s):
    aS,aM,pS,pM,u=sizes(t);gap=abs(float(beta(t)))-float(aM+u)
    # at full moon only. Actual eclipse interval / near-horizon contacts not computed.
    return gap,float(s.hclock(t,'geo'))
def bounds(q,i,j):return tuple(float(v) for v in q.bounds(i,j)[:2])
def ext(q,n):
    k=len(q.q);z=DBM(k+n);z.q[:k,:k]=q.q;z.o[:k,:k]=q.o
    return z,list(range(k,k+n))
def phase(t,p):return float(m.phase_event(t,p,True))
# Broad window fully covers both reverse lifespan and joined forward scenarios
# below. Relative zero is unchanged from the original native witness.
ranges={'war':(25000.,28000.),'mausala':(37500.,42000.)}
catalog={};maxerr=0.
for name,(lo,hi) in ranges.items():
    s=kur if name=='war' else dva
    dawns,_=dawn_dusk(s,np.arange(math.floor(lo)-25,math.ceil(hi)+26))
    n=phase(lo,0);items=[]
    while n<hi:
        f=float(m.phase_event(n,180,False));f2=phase(n+1,180)
        assert 13<f2-n<17 and 13<n-f<17
        err=max(abs(float(wrap(m.ph(n)))),abs(float(wrap(m.ph(f)-180))))
        maxerr=max(err,maxerr);assert err<2e-7
        date_span=int(np.searchsorted(dawns,n,side='right')-np.searchsorted(dawns,f,side='right'))
        daylabels=(np.floor(m.ph(dawns[(dawns>f)&(dawns<n)])/12).astype(int)+1).tolist()
        missing=sorted(set(range(16,31))-set(daylabels))
        # "short" means elapsed sunrise-date indices, not inclusive ordinal count.
        l,alt=lunar(f,s);lf,altf=lunar(f2,s)
        # The 2-degree nodal latitude bound is a deliberately broad pre-screen.
        # Outside it local overlap is not evaluated (not a full solar contact proof).
        b=float(beta(n));aS,aM,pS,pM,_=sizes(n)
        sg=abs(b)-float(aS+aM+pS+pM)
        if abs(b)<=2:local,lt=local_solar(n,s)
        else:local=lt=None
        j=float(m.graha(n,'Jupiter'));ma=float(m.graha(n,'Mars'));sat=float(m.graha(n,'Saturn'))
        r=dict(n=n,f=f,next_full=f2,days=n-f,bright_days=f2-n,sunrise_span=date_span,inclusive_days=date_span+1,
            skipped_interior=[x for x in missing if x not in (16,30)],phase_at_first_sunrise=float(m.ph(dawns[np.searchsorted(dawns,f,side='right')])),
            beta=b,solar_global_margin=sg,solar_local_margin=local,solar_local_t=lt,
            solar_possible=sg<=0,solar_local_proxy=local is not None and local<=0,
            lunar_margin=l,lunar_alt=alt,lunar_proxy=l<=0,lunar_mid_visible=l<=0 and alt>0,
            next_lunar_margin=lf,next_lunar_alt=altf,next_lunar_proxy=lf<=0,
            Jupiter=j,Mars=ma,Saturn=sat,Mars_retro=bool(wrap(m.graha(n+.01,'Mars')-m.graha(n-.01,'Mars'))<0))
        items.append(r);logging.info('%s %s',name,json.dumps(r))
        n=phase(n+1,0)
    assert all(28<b['n']-a['n']<31 for a,b in zip(items,items[1:]))
    catalog[name]=items
# VJ full→new exactly 15 tithis. No eclipse geometry in VJ; don't graft SS.
vc={k:[dict(n=origin+j*vm,f=origin+(j-.5)*vm,days=vm/2,sunrise_span_options=[math.floor(vm/2),math.ceil(vm/2)]) for j in range(math.ceil((lo-origin)/vm),math.ceil((hi-origin)/vm))] for k,(lo,hi) in ranges.items()}
def gate(r,mode,war):
    if mode=='phase_only':return True
    if mode=='elapsed13':return r['days']<=13
    if mode=='sunrise13':return r['sunrise_span']==13
    if mode=='eclipse_global':return r['solar_possible'] and (not war or r['lunar_proxy'])
    if mode=='eclipse_local':return r['solar_local_proxy'] and (not war or r['lunar_mid_visible'])
    if mode=='13_and_eclipse':return gate(r,'sunrise13',war) and gate(r,'eclipse_global',war)
    if mode=='lunar_either_adjacent':return r['solar_possible'] and (not war or r['lunar_proxy'] or r['next_lunar_proxy'])
    raise ValueError(mode)
def scenario(q,yr,mo,reign,tail,joined):
    # Prior reverse C from completed 108-year lifespan.
    z,(C,G,W,M,T)=ext(q,5);Y,X=1,10
    z.interval(Y,T,108*yr,109*yr)
    # Keep final six-month serial or 0–6-month overlap as sensitivity.
    z.interval(C,T,reign[0]*yr+(6*mo if tail=='serial' else 0),reign[1]*yr+6*mo,False,reign[0]!=reign[1])
    # W prewar <=30 d trial; G war-end/curse time proxy; C postwar.
    z.interval(W,G,18.,48.,False,False)
    z.interval(G,C,mo,mo,False,False)
    z.add(T,M,0,False) # M precedes ultimate Y endpoint (via Krishna departure)
    if joined:z.add(C,X,-(42*yr+7*mo),False)
    if z.close()!=1:return None
    return z,(C,G,W,M,T)
def pair_run(clock,cat,yr,mo):
    modes=['phase_only','elapsed13','sunrise13','eclipse_global','eclipse_local','13_and_eclipse','lunar_either_adjacent'] if clock=='SS' else ['phase_only','elapsed13','sunrise13']
    stats={};examples={}
    for reign in [(36,36),(35,36)]:
      for tail in ('serial','overlap'):
       for joined in (False,True):
        for ordinal in ('35to36','36exact','36to37'):
         ol,oh={'35to36':(35,36),'36exact':(36,36),'36to37':(36,37)}[ordinal]
         for r in rows:
          q=DBM(q=r['matrix'],o=r['open']);assert q.close()==1
          prefix=f"B{r['branch']}/{reign[0]}to{reign[1]}/{tail}/joined{int(joined)}/{ordinal}"
          res=scenario(q,yr,mo,reign,tail,joined)
          counts=Counter();pairs=defaultdict(set)
          if res is not None:
            z,(C,G,W,M,T)=res;z.interval(G,M,ol*yr,oh*yr,False,ol!=oh)
            if z.close()==1:
             a,b=bounds(z,0,W);c,d=bounds(z,0,M)
             assert ranges['war'][0]<a<=b<ranges['war'][1] and ranges['mausala'][0]<c<=d<ranges['mausala'][1],(clock,a,b,c,d)
             for wi,w in enumerate(cat['war']):
              if not a<=w['n']<=b:continue
              w0=z.copy();w0.interval(0,W,w['n'],w['n'],False,False)
              if w0.close()!=1:continue
              l,h=bounds(w0,0,M)
              for mi,v in enumerate(cat['mausala']):
               if not l<=v['n']<=h:continue
               v0=w0.copy();v0.interval(0,M,v['n'],v['n'],False,False)
               if v0.close()!=1:continue
               for mode in modes:
                if clock=='VJ':
                    ok=mode=='phase_only' # 14.758d and sunrise span 14/15: never 13
                else:ok=gate(w,mode,True) and gate(v,mode,False)
                if ok:
                    counts[mode]+=1;pairs[mode].add((wi,mi))
                    examples.setdefault(prefix+'/'+mode,dict(w=w['n'],m=v['n'],span=v['n']-w['n'],C=bounds(v0,0,C),G=bounds(v0,0,G),T=bounds(v0,0,T)))
          for mode in modes:
            key=prefix+'/'+mode;q0=stats.setdefault(key,dict(tested=0,passed=0,cell_pairs=0,unique_pairs=set()))
            q0['tested']+=1;q0['passed']+=bool(counts[mode]);q0['cell_pairs']+=counts[mode];q0['unique_pairs'].update(pairs[mode])
          logging.info('%s %s %s',clock,prefix,dict(counts))
    for item in stats.values():
        item['pairs']=[[cat['war'][i]['n'],cat['mausala'][j]['n']] for i,j in sorted(item.pop('unique_pairs'))]
    return stats,examples
def describe(cat):
    d={}
    for k,ls in cat.items():
        d[k]=dict(n=len(ls),min_days=min(x['days'] for x in ls),max_days=max(x['days'] for x in ls),
            sunrise_counts=dict(Counter(x['sunrise_span'] for x in ls)),global_solar=sum(x['solar_possible'] for x in ls),
            local_solar_proxy=sum(x['solar_local_proxy'] for x in ls),preceding_lunar=sum(x['lunar_proxy'] for x in ls),
            preceding_lunar_and_solar=sum(x['lunar_proxy'] and x['solar_possible'] for x in ls),
            short_and_solar=sum(x['sunrise_span']==13 and x['solar_possible'] for x in ls),
            short_and_both=sum(x['sunrise_span']==13 and x['solar_possible'] and x['lunar_proxy'] for x in ls),
            elapsed13=sum(x['days']<=13 for x in ls))
    return d
print('catalog',describe(catalog),flush=True)
ss,ex=pair_run('SS',catalog,sy,sm);vj,vex=pair_run('VJ',vc,366.,vm)
# 6.3.13: Jupiter in Śravaṇa. Do not demand same instant as W.
# Bound the COMPLETE union of W ±30 days across joined forward scenarios.
# |manda| <= jyā inverse(max p/360); for śīghra use numerator <=rho,
# denominator >=1-rho, giving conservative bound even with linear jyā.
p=max(MP['Jupiter'])/360;rho=max(SP['Jupiter'])/360
amplitude=float(m.inv(p)+m.inv(rho/np.hypot(rho,1-rho)))
jup={}
for branch in (2,3):
    pairs=ss[f'B{branch}/35to36/overlap/joined1/35to36/phase_only']['pairs']
    roots=sorted({w for w,n in pairs});a=roots[0]-30;b=roots[-1]+30
    mean=[float(m.mean(t,'Jupiter')) for t in (a,b)]
    assert mean[0]<mean[1] and mean[0]-amplitude>=0 and mean[1]+amplitude<360
    bound=[mean[0]-amplitude,mean[1]+amplitude]
    grid=np.linspace(a,b,int(np.ceil((b-a)*8))+1);j=m.graha(grid,'Jupiter')
    assert np.min(j)>=bound[0] and np.max(j)<=bound[1]
    jup[f'B{branch}']=dict(window=[a,b],mean=mean,max_correction_deg=amplitude,continuous_bound=bound,
          sampled_extrema=[float(np.min(j)),float(np.max(j))],shravana=[280,293+1/3],
          minimum_gap_deg=280-bound[1],pass_shravana=bound[1]>=280)
assert before==hashes()
res=dict(Jupiter_war_6_3_13=jup,scope='frozen family 5 only; 192 cells, no absolute epochs; geometric eclipse screening only; scenario chronology not textual equality',
    archive_sha256=sha,hashes=before,sites={'war':[kur.lat,kur.lon],'mausala':[dva.lat,dva.lon]},
    root_max_deg=maxerr,SS_year=sy,SS_mean_month=sm,VJ_half_month=vm/2,scan_ranges=ranges,
    catalog_summary=describe(catalog),SS=ss,VJ=vj,SS_examples=ex,VJ_examples=vex,catalog=catalog)
(out/'results.json').write_text(json.dumps(res,indent=2,default=lambda x:x.item() if isinstance(x,np.generic) else str(x)))
for c,s in [('SS',ss),('VJ',vj)]:
 for k,v in s.items():
    if '/35to36/overlap/joined1/35to36/' in k or '/36to36/serial/joined0/35to36/' in k:
        print(c,k,v['passed'],len(v['pairs']),flush=True)
print('done',maxerr,flush=True)
