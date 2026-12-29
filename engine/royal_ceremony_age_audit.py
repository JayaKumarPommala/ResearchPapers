"""Epoch-free royal ceremony replay of archived B2/B3 cells.
No new age numerals inferred from the Sanskrit. All serial joins and bounded
gaps below are explicit sensitivity scenarios, not additions to primary text.
"""
import base64,gzip,hashlib,json,logging
from pathlib import Path
from collections import defaultdict,Counter
import numpy as np
import vj as V
from native_model import D,REV,mod,wrap
from chronology import mono_band
from location_linked_trajectory import site,HASTINA,DBM

P=Path(__file__).resolve().parent
src=P/'derived/location_linked_trajectory'
out=P/'derived/royal_ceremony_age_audit';out.mkdir(exist_ok=True)
logging.basicConfig(filename=out/'audit.log',filemode='w',level=logging.INFO,format='%(message)s',force=True)
frozen=['native_model.py','phase_model.py','variable_phase.py','vj.py','dbm.py','libdbm.so','chronology.py','location_linked_trajectory.py','grammar_linked_trajectory.py']
def hashes():return {f:hashlib.sha256((P/f).read_bytes()).hexdigest() for f in frozen}
before=hashes()
raw=gzip.decompress(base64.b64decode(''.join(p.read_text() for p in sorted(src.glob('witnesses.json.gz.b64.part*')))))
sha=hashlib.sha256(raw).hexdigest();assert sha==json.loads((src/'archive_manifest.json').read_text())['uncompressed_sha256']
rows=[r for r in json.loads(raw) if r['tag']=='fixed48_local_day_native_varana'];assert len(rows)==192
Y,O,F,X=1,6,7,10
m=site(HASTINA);sy=D/REV['Sun'];sm=D/(REV['Moon']-REV['Sun']);vm=360/V.E
clocks={'VJ':(float(V.Y),vm),'SS':(sy,sm)}
roots=Counter()
def b(q,i,j):return tuple(float(x) for x in q.bounds(i,j)[:2])
def fix(q,i,j,d):q.interval(i,j,d,d,False,False)
def ext(q,n):
    k=len(q.q);z=DBM(k+n);z.q[:k,:k]=q.q;z.o[:k,:k]=q.o
    return z,list(range(k,k+n))
def inter(xs,ys):return [(max(a,c),min(b,d)) for a,b in xs for c,d in ys if max(a,c)<=min(b,d)]
def window(q,j,win):
    z=q.copy();z.interval(0,j,*win,False,False);return z if z.close()==1 else None
def hull(ws):return [min(a for a,b in ws),max(b for a,b in ws)] if ws else None

# Precompute phase roots for all possible forward and independent backward trial
# windows. Limits concern relative coordinates only, no civil calendar year.
LO,HI=10000.,31000.
fm=[];t=m.phase_event(LO,180,True)
while t<HI:
    assert abs(float(wrap(m.ph(t)-180)))<2e-7
    fm.append((t,float(m.lum(t,'Moon'))))
    t=m.phase_event(t,180,True,strict=True)
assert all(25<b[0]-a[0]<34 for a,b in zip(fm,fm[1:]))
sssol=mono_band(m,lambda t:mod(m.lum(t,'Sun')+m.ayana(t)),LO,HI,270,285,roots,step=2)
sssol30=mono_band(m,lambda t:mod(m.lum(t,'Sun')+m.ayana(t)),LO,HI,270,300,roots,step=2)
CACHE={}
STARS={'KARTTIKA':(26+2/3,40.),'MAGHA':(120.,133+1/3),'CAITRA':(173+1/3,186+2/3)}
def star(x,name,mode):
    a,b=STARS[name]
    # Narrow namesake mansion vs broader month-name proxy, +/- 15 degrees
    return a<=x<b if mode=='narrow' else (a+b)/2-15<=x<(a+b)/2+15
def phasebefore(t,p,engine):
    return float(m.phase_event(t,p,False)) if engine=='SS' else t-(180-p)/V.E
def phaseafter(t,p,engine):
    return float(m.phase_event(t,p,True)) if engine=='SS' else t+(p-180)/V.E
