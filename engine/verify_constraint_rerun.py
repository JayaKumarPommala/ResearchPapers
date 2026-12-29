"""Recompute grouped representatives and analytic VJ weekday gap. No dates."""
import json,collections
from pathlib import Path
from fractions import Fraction as F
import numpy as np
from chronology import VW, V, FreePhase, inside, mod, SY
from native_model import NAMES,RANGES
P=Path(__file__).parent
j=json.loads((P/'constraint_rerun_results.json').read_text());fail=[];out=[]
for g in j['groups']:
 r=g['example'];s,sg,d=r['seed'];m=FreePhase('table',sg,d,s,r['epsilon']);t=np.array(r['local']);v=t-r['VJ_origin'];st=m.state(t);typ=r['month'];p=r['paksha'];B,K,H,A=t[1:]
 checks={'order':np.all(np.diff(t)>0),'B_K_weekday':m.weekday()==3 and (-1-int(np.floor(B)))%7==0,'B_K_same_convention':typ in m.months(B) and typ in m.months(K),'A_month':m.month_at(A,typ,True),'Y_noon':abs(st['hours'][0]-12)<1e-6,'H_noon':abs(st['hours'][3]-12)<1e-6,'B_central_day':abs(st['hours'][1]-12)<=st['daylight'][1]/10+1e-6,'A_daylight':abs(st['hours'][4]-12)<=st['daylight'][4]/2+1e-6,'K_root':abs(float(m.hclock(K,'limb')))<2e-7 and m.hclock(K+1e-5,'limb')>m.hclock(K-1e-5,'limb'),'K_midtime':abs(r['midnight_delta_min'])<=48,'H_phase':inside(st['phase'][3],*((144,156) if p==0 else (324,336))),'H_VJ_phase':inside(mod(V.lon(v[3],V.M)-V.lon(v[3],V.S)),*((144,156) if p==0 else (324,336))),'SS_chart_match':all(np.max(abs(m.graha(t,k)-np.array(a)))<1e-8 for k,a in r['grahas'].items()),'SS_gates':inside(st['moon'][0],226+2/3,240) and inside(st['phase'][1],60,72) and inside(st['lagna'][1],180,210) and inside(st['moon'][2],40,53+1/3) and inside(st['phase'][2],264,276) and inside(st['yoga'][2],173+1/3,186+2/3) and inside(st['lagna'][2],30,60) and inside(st['moon'][3],120,133+1/3) and inside(st['Jupiter'][3],120,150) and inside(st['moon'][4],133+1/3,160)}
 ages=np.array(r['arrival_ages'])*366; aa=np.array([16,15,14] if r['mode']=='completed' else [15,14,13]);checks['dual_clock_ages']=np.all((ages>=aa*366-1e-7)&(ages<(aa+1)*SY+1e-7))
 if not all(checks.values()):fail.append({'seed':r['seed'],'failed':[k for k,b in checks.items() if not b]})
 out.append({'seed':r['seed'],'source':r['source'],'tier':r['tier'],'month':typ,'mode':r['mode'],'checks':{k:bool(v) for k,v in checks.items()}})
gaps={}
for typ,(bw,kw) in enumerate(VW):
 values=[]
 for b0,b1,bi in bw:
  for k0,k1,ki in kw:
   l,h=k0-b1,k1-b0
   for g in range(0,741,7):
    if max(l,g+.25)<min(h,g+.75):values.append([g,l,h,bi,ki])
 gaps[typ]=values
three=[{'days':str(x),'elongation_deg':str(x*F(744,61)%360),'nakshatra_shift':str(x*F(603,610)%27)} for x in (F(5490,62),F(90),F(183,2))]
result={'verified_group_count':len(out),'failed':fail,'three_month_gate':three,'VJ_weekday_gap':gaps,'checks':out}
(P/'constraint_rerun_verification.json').write_text(json.dumps(result,indent=2))
print('verified groups',len(out),'failures',len(fail),'gaps',gaps)
