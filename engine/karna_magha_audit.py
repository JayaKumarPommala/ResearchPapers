"""Conditional natal date and elapsed-age tests: no epoch, no calibration.
Uses retained 192 cells, original phase engines and DBM. Month names tested by
the next full moon's mansion (strict or +/- one mansion); waxing month label
is identical under amanta and purnimanta. Solar Makara is a distinct proxy.
"""
import base64,gzip,hashlib,json,logging,csv
from pathlib import Path
from collections import defaultdict,Counter
import numpy as np
from location_linked_trajectory import site,HASTINA,V,SY,DBM,mono_band
from native_model import D,REV
P=Path(__file__).resolve().parent; src=P/'derived/location_linked_trajectory'
out=P/'derived/karna_magha_audit';out.mkdir(exist_ok=True)
log=logging.getLogger('karna_magha');log.setLevel(logging.INFO);log.propagate=False;log.addHandler(logging.FileHandler(out/'audit.log',mode='w'))
raw=gzip.decompress(base64.b64decode(''.join(p.read_text() for p in sorted(src.glob('witnesses.json.gz.b64.part*')))))
sha=hashlib.sha256(raw).hexdigest();assert sha==json.loads((src/'archive_manifest.json').read_text())['uncompressed_sha256']
R=[r for r in json.loads(raw) if r['tag']=='fixed48_local_day_native_varana'];assert len(R)==192
m=site(HASTINA)
year={'VJ':366.,'SS':SY}
syn={'VJ':360/V.E,'SS':D/(REV['Moon']-REV['Sun'])}
specs=[]
for c,y in year.items():
    specs.extend([(c,'16_exact',16*y,16*y),(c,'16_completed_years',16*y,17*y)])
    for name,mon in [('synodic',syn[c]),('civil',30.),('solar',y/12)]:
        g=12*y+8*mon
        specs.extend([(c,'12y8m_'+name+'_exact',g,g),(c,'12y8m_'+name+'_completed',g,g+mon)])
def inter(a,b):
    x=max(a[0],b[0]);z=min(a[1],b[1]);return (x,z) if x<z else None
def intervals_ss(lo,hi):
    n=float(m.phase_event(lo,0,False))
    # Repeated new-moon roots, each exact first tithi and next full Moon.
    while n<hi:
        edge=float(m.phase_event(n,12,True)); full=float(m.phase_event(n,180,True))
        a=inter((n,edge),(lo,hi))
        if a:yield a,float(m.lum(full,'Moon'))
        n=float(m.phase_event(n,0,True,strict=True))
def intervals_vj(lo,hi,origin):
    for l,h,k in V.phases(lo-origin,hi-origin,0,12):
        full=V.lon((360*k+180)/V.E,V.M)
        yield (l+origin,h+origin),float(full)
def point_ss(t):
    p=float(m.ph(t));f=float(m.lum(m.phase_event(t,180,True),'Moon'))
    return p,f,float(m.lum(t,'Sun'))
def point_vj(t,origin):
    d=t-origin;p=float(V.E*d%360);k=int(np.floor(V.E*d/360))
    f=float(V.lon((360*(k+(p>=180))+180)/V.E,V.M))
    return p,f,float(V.lon(d,V.S))
def within(x,l,h):return l<=x<h
def month_ok(f,s,mode):
    if mode=='strict':return within(f,120,133+1/3)
    if mode=='wide':return within(f,106+2/3,146+2/3)
    return within(s,270,300)
def windows(ivs,clock,origin,mode):
    for (l,h),f in ivs:
        if mode!='solar_proxy':
            if month_ok(f,0,mode):yield l,h
        elif clock=='SS':
            yield from mono_band(m,lambda t:m.lum(t,'Sun'),l,h,270,300,Counter(),step=.25)
        else:
            for u,v in V.solwin(l-origin,h-origin,270,300):yield u+origin,v+origin