def calendars(engine,o,mode):
    key=(engine,0. if engine=='SS' else o,mode)
    if key in CACHE:return CACHE[key]
    if engine=='SS':fl=fm;sol=sssol;sol30=sssol30
    else:
        k0=int(np.floor(((LO-o)*V.E-180)/360))
        k1=int(np.ceil(((HI-o)*V.E-180)/360))
        fl=[(o+(360*k+180)/V.E,float(V.lon((360*k+180)/V.E,V.M))) for k in range(k0,k1+1)]
        n0=int(np.floor((LO-o)/V.Y));n1=int(np.ceil((HI-o)/V.Y))
        sol=[(o+n*V.Y,o+n*V.Y+15.) for n in range(n0,n1+1)]
        sol30=[(o+n*V.Y,o+n*V.Y+30.) for n in range(n0,n1+1)]
    # First civil/lunar day Kārttika: test first bright tithi and first dark
    # tithi, separately. Purnimanta dark fortnight belongs to NEXT full moon.
    # Both are conditional mappings of prathame 'hani, not explicit paksha.
    kb=[];kd=[];qph=[];caitra=[];magha=[];ordered=[]
    for i,(f,l) in enumerate(fl):
        if star(l,'KARTTIKA',mode):
            kb.append((phasebefore(f,0,engine),phasebefore(f,12,engine)))
            if i:kd.append((fl[i-1][0],phaseafter(fl[i-1][0],192,engine)))
        if star(l,'MAGHA',mode):
            # Early/late interpretations of "one third of bright fortnight remains"
            # pooled in a broad two-tithi band (9-11 elapsed tithis).
            qph.append((phasebefore(f,108,engine),phasebefore(f,132,engine)))
            magha.append(f)
            if i+2<len(fl):
                f2,l2=fl[i+2];ordered.append((qph[-1],f2,star(l2,'CAITRA',mode),l2))
        if star(l,'CAITRA',mode):caitra.append(f)
    res=dict(K_bright=kb,K_dark=kd,Q_phase=qph,Q_solstice=inter(qph,sol),Q_solstice30=inter(qph,sol30),Caitra=caitra,Magha=magha,ordered=ordered)
    CACHE[key]=res;return res
stats=defaultdict(lambda:dict(tested=0,pass_cells=0,age_days=defaultdict(list),event_days=defaultdict(list),candidate_windows=0))
def report(r,key,zs,events):
    s=stats[f"B{r['branch']}|{key}"];s['tested']+=1
    s['pass_cells']+=bool(zs);s['candidate_windows']+=len(zs)
    for z in zs:
        for name,j in events.items():
            s['age_days'][name].append(b(z,Y,j));s['event_days'][name].append(b(z,0,j))
    logging.info('B%s lat=%s lon=%s %s windows=%s',r['branch'],r['lat'],r['lon'],key,len(zs))

def add_phase(q,j,ws):
    lo,hi=b(q,0,j)
    assert LO<lo<=hi<HI,(lo,hi)
    return [z for w in ws if w[1]>=lo and w[0]<=hi for z in [window(q,j,w)] if z is not None]
def add_caitra(q,Q,A,ws,yr,first_only):
    lo,hi=b(q,0,Q)
    choices=[f for f in ws if lo<=f<=hi+3*yr]
    if first_only:choices=choices[:1] # Q windows are ~2 days, nowhere near Caitra FM
    out=[]
    for f in choices:
        z=window(q,A,(f,f))
        if z is not None and z.bounds(Q,A)[0]>=-1e-8:out.append(z)
    return out
def ordered_caitra(q,Q,A,cal,require_band):
    lo,hi=b(q,0,Q);out=[]
    for w,f,band,longitude in cal['ordered']:
        if w[1]<lo or w[0]>hi or (require_band and not band):continue
        z=window(q,Q,w)
        if z is not None:
            z=window(z,A,(f,f))
            if z is not None:out.append(z)
    return out
# Age-independent pair projection theorem: all constraint edges below attach
# to common coordinates except explicitly marked backward lifespan tests.
idx=[i for i in range(len(rows[0]['matrix'])) if i!=Y]
pairs=0
for r in [r for r in rows if r['branch']==2]:
    if any(r['lat']==s['lat'] and r['lon']==s['lon'] and np.allclose(np.array(r['matrix'])[np.ix_(idx,idx)],np.array(s['matrix'])[np.ix_(idx,idx)],atol=1e-8,rtol=0) and np.array_equal(np.array(r['open'])[np.ix_(idx,idx)],np.array(s['open'])[np.ix_(idx,idx)]) for s in rows if s['branch']==3):pairs+=1
assert pairs==96

