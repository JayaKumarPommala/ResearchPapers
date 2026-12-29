#!/usr/bin/env python3
"""Read-only regression auditor for Native_SS_Birth_Trajectory/native_model.py.
Usage: python audit_residuals.py --engine /path/to/Native_SS_Birth_Trajectory
Original SS root verses 1.29-54,57-58; 2.15-45.
Published dates are diagnostic inputs ONLY, never solver seeds or fitted constants.
"""
import argparse, sys, json, logging, math, hashlib, random
from fractions import Fraction
from pathlib import Path
from bisect import bisect_right
import numpy as np

P=Path(__file__).resolve().parent
p=argparse.ArgumentParser()
p.add_argument('--engine',type=Path,default=P.parent/'Native_SS_Birth_Trajectory')
p.add_argument('--out',type=Path,default=P)
a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True)
sys.path.insert(0,str(a.engine.resolve()))
import native_model as n
from phase_model import PhaseModel, BASE
from variable_phase import FreePhase
log=logging.getLogger('residual_audit');log.setLevel(logging.INFO)
log.addHandler(logging.StreamHandler())
log.addHandler(logging.FileHandler(a.out/'residual_audit.log',mode='w',encoding='utf-8'))
kernel=a.engine/'native_model.py';sha=lambda:hashlib.sha256(kernel.read_bytes()).hexdigest()
before=sha()
# Independent root-text transcription (not calibration). Radians only in smooth sensitivity.
YUG=4320000; CIV=1577917828; YEARS=1955880000
revs={'Sun':4320000,'Moon':57753336,'Mercury':4320000,'Venus':4320000,
      'Mars':2296832,'Jupiter':364220,'Saturn':146568,'MercuryS':17937060,
      'VenusS':7022376,'MoonA':488203,'Rahu':-232238}
aps={'Sun':387,'Mars':204,'Mercury':368,'Jupiter':900,'Venus':535,'Saturn':39}
MP={'Sun':(14,Fraction(41,3)),'Moon':(32,Fraction(95,3)),'Mars':(75,72),
    'Mercury':(30,28),'Jupiter':(33,32),'Venus':(12,11),'Saturn':(49,48)}
SP={'Mars':(235,232),'Mercury':(133,132),'Jupiter':(70,72),'Venus':(262,260),'Saturn':(39,40)}
J=(0,225,449,671,890,1105,1315,1520,1719,1910,2093,2267,2431,2585,2728,2859,
   2978,3084,3179,3256,3321,3372,3401,3431,3438)
EPOCH_CREATION=Fraction(YEARS*CIV,YUG)
bodies=('Sun','Moon','Mercury','Venus','Mars','Jupiter','Saturn','Rahu','Ketu')
ram={'Sun':139+48/60,'Moon':47+42/60,'Mars':91+6/60,'Mercury':152+48/60,
     'Jupiter':148+54/60,'Venus':102+54/60,'Saturn':224+42/60,'Rahu':106+24/60,'Ketu':286+24/60}
# Fagan/Rao chart as reported in Raman pp4-5; no fabricated exact degrees.
fagan={'Sun':4,'Moon':1,'Mars':0,'Mercury':4,'Jupiter':5,'Venus':4,'Saturn':10,'Rahu':6}
rao={**fagan,'Mercury':5,'Mars':7}
def wrap(x):return (x+180)%360-180
def mean(t,b):
    # Exact creation-day numerator, independent of modular_phase and of its origin table.
    return float((360*(EPOCH_CREATION+Fraction(float(t)))*revs[b]/CIV)%360)
def apo(t,b):
    return mean(t,'MoonA') if b=='Moon' else float((360*(EPOCH_CREATION+Fraction(float(t)))*aps[b]/(1000*CIV))%360)
def si(x):
    w=wrap(x);z=min(abs(w),180-abs(w))/3.75;i=min(int(z),23)
    return math.copysign((J[i]+(z-i)*(J[i+1]-J[i]))/3438,w)
def inv(x):
    u=abs(x)*3438;i=min(bisect_right(J,u)-1,23)
    return math.copysign((i+(u-J[i])/(J[i+1]-J[i]))*3.75,x)
def manda(k,b):
    s=si(k);p,q=MP[b];radius=float(p)+float(q-p)*abs(s)
    return inv(radius*s/360)
def shighra(k,b):
    # SS 2.40-42, signed koti added to trijya; hypotenuse then inverse jya.
    s,c=si(k),si(k+90);p,q=SP[b];radius=(p+(q-p)*abs(s))/360
    bph=radius*s;kph=radius*c
    karna=math.sqrt(bph*bph+(1+kph)*(1+kph))
    return inv(bph/karna)
