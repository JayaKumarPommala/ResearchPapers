"""Replay retained birth cells with SS 14.15-16 and Lagadha count calendar.
All chronology links are labeled scenarios; no new epoch/year or constants.
"""
import base64,gzip,hashlib,json,logging,math
from pathlib import Path
from collections import Counter,defaultdict
import numpy as np
import vj as V
from native_model import D,REV,mod,wrap
from chronology import mono_band
from location_linked_trajectory import site,HASTINA,DBM

P=Path(__file__).resolve().parent
src=P/'derived/location_linked_trajectory'
out=P/'derived/native_month_reign_audit';out.mkdir(exist_ok=True)
logging.basicConfig(filename=out/'audit.log',filemode='w',level=logging.INFO,format='%(message)s',force=True)
frozen=['native_model.py','phase_model.py','variable_phase.py','vj.py','dbm.py','libdbm.so','chronology.py','location_linked_trajectory.py','grammar_linked_trajectory.py']
def hashes():return {f:hashlib.sha256((P/f).read_bytes()).hexdigest() for f in frozen}
before=hashes()
raw=gzip.decompress(base64.b64decode(''.join(p.read_text() for p in sorted(src.glob('witnesses.json.gz.b64.part*')))))
sha=hashlib.sha256(raw).hexdigest();assert sha==json.loads((src/'archive_manifest.json').read_text())['uncompressed_sha256']
rows=[r for r in json.loads(raw) if r['tag']=='fixed48_local_day_native_varana'];assert len(rows)==192
Y,B,K,A,O,X=1,2,3,5,6,10
m=site(HASTINA);sy=D/REV['Sun'];sm=D/(REV['Moon']-REV['Sun']);vm=360/V.E
clocks={'SS':(sy,sm),'VJ':(float(V.Y),vm)}
names=['Caitra','Vaisakha','Jyeshtha','Ashadha','Shravana','Bhadrapada','Ashvina','Karttika','Margashirsha','Pausha','Magha','Phalguna']
groups={}
# SS 14.16: starting Krittika, Karttika first; fifth, penultimate,
# and final month of this counting order receive three stars.
i=2
for k in range(12):
    name=names[(7+k)%12];n=3 if k in (4,10,11) else 2
    groups[name]=[(i+j)%27 for j in range(n)];i+=n
assert i==29 and sorted(v for a in groups.values() for v in a)==list(range(27))
star_to_month={j:n for n,js in groups.items() for j in js}
def ss_group(l):return star_to_month[int(float(mod(l))*27/360)]
def vj_count(k,side):
    # R-VJ 4,5: cycle starts Magha; 30 regular months per half,
    # one extra at each midpoint/end. Naming the extra itself not explicit.
    r=k%62
    if r in (30,61):
        n=30 if r==30 else 60
        return names[(10+n-(side=='prev'))%12],True
    n=r-(r>30)
    return names[(10+n)%12],False
def b(q,i,j):return tuple(float(x) for x in q.bounds(i,j)[:2])
def ext(q,n):
    k=len(q.q);z=DBM(k+n);z.q[:k,:k]=q.q;z.o[:k,:k]=q.o
    return z,list(range(k,k+n))
def window(q,j,w):
    z=q.copy();z.interval(0,j,*w,False,True);return z if z.close()==1 else None
def inter(a,b):return (max(a[0],b[0]),min(a[1],b[1]))
def inside_inter(a,b):return max(a[0],b[0])<min(a[1],b[1])