for r in rows:
    q=DBM(q=r['matrix'],o=r['open']);assert q.close()==1
    o0,o1=b(q,0,O);assert abs(o1-o0)<1e-8
    for clock,(yr,mo) in clocks.items():
        # App 80 one-year after preceding event, not after arrival.
        # Deliberately only conditional arrival+1year trial; actual reference
        # event in App 80 is preceding training, not explicitly arrival.
        z,(U,)=ext(q,1);fix(z,F,U,yr);z.add(X,U,0,False)
        report(r,f'{clock}/heir_arrival_plus_year_trial',[z] if z.close()==1 else [],{'heir':U})
        for lac in (0,1):
            for months in (6,12):
                # App67 serial forward: I=Indraprastha foundation, J=pre-Rajasūya
                # Kārttika marker, R=Rajasūya, L=loss/exile start, E=exile end,
                # C=postwar coronation, Q=50-night visit, A=Caitra initiation.
                z,ids=ext(q,8);I,J,R,L,E,C,Q,A=ids
                fix(z,X,I,(lac+6)*yr+months*mo)
                z.add(J,I,-(12*yr+14*mo),False) # personal exile and hall duration
                z.add(R,J,-13.,False) # at least 13 elapsed days from first to 14th label
                z.add(L,R,0.,False);fix(z,I,L,23*yr);fix(z,L,E,13*yr)
                # Unattested upper gap after exile: one year, explicitly sensitivity.
                z.interval(E,C,mo,mo+yr,False,False)
                z.interval(C,Q,49.,51.,False,False)
                z.interval(Q,A,0.,3*yr,True,False)
                assert z.close()==1
                prefix=f'{clock}/lac{lac}/months{months}'
                report(r,prefix+'/serial_base',[z],{'Indraprastha':I,'Rajasuya':R,'coronation':C,'visit':Q,'Ashvamedha':A})
                for mode in ('narrow','broad'):
                    cal=calendars(clock,o0,mode)
                    for paksha in ('bright','dark'):
                        zs=add_phase(z,J,cal['K_'+paksha])
                        report(r,prefix+f'/{mode}/{paksha}/Karttika',zs,{'pre_Rajasuya':J,'Rajasuya':R})
                        for qmode in ('Q_phase','Q_solstice','Q_solstice30'):
                            zz=[v for s in zs for v in add_phase(s,Q,cal[qmode])]
                            report(r,prefix+f'/{mode}/{paksha}/{qmode}',zz,{'Rajasuya':R,'coronation':C,'visit':Q})
                            za=[v for s in zz for v in add_caitra(s,Q,A,cal['Caitra'],yr,True)]
                            report(r,prefix+f'/{mode}/{paksha}/{qmode}/first_Caitra',za,{'Rajasuya':R,'coronation':C,'visit':Q,'Ashvamedha':A})
                            for require_band in (False,True):
                                zord=[v for s in zz for v in ordered_caitra(s,Q,A,cal,require_band)]
                                report(r,prefix+f'/{mode}/{paksha}/{qmode}/second_fullmoon_band{int(require_band)}',zord,{'Rajasuya':R,'coronation':C,'visit':Q,'Ashvamedha':A})
        # Independent backwards test of 108-year lifespan, 36-year reign,
        # last six months serial. No forward chain imposed, as it conflicts.
        for age_mode,dur in [('exact108',0.),('completed108',yr)]:
            z,(C,Q,A)=ext(q,3)
            z.interval(Y,C,72*yr-6*mo,72*yr-6*mo+dur,False,dur!=0)
            z.interval(C,Q,49.,51.,False,False);z.interval(Q,A,0.,3*yr,True,False)
            assert z.close()==1
            report(r,f'{clock}/backward/{age_mode}/base',[z],{'coronation':C,'visit':Q})
            for mode in ('narrow','broad'):
                cal=calendars(clock,o0,mode)
                for qmode in ('Q_phase','Q_solstice','Q_solstice30'):
                    zz=add_phase(z,Q,cal[qmode])
                    report(r,f'{clock}/backward/{age_mode}/{mode}/{qmode}',zz,{'coronation':C,'visit':Q})
                    za=[v for s in zz for v in add_caitra(s,Q,A,cal['Caitra'],yr,True)]
                    report(r,f'{clock}/backward/{age_mode}/{mode}/{qmode}/first_Caitra',za,{'coronation':C,'visit':Q,'Ashvamedha':A})
                    for require_band in (False,True):
                        zord=[v for s in zz for v in ordered_caitra(s,Q,A,cal,require_band)]
                        report(r,f'{clock}/backward/{age_mode}/{mode}/{qmode}/second_fullmoon_band{int(require_band)}',zord,{'coronation':C,'visit':Q,'Ashvamedha':A})
        # 14.86.4,8 calls out Magha bright 12 by proximity to full moon;
        # 14.71.4 prescribes Caitra dīkṣā. Compare exact consecutive root
        # count only as a same-milestone hypothesis (different stages possible).
        for mode in ('narrow','broad'):
            cal=calendars(clock,o0,mode)
            for n in (1,2,3):
                gaps=[(a-f,a-f) for f in cal['Magha'] for a in cal['Caitra'] if (n-.3)*mo<a-f<(n+.3)*mo]
                # no branch link: report calendar consistency, not age or time
                key=f'B{r["branch"]}|{clock}/calendar_only/{mode}/Magha_to_Caitra/{n}lunation'
                s=stats[key];s['tested']+=1;s['pass_cells']+=bool(gaps);s['candidate_windows']+=len(gaps)
                s['event_days']['gap'].extend(gaps)
                logging.info('%s count=%s',key,len(gaps))