def true(t,b):
    if b=='Ketu': return (mean(t,'Rahu')+180)%360
    x=mean(t,b)
    if b=='Rahu':return x
    u=apo(t,b)
    if b in ('Sun','Moon'):return (x+manda(u-x,b))%360
    q=mean(t,b+'S') if b in ('Mercury','Venus') else mean(t,'Sun')
    p1=shighra(q-x,b)/2;p2=manda(u-(x+p1),b)/2
    p3=manda(u-(x+p1+p2),b)
    p4=shighra(q-(x+p3),b)
    return (x+p3+p4)%360
def greg_jdn(y,m,d):
    # Meeus-style March-based integer formula for proleptic Gregorian.
    off=(14-m)//12;Y=y+4800-off;M=m+12*off-3
    return d+(153*M+2)//5+365*Y+Y//4-Y//100+Y//400-32045
def jul_alt(y,m,d):
    # Independently express Julian day as days since 1 CE Jan 1.
    month_days=(31,28+(y%4==0),31,30,31,30,31,31,30,31,30,31)
    return 1721424+365*(y-1)+(y-1)//4+sum(month_days[:m-1])+d-1
m=n.Native('table',1); smooth=n.Native('smooth',1)
assert n.D==CIV and n.REV==revs and n.AC==aps and  all(np.allclose(n.MP[k],[float(v) for v in MP[k]],atol=1e-14,rtol=0) for k in MP) and n.SP==SP
assert list(n.JYA)==list(J)
assert n.EPOCH==jul_alt(-3101,2,18)
assert EPOCH_CREATION.denominator==1 and EPOCH_CREATION%7==5
assert n.EPOCH%7==4
rng=random.Random(74187); errors={b:0 for b in bodies}; smoothdiff={b:0 for b in bodies}
# Random fractional days PLUS century/date boundary tests. Negative dates included.
ts=[0,-1,1,-0.75,0.75,-45869,-54286]+[rng.uniform(-2500000,2000000) for _ in range(250)]
for t in ts:
    for b in bodies:
        x=float(m.graha(t,b));y=true(t,b);errors[b]=max(errors[b],abs(wrap(x-y)))
        smoothdiff[b]=max(smoothdiff[b],abs(wrap(x-float(smooth.graha(t,b)))))
assert max(errors.values())<2e-8,(errors,ts)
for _ in range(500):
    y=rng.randint(-6000,2026);mo=rng.randrange(1,13);day=rng.randrange(1,29)
    x=n.jdn(y,mo,day);assert x==jul_alt(y,mo,day);assert n.julian(x-n.EPOCH)==(y,mo,day)
    assert n.sunrise_v(x-n.EPOCH)==x%7
log.info('Exact rate, scale, epicycle and 257-instant × 9-body independent phase/stage checks PASS')
log.info('500 Julian conversion and weekday checks PASS')
# Align undated family to same phase as dated native kernel without guessing a birth year.
fgap=int(EPOCH_CREATION)-BASE
checks=[]
for day in (0,-45869,-54286,-523100,-250000,123456):
    slow,anchor=divmod(fgap+day,CIV)
    f=FreePhase('table',1,anchor,slow,math.degrees(n.EPS))
    delta=max(abs(wrap(float(f.graha(.25,b))-float(m.graha(day+.25,b)))) for b in bodies)
    assert delta<2e-8 and f.weekday()==n.sunrise_v(day)
    checks.append({'day':day,'slow':slow,'anchor':anchor,'max_longitude_diff':delta})
log.info('Dated and undated phase-family link PASS (six arbitrary instants)')
# Specific diagnostic of stale helper: not used by primary graha path.
helper={'MoonA_at_zero_actual':float(n.mean_exact(0,'MoonA')),'MoonA_at_zero_expected':float(m.mean(0,'MoonA')),
        'Sun_fractional_actual':float(n.mean_exact(0.5,'Sun')),'Sun_fractional_expected':float(m.mean(0.5,'Sun'))}