# One continuous phase-root catalog, enough for natal plus royal events.
# Month boundaries are not inferred from 30-degree windows around a namesake star.
LO,HI=-1000.,30000.
catalog=[]
f=m.phase_event(LO,180,True)
while f<HI:
    nm0=m.phase_event(f,0,False);nm1=m.phase_event(f,0,True)
    assert nm0<f<nm1 and abs(float(wrap(m.ph(f)-180)))<2e-7
    s0=float(m.lum(nm0,'Sun'));s1=float(m.lum(nm1,'Sun'))
    su=s0+float(mod(s1-s0));n=int(su//30)-int(s0//30)
    assert n in (0,1,2)
    # Ingress-based lunisolar rule is a separate derived calendar sensitivity,
    # not stated as a month-placement rule in SS 1.35 (which gives a count).
    ing=names[(int(s0//30)+1)%12]
    inglast=names[(int(s0//30)+max(n,1))%12]
    lm=float(m.lum(f,'Moon'));lab=ss_group(lm)
    p108=m.phase_event(f,108,False);p132=m.phase_event(f,132,False)
    assert nm0<p108<p132<f and abs(float(wrap(m.ph(p108)-108)))<2e-7 and abs(float(wrap(m.ph(p132)-132)))<2e-7
    catalog.append(dict(f=float(f),moon=lm,sun_start=s0,sun_end=s1,ingresses=n,group=lab,ingress=ing,ingress_last=inglast,
         adhika=n==0,kshaya=n==2,nm0=float(nm0),nm1=float(nm1),q=[float(p108),float(p132)]))
    f=m.phase_event(f+1,180,True)
assert all(25<c['f']-a['f']<34 and abs(c['nm0']-a['nm1'])<1e-7 for a,c in zip(catalog,catalog[1:]))
origin=b(DBM(q=rows[0]['matrix'],o=rows[0]['open']),0,O)[0];assert all(abs(r['matrix'][0][O]-origin)<1e-8 for r in rows)
vc=[]
for k in range(math.floor((LO-origin)/vm)-1,math.ceil((HI-origin)/vm)+1):
    nm0=origin+k*vm;f=nm0+vm/2;nm1=nm0+vm
    l=float(V.lon(f-origin,V.M));a,extra=vj_count(k,'prev');c,extra2=vj_count(k,'next');assert extra==extra2
    vc.append(dict(f=f,moon=l,nm0=nm0,nm1=nm1,q=[nm0+108/V.E,nm0+132/V.E],group=ss_group(l),count_prev=a,count_next=c,adhika=extra,k=k))
assert sum(vj_count(k,'prev')[1] for k in range(62))==2
assert sum(vj_count(k,'prev')[0]=='Magha' and not vj_count(k,'prev')[1] for k in range(62))==5

# Solstice rules: exact geographical/polar interpretation not silently assumed.
# 14.9 literal Makara ingress (sidereal) vs native ayana-adjusted solar turning.
roots=Counter();season_lo,season_hi=24500.,29000.
sol={}
for name,fun in [('tropical',lambda t:mod(m.lum(t,'Sun')+m.ayana(t))),('sidereal',lambda t:m.lum(t,'Sun'))]:
    sol[name+'15']=mono_band(m,fun,season_lo,season_hi,270,285,roots,step=2)
    sol[name+'30']=mono_band(m,fun,season_lo,season_hi,270,300,roots,step=2)
    sol[name+'half']=mono_band(m,fun,season_lo,season_hi,270,360,roots,step=2)+mono_band(m,fun,season_lo,season_hi,0,90,roots,step=2)
vsol={str(n):[(origin+k*V.Y,origin+k*V.Y+n) for k in range(math.floor((season_lo-origin)/V.Y)-1,math.ceil((season_hi-origin)/V.Y)+1)] for n in (15,30,183)}

def label(c,method):
    if method=='old_broad':
        return 'Magha' if 111+2/3<=c['moon']<141+2/3 else ('Caitra' if 165<=c['moon']<195 else '?')
    return c[method]

# The prior approximation can falsely label an adjacent month. Record the actual
# sequence and first named Caitra; requiring Q -> A in the same year is optional.
def qrecords(cat,method,regular):
    for j,c in enumerate(cat):
        if c['f']<season_lo or c['f']>season_hi or label(c,method)!='Magha':continue
        if regular and c.get('adhika',False):continue
        following=[]
        for t in cat[j+1:j+5]:
            l=label(t,method)
            following.append(dict(f=t['f'],moon=t['moon'],name=l,adhika=t.get('adhika',False)))
            if l=='Caitra' and (not regular or not t.get('adhika',False)):break
        caitra=bool(following and following[-1]['name']=='Caitra' and (not regular or not following[-1]['adhika']))
        order=caitra and any(a['name']=='Phalguna' for a in following[:-1]) and all(a['name'] in ('Magha','Phalguna') for a in following[:-1])
        yield c,following,order

# Repeat six EXACT phase cycles at fixed elongation, not a fitted mean rate.
# Invert from endpoint of the lifetime interval. Positive elongation velocity
# makes inverse monotone, so endpoint bounds are sufficient.
def six_before(t):
    t=float(t);p=float(m.ph(t));end=t
    for _ in range(6):
        t=m.phase_event(t-1,p,False)
    assert 173<end-t<181 and abs(float(wrap(m.ph(t)-p)))<2e-7
    return t
cache={}
def backrange(y,clock,life,reign,tail,months):
    key=y,clock,life,reign,tail,months
    if key in cache:return cache[key]
    yr,mo=clocks[clock]
    # Exact 108 vs completed/ordinal years (open upper endpoint).
    life_lo,life_hi={'exact108':(108,108),'completed108':(108,109),'ordinal108':(107,108)}[life]
    rl,rh={'exact36':(36,36),'ordinal36_trial':(35,36),'completed36':(36,37)}[reign]
    lo=y+life_lo*yr;hi=y+life_hi*yr
    def prev(t):return six_before(t) if clock=='SS' and months=='actual_phase' else t-6*mo
    # Serial six months or allow some/all of it to belong within the stated reign.
    a=prev(lo)-rh*yr
    b0=(prev(hi) if tail=='serial6' else hi)-rl*yr
    # Do not claim an ordinal reign duration from CE 16.1; that refers to onset
    # of omens, not termination, so this is just a sensitivity trial.
    bounds=(a,b0,reign!='exact36',life!='exact108')
    cache[key]=bounds;return bounds

# Check preservation of the archive month convention at births, across both
# SS group and count calendar. Coordinates of all named births except Y shared.
def natal_test(q,cat,method,typ,regular):
    zz=[q]
    for j,name in ((B,'Bhadrapada'),(K,'Bhadrapada'),(A,'Phalguna')):
        nxt=[]
        lo,hi=b(q,0,j)
        for i,c in enumerate(cat):
            if label(c,method)!=name or (regular and c.get('adhika',False)):continue
            l,h=(cat[i-1]['f'],c['f']) if typ==1 and i else (c['nm0'],c['nm1'])
            if h<=lo or l>hi:continue
            for z in zz:
                w=window(z,j,(l,h))
                if w is not None:nxt.append(w)
        zz=nxt
    return bool(zz)

stats=defaultdict(lambda:dict(tested=0,passed=0,windows=0,min_gap_days=None,Q_hull=None))
details={}
def stat(key,passed,n=0,gap=None,spans=()):
    d=stats[key];d['tested']+=1;d['passed']+=bool(passed);d['windows']+=n
    if gap is not None:d['min_gap_days']=gap if d['min_gap_days'] is None else min(d['min_gap_days'],gap)
    if spans:
        a=min(w[0] for w in spans);h=max(w[1] for w in spans)
        d['Q_hull']=[a,h] if d['Q_hull'] is None else [min(a,d['Q_hull'][0]),max(h,d['Q_hull'][1])]
    logging.info('%s pass=%s n=%s gap=%s',key,bool(passed),n,gap)

calendars={'SS':(catalog,['old_broad','group','ingress','ingress_last']), 'VJ':(vc,['old_broad','group','count_prev','count_next'])}
qq={}
for clock,(cat,methods) in calendars.items():
    for method in methods:
        for regular in (False,True):
            qq[clock,method,regular]=list(qrecords(cat,method,regular))

for r in rows:
    q=DBM(q=r['matrix'],o=r['open']);assert q.close()==1
    y,yy=b(q,0,Y);assert abs(y-yy)<1e-8
    bn=f"B{r['branch']}"
    for clock,(cat,methods) in calendars.items():
        yr,mo=clocks[clock]
        gates={'none':[(season_lo,season_hi)]}
        if clock=='SS':gates.update(sol)
        else:gates.update({f'north{n}':a for n,a in vsol.items()})
        for method in methods[1:]:
            for regular in (False,True):
                st=natal_test(q,cat,method,r['month'],regular)
                stat(f'{bn}/{clock}/natal/{method}/regular{int(regular)}',st)
        for life in ('exact108','completed108','ordinal108'):
            for reign in ('exact36','ordinal36_trial','completed36'):
                for tail in ('serial6','overlap0to6'):
                    for months in (('mean','actual_phase') if clock=='SS' else ('mean',)):
                        br=backrange(y,clock,life,reign,tail,months)
                        z,(C,Q)=ext(q,2);z.interval(0,C,*br);z.interval(C,Q,49.,51.,False,False)
                        assert z.close()==1
                        qw=b(z,0,Q);assert season_lo<qw[0]<=qw[1]<season_hi
                        prefix=f'{bn}/{clock}/{life}/{reign}/{tail}/{months}'
                        # Test complete joint forward/backward constraints without an
                        # artificial max post-exile gap: min 42 solar years plus mourning
                        # and the two six-month clauses before Indraprastha, optionally
                        # lac year included. Mean month durations retained from prior replay.
                        jnts={}
                        for lac,pre in ((0,6),(0,12),(1,6),(1,12)):
                            j=z.copy();j.add(C,X,-((42+lac)*yr+(pre+1)*mo),False)
                            feasible=j.close()==1
                            jnts[(lac,pre)]=j if feasible else None
                            stat(f'{prefix}/joined_min/lac{lac}pre{pre}',feasible,gap=max(0,b(q,Y,X)[0]+(42+lac)*yr+(pre+1)*mo-(br[1]-y)))
                        for method in methods:
                            for regular in (False,True):
                                rr=qq[clock,method,regular];gap=min((max(qw[0]-c['q'][1],c['q'][0]-qw[1],0) for c,_,_ in rr),default=None)
                                for g,ww in gates.items():
                                    count=0;ordered=0;spans=[];orderedsp=[];jjcounts=Counter()
                                    for c,following,order in rr:
                                        if not inside_inter(qw,c['q']):continue
                                        for w in ww:
                                            if not inside_inter(w,c['q']):continue
                                            a=inter(w,c['q'])
                                            if not inside_inter(a,qw):continue
                                            v=window(z,Q,a)
                                            if v is None:continue
                                            count+=1;spans.append(b(v,0,Q))
                                            if order:ordered+=1;orderedsp.append(b(v,0,Q))
                                            for lp,j in jnts.items():
                                                if j is not None and window(j,Q,a) is not None:jjcounts[lp]+=1
                                    key=f'{prefix}/{method}/regular{int(regular)}/{g}'
                                    stat(key+'/Magha',count,count,gap if g=='none' else None,spans)
                                    stat(key+'/ordered_next_Caitra',ordered,ordered,None,orderedsp)
                                    for lp,n in jjcounts.items():pass
                                    for lp in jnts:
                                        n=jjcounts[lp];stat(key+f'/joint_lac{lp[0]}pre{lp[1]}',n,n)
                                if life=='completed108' and reign=='exact36' and tail=='serial6' and months in ('mean','actual_phase') and not regular:
                                    dkey=f'{bn}/{clock}/{months}/{method}'
                                    near=[dict(window=c['q'],gap=max(qw[0]-c['q'][1],c['q'][0]-qw[1],0),moon=c['moon'],fullmoon=c['f'],actual_group=c['group'],adhika=c.get('adhika'),following=following,order=order) for c,following,order in rr]
                                    near=sorted(near,key=lambda d:d['gap'])[:2]
                                    if dkey not in details or near[0]['gap']<details[dkey]['nearest'][0]['gap']:
                                        details[dkey]={'Q_allowed':qw,'nearest':near}

# Calendar counts and exact family-5 diagnostic for the previously favored full moon.
near_ss=[c for c in catalog if 26080<c['f']<26220]
near_vj=[c for c in vc if 25700<c['f']<26260]
assert before==hashes()
result=dict(cells=len(rows),archive_sha256=sha,hashes_unchanged=True,existing_engine_hashes=before,groups=groups,
    counts=dict(ss_lunations=len(catalog),ss_adhika=sum(c['adhika'] for c in catalog),ss_two_ingress=sum(c['kshaya'] for c in catalog),vj_lunations=len(vc)),
    checks=sum(s['tested'] for s in stats.values()),passes=sum(s['passed'] for s in stats.values()),
    diagnostics=details,ss_local=near_ss,vj_local=near_vj,stats=dict(stats),
    notes=['No historical year or planetary constants changed. Archive cells only.',
           'SS 14.15-16 groups computed directly from verse; ingress count rule separate sensitivity, not claimed as explicit placement in SS 1.35.',
           'VJ month count begins Magha; two extra months at 30 and 61 zero-based positions, preceding/following name variants. Full-moon grouping applied to VJ only as comparison.',
           'Exact 6 phase cycles inverted at lifetime endpoints. Ordinal36 trial is not a statement of reign length in CE 16.1. Overlap0to6 is a sensitivity only.',
           'No text ties 13.153 visit to next Caitra initiation. 14.72 dīkṣā before horse release; 14.86 return preparations later. A next-Caitra sequence tests calendar only.',
           'Joined forward lower bound omits all discretionary waits except one mourning month and tests lac-year inclusion and early six-month overlap.',
           'Counts include repeated scenarios, not evidence weights. Q 49–51 days, phase 108–132° and solar upper bound scenarios inherited; none literal exact numbers except 50 nights.'])
(out/'results.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
print('cells',len(rows),'tests',result['checks'],'passes',result['passes'],'calendar counts',result['counts'])
for k,v in stats.items():
    if '/natal/' in k or ('/completed108/exact36/serial6/mean/' in k and ('/regular0/none/Magha' in k or '/regular0/tropical30/Magha' in k or '/regular0/north30/Magha' in k or '/regular0/none/ordered_next_Caitra' in k)):
        print(k,v)