def dbm_pass(q,t):
    n=len(q.q);z=DBM(n+1);z.q[:n,:n]=q.q;z.o[:n,:n]=q.o
    z.interval(0,n,t,t,False,False);z.add(1,n,0,True)
    assert z.close()==1
    assert np.allclose(z.q[:n,:n],q.q,atol=1e-8,rtol=0) and np.array_equal(z.o[:n,:n],q.o)
def gap_circle(x,l,h):
    return 0. if l<=x<h else min((l-x)%360,(x-h)%360)
rows=[]; natal=[]; sums=defaultdict(lambda:{'cells':0,'SS':0,'VJ':0,'joint':0})
for i,r in enumerate(R):
    q=DBM(q=r['matrix'],o=r['open']);assert q.close()==1
    y,yh,*_=q.bounds(0,1);origin,oh,*_=q.bounds(0,6);assert y==yh and origin==oh
    yp=float(m.ph(y));vp=float(V.E*(y-origin)%360)
    natal.append(dict(branch=r['branch'],native_phase=yp,vj_phase=vp,native_sun=float(m.lum(y,'Sun')),vj_sun=float(V.lon(y-origin,V.S)),native_moon=float(m.lum(y,'Moon')),vj_moon=float(V.lon(y-origin,V.M))))
    for c,name,g0,g1 in specs:
        exact=g0==g1;t=y-g0
        if exact:ps,fs,ss=point_ss(t);pv,fv,sv=point_vj(t,origin)
        else:
            lo=y-g1;hi=y-g0
            a=list(intervals_ss(lo,hi));b=list(intervals_vj(lo,hi,origin))
        for mode in ('strict','wide','solar_proxy'):
            if exact:
                w1=within(ps,0,12) and month_ok(fs,ss,mode);w2=within(pv,0,12) and month_ok(fv,sv,mode)
                joint=w1 and w2
                if joint:dbm_pass(q,t)
                example=t if joint else None
            else:
                aa=list(windows(a,'SS',origin,mode));bb=list(windows(b,'VJ',origin,mode))
                w1=bool(aa);w2=bool(bb);ab=[x for u in aa for v in bb if (x:=inter(u,v)) is not None]
                joint=bool(ab);example=sum(ab[0])/2 if joint else None
                if joint:dbm_pass(q,example)
            key=f"{r['branch']}|{c}|{name}|{mode}"
            s=sums[key];s['cells']+=1;s['SS']+=int(w1);s['VJ']+=int(w2);s['joint']+=int(joint)
            row=dict(cell=i,branch=r['branch'],age_clock=c,scenario=name,month=mode,gap_min=g0,gap_max=g1,SS=int(w1),VJ=int(w2),joint=int(joint),witness=example)
            if exact:row.update(SS_phase=ps,VJ_phase=pv,SS_full_moon=fs,VJ_full_moon=fv,SS_sun=ss,VJ_sun=sv)
            rows.append(row);log.info('%s',row)
def natal_summary(b):
    r=[x for x in natal if x['branch']==b]
    return {k:[min(x[k] for x in r),max(x[k] for x in r)] for k in r[0] if k!='branch'}
result=dict(archive_sha256=sha,cells=len(R),kernel_hashes={f:hashlib.sha256((P/f).read_bytes()).hexdigest() for f in ['native_model.py','phase_model.py','variable_phase.py','vj.py','dbm.py','chronology.py','location_linked_trajectory.py']},age_specs=specs,natal={str(b):natal_summary(b) for b in (2,3)},summary=dict(sums),test_count=len(rows),notes='All age/month scenarios are conditional modern hypotheses. Exact times at Y-gap; completed ages use interval. No natal tithi asserted by CE. Full moon strict Magha 120–133 1/3, broad 106 2/3–146 2/3; Makara solar proxy separate. Both lunar systems use next full moon for waxing fortnight.')
(out/'results.json').write_text(json.dumps(result,indent=2)+'\n')
with (out/'cells.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(dict.fromkeys(k for r in rows for k in r)));w.writeheader();w.writerows(rows)
print('tests',len(rows),'natal',result['natal'])
for k,s in sums.items():
    if k.endswith('|strict') or s['joint']:print(k,s)