assert helper['MoonA_at_zero_actual']!=helper['MoonA_at_zero_expected']
log.warning('Confirmed unused mean_exact helper omits MoonA origin and silently truncates fractional input: %s',helper)
# Date branches not fitted. Gregorian same numeral, mistaken year zero, adjacent reference nights.
scenarios=[]
for label,y,mo,d in [('Raman',-3227,7,20),('Fagan',-3250,7,4)]:
    for branch,a0 in [('Julian',n.jdn(y,mo,d)),('Gregorian_same_label',greg_jdn(y,mo,d)),
                      ('wrong_BCE_sign_negative_control',n.jdn(y-1,mo,d)),
                      ('Julian_previous_day',n.jdn(y,mo,d)-1),('Julian_next_day',n.jdn(y,mo,d)+1)]:
        day=a0-n.EPOCH;t=float(m.solar_event(day));g={b:float(m.graha(t,b)) for b in bodies}
        ay=float(m.ayana(t));asc=float(m.loc(t)[1])
        # Anchor to solar elongations; eliminates a *uniform* frame offset only.
        row=dict(source=label,branch=branch,julian_date=n.date(day),jdn=a0,ahargana=day,
                 native_t=t,midnight_shift_min=(t-day)*1440,weekday_before_sunrise=n.sunrise_v(day),
                 longitudes=g,aya=ay,asc=asc,elongation=(g['Moon']-g['Sun'])%360,
                 stage_trace=m.trace_grahas(t),seven_body_rms=None)
        if label=='Raman':
            row['raw_resid']={b:wrap(g[b]-ram[b]) for b in bodies}
            row['solar_relative_resid']={b:wrap((g[b]-g['Sun'])-(ram[b]-ram['Sun'])) for b in bodies if b!='Sun'}
            # Explicit, non-calibrated frame conversion, using each source's own convention.
            row['raman_sayana']={b:(v-50-40/60)%360 for b,v in ram.items()}
            row['native_sayana']={b:(v+ay)%360 for b,v in g.items()}
            row['sayana_resid']={b:wrap(row['native_sayana'][b]-row['raman_sayana'][b]) for b in bodies}
            row['seven_body_rms']=math.sqrt(sum(row['raw_resid'][b]**2 for b in bodies[:7])/7)
        else:
            row['fagan_sign_match']={b:int(g[b]//30)==s for b,s in fagan.items()}
            row['rao_sign_match']={b:int(g[b]//30)==s for b,s in rao.items()}
        scenarios.append(row)
        log.info('%s | %s | %s | Moon %.6f Venus %.6f Saturn %.6f solar elong %.6f',label,branch,n.date(day),g['Moon'],g['Venus'],g['Saturn'],row['elongation'])
# Noon/whole-night and ±48-minute sensitivity, no time fitting.
diags={}
for label in ['Raman','Fagan']:
    r=next(r for r in scenarios if r['source']==label and r['branch']=='Julian')
    t=r['native_t'];g=r['longitudes']
    result={}
    for name,delta in [('48_min',48/1440),('12_h',.5),('24_h',1.),('6_h',.25)]:
        q=np.linspace(t-delta,t+delta,361)
        values={b:m.graha(q,b) for b in bodies}
        result[name]={b:float(np.max(np.abs(n.wrap(values[b]-g[b])))) for b in ('Moon','Venus','Saturn','Sun')}
    result['smooth_vs_table']={b:wrap(float(smooth.graha(t,b))-g[b]) for b in bodies}
    result['bhujantara_arcmin']={b:float(m.bhujantara(t,b))*60 for b in bodies[:7]}
    result['mean_minus_true']={b:wrap(float(m.mean(t,b))-g[b]) for b in bodies[:7]}
    result['day_sample_signs']={b:sorted(set(int(x//30) for x in m.graha(np.linspace(t,t+1,721),b))) for b in fagan}
    diags[label]=result
# Lagadha remains a separate exact mean calendar, not a replacement for SS planetary rates.
month_f={'synodic':Fraction(1830,62)*3,'civil':Fraction(90),'solar':Fraction(366,4)}
lagadha={}
for b,days in month_f.items():
    lagadha[b]={'days':float(days),'moon_advance_mod27':float((days*Fraction(603,610))%27),
                'sun_advance_naksatra':float(days*Fraction(9,122)),
                'tithi_shift':float((days*Fraction(62,61))%30)}
# Complete bounded 5-year VJ search for same month+weekday bridge based only on phase ranges.
# From shukla 6 [5,6) to krishna 8 [22,23), times of day given noon and midnight approx.
eligible=[]
for k in range(63):
    lo=float((16+30*k)*Fraction(61,62));hi=float((18+30*k)*Fraction(61,62))
    hits=[j for j in range(math.floor(lo)-1,math.ceil(hi)+2) if j%7==0 and lo<j+.5<hi]
    if hits:eligible.append({'extra_lunations':k,'elapsed_day_bounds_open':[lo,hi],'sunrise_counts':hits})
# The sunrise day gap counting offset depends on precise local times. This test assumes B 12:00 / K next midnight only.
result=dict(engine_sha256=before,unchanged=before==sha(),exact_creation_days=int(EPOCH_CREATION),
            epoch_jdn=n.EPOCH,independent_checks={'instant_count':len(ts),'body_count':len(bodies),
            'max_error_by_body_deg':errors,'julian_roundtrips':500,'max_smooth_table_by_body_deg_in_samples':smoothdiff,
            'phase_family':checks},stale_helper=helper,published_raman=ram,reported_fagan_signs=fagan,
            reported_rao_signs=rao,scenarios=scenarios,sensitivity=diags,
            lagadha={'three_months':lagadha,'mean_DSS':float(Fraction(360*57753336,CIV)),
                     'mean_DVJ':float(Fraction(360*67,1830)),'weekday_phase_only_candidates':eligible})
assert result['unchanged']
(a.out/'residual_audit.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
log.info('Kernel unchanged %s; result JSON saved.',before)
