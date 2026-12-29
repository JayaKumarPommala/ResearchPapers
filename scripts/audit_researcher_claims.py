#!/usr/bin/env python3
"""Read-only forward diagnostics. No researcher date is a solver prior.
Compare both proleptic calendar interpretations, and ±1 muhūrta at midnight.
"""
import csv, hashlib, json, sys
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'engine'))
from native_model import Native, EPOCH, jdn, sunrise_v
from reproduce import alignment, lunar_details, BODIES
def greg_jdn(y,m,d):
    a=(14-m)//12; y+=4800-a; m+=12*a-3
    return d+(153*m+2)//5+365*y+y//4-y//100+y//400-32045
def distance(x,lo,hi):
    x=np.asarray(x)%360
    return np.where((x>=lo)&(x<hi),0,np.minimum(abs((x-lo+180)%360-180),abs((x-hi+180)%360-180)))
def fmt(x):return f"{x:.4f}"
def rise(m,mid,kind):
    g=mid+np.linspace(-.65,.65,189)
    h=m.hclock(g,kind)
    roots=[brentq(lambda t:float(m.hclock(t,kind)),a,b,xtol=2e-10) for a,b,ha,hb in zip(g[:-1],g[1:],h[:-1],h[1:]) if ha<0<=hb]
    return min(roots,key=lambda t:abs(t-mid)) if roots else None
kernel=ROOT/'engine/native_model.py'
before=hashlib.sha256(kernel.read_bytes()).hexdigest()
m=Native('table',1)
target={'Sun':(120,150),'Moon':(40,160/3),'Aṣṭamī':(264,276),'Harṣaṇa':(520/3,560/3),'Vṛṣabha lagna':(30,60)}
dates=[('Raman',3228,7,20),('Fagan',3251,7,4),('Bansal',3228,7,21),('Gyananand',3227,7,21)]
rows=[]
for who,y,mo,d in dates:
    for cal,fn in [('Julian',jdn),('Gregorian',greg_jdn)]:
        day=int(fn(1-y,mo,d)-EPOCH)
        mid=float(m.solar_event(np.array([day]))[0]); ts=mid+np.arange(-48,49)/1440
        sun=m.graha(ts,'Sun');moon=m.graha(ts,'Moon')
        _,asc,_,_=m.loc(ts)
        values=dict(Sun=sun,Moon=moon,**{'Aṣṭamī':(moon-sun)%360,'Harṣaṇa':(moon+sun)%360,'Vṛṣabha lagna':asc})
        vals={k:float(v[48]) for k,v in values.items()}
        distances={k:distance(values[k],*b) for k,b in target.items()}
        joint=np.logical_and.reduce([(v>=target[k][0])&(v<target[k][1]) for k,v in values.items()])
        rises={k:rise(m,mid,k) for k in ('geo','center','limb')}
        rise_offsets={k:None if t is None else (t-mid)*1440 for k,t in rises.items()}
        row=dict(author=who,year_BCE=y,month=mo,day=d,calendar=cal,ahargana_day=day,
            weekday=('Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday')[sunrise_v(day)],
            **{k+'_mid_deg':v for k,v in vals.items()},
            **{k+'_mid_miss_deg':float(v[48]) for k,v in distances.items()},
            **{k+'_best_individual_miss_deg':float(v.min()) for k,v in distances.items()},
            **{k+'_rise_offset_min':v for k,v in rise_offsets.items()},
            joint_angular_hits_97=int(joint.sum()),
            **{k+'_mid_deg':float(m.graha(mid,k)) for k in BODIES if k not in ('Sun','Moon')})
        rows.append(row)
assert hashlib.sha256(kernel.read_bytes()).hexdigest()==before
out=ROOT/'engine/derived/researcher_gate_diagnostics.csv'
with out.open('w',newline='',encoding='utf-8') as f:
    w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
print('Verified frozen kernel SHA-256:',before)
for r in rows:
    print(r['author'],r['calendar'],r['weekday'],'joint',r['joint_angular_hits_97'], 'moonrise',r['center_rise_offset_min'], 'misses',[round(r[k+'_mid_miss_deg'],3) for k in target])