for s in stats.values():
    for key in ('age_days','event_days'):
        s[key]={k:hull(v) for k,v in s[key].items()}
# Quantify the discriminating SS broad-Magha window, including a check
# of whether the next full moons would be mislabeled under the broad proxy.
diagnostics={}
cal=calendars('SS',0.,'broad')
for branch in (2,3):
    lo,hi=stats[f'B{branch}|SS/backward/completed108/base']['event_days']['visit']
    nearest=[]
    for a,b0 in cal['Q_phase']:
        gap=max(lo-b0,a-hi,0.)
        if gap>65:continue
        mid=(a+b0)/2
        f=m.phase_event(mid,180,True);following=[];t=f
        for k in range(3):
            following.append(dict(relative_day=float(t),moon_deg=float(m.lum(t,'Moon'))))
            t=m.phase_event(t,180,True,strict=True)
        nearest.append(dict(visit_window=[a,b0],days_outside=gap,
          tropical_sun_midpoint_deg=float(mod(m.lum(mid,'Sun')+m.ayana(mid))),
          full_moons=following))
    diagnostics[str(branch)]=dict(allowed_visit=[lo,hi],nearest=nearest)
assert before==hashes()
result=dict(cells=len(rows),paired_without_Y=pairs,archive_sha256=sha,hashes_unchanged=True,existing_engine_hashes=before,
  clocks=clocks,branch_boundary_diagnostics=diagnostics,relative_scan=[LO,HI],tests=sum(s['tested'] for s in stats.values()),passes=sum(s['pass_cells'] for s in stats.values()),
  results=dict(stats),notes=[
  'No absolute year, astronomical constants or underlying phase-family origins changed.',
  'No explicit numerical age at ceremonies authenticated. All ages reported are conditional projections.',
  'One-year arrival-to-heir appointment is sensitivity only: App80 refers to preceding context, not explicitly arrival.',
  'Serial forward includes conditional lac-year and overlapping six-month alternatives, exact 23 and 13 year joins; post-exile wait until coronation limited to one year plus month of mourning as a scenario, not a textual maximum.',
  'Kārttika first day as first tithi; bright and Pūrṇimānta dark tested separately. Month-name proxies narrow mansion and broad 30° band not literal lunar positions at ceremonies.',
  '13.153.28 bright fortnight one third remaining represented by 108–132° band. Solstice test permits native Sun 270–285° or VJ first 15 days after seasonal origin, not exact solstice.',
  '50 nights mapped to 49–51 days sensitivity. First subsequent Caitra exact full moon after visit used only as a timing scenario, no known textual year gap. Dīkṣā is not completion of rite.',
  'Independent lifespan branch assumes 108 years at final milestone and 36 years plus six months elapsed from coronation. Not all narrative durations simultaneous; no forcing contradictory serial sums.',
  'Additional solstice30 sensitivity (SS 270–300°, VJ 30 days); ordinal second-full-moon scenario preserves intervening Phalguna, with or without separate approximate mansion band. This assumes no extra lunation and same annual sequence, not attested for Q to A. First_Caitra can label adjacent lunations incorrectly under broad proxy and is not promoted.',
  'Calendar-only Magha-Caitra interval is a phase-root check across relative search horizon, not proof both passages describe same sacrificial stage.',
  'Counts repeat scenarios and windows; not evidence weights.'
  ])
(out/'results.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
print('cells',len(rows),'tests',result['tests'],'passes',result['passes'])
for key,s in stats.items():
    if '/lac1/months12/serial_base' in key or ('/lac1/months12/broad/bright/Q_solstice/first_Caitra' in key) or ('/backward/' in key and 'broad/Q_solstice/first_Caitra' in key) or ('/calendar_only/narrow/' in key):
        print(key,s)
