"""Three disputed month labels as sensitivity only, on frozen 192-cell archive.
Compute next-full-moon naming, solar sign, and location-specific ASC; no year.
Also exact Lagadha interval arithmetic for every Purna-class tithi and both
lunar-month conventions. Native kernel not changed.
"""
import base64,gzip,hashlib,json,csv
from pathlib import Path
from collections import defaultdict
import numpy as np
from location_linked_trajectory import site,V,DBM
P=Path(__file__).resolve().parent; src=P/'derived/location_linked_trajectory';out=P/'derived/yudhisthira_three_month_audit';out.mkdir(exist_ok=True)
raw=gzip.decompress(base64.b64decode(''.join(p.read_text() for p in sorted(src.glob('witnesses.json.gz.b64.part*')))))
sha=hashlib.sha256(raw).hexdigest();assert sha==json.loads((src/'archive_manifest.json').read_text())['uncompressed_sha256']
R=[r for r in json.loads(raw) if r['tag']=='fixed48_local_day_native_varana'];assert len(R)==192
# Convention: name by a full Moon in the eponymous equal-sector mansion;
# one-mansion extension is a distinct sensitivity, not exact naming.
bands={'Ashvina':(0.,40/3),'Karttika':(80/3,40.),'Jyeshtha':(680/3,240.)}
def cyc_inside(x,l,h):
    return (x-l)%360<h-l
def circular_parts(l,h):
    if h-l>=360:return [(0.,360.)]
    a=l%360;b=a+h-l
    return [(a,b)] if b<=360 else [(a,360.),(0.,b-360)]
def overlap(a,b):return any(max(l,x)<min(h,y) for l,h in a for x,y in b)
def keys(a):
    return {k:bool(overlap(a,circular_parts(l,h))) for k,(l,h) in bands.items()}
S=V.S;E=V.E;M=V.M
analytic=[]
for ti in (5,10,15,20,25,30):
    el,eh=12*(ti-1),12*ti
    for convention in ('amanta','purnimanta'):
        target=180 if ti<=15 or convention=='amanta' else 540
        # lunar longitude at naming full moon = lambda_M + M/E * (target-elong)
        l=680/3+M/E*(target-eh);h=240+M/E*(target-el)
        a=circular_parts(l,h)
        analytic.append(dict(tithi=ti,convention=convention,full_moon_arc=a,strict_month=keys(a),
          wide_month={k:overlap(a,circular_parts(x-40/3,y+40/3)) for k,(x,y) in bands.items()},
          solar_tula=overlap(circular_parts(680/3-eh,240-el),[(180,210)])))
rows=[]
for i,r in enumerate(R):
    q=DBM(q=r['matrix'],o=r['open']);assert q.close()==1
    t,u,*_=q.bounds(0,1);o,ou,*_=q.bounds(0,6);assert t==u and o==ou
    m=site((r['lat'],r['lon']))
    p=float(m.ph(t));v=float(V.E*(t-o)%360)
    assert p<180 and v<180
    fm=float(m.lum(m.phase_event(t,180,True),'Moon'));k=int(np.floor(V.E*(t-o)/360));vf=float(V.lon((360*k+180)/V.E,V.M))
    row=dict(cell=i,branch=r['branch'],lat=r['lat'],lon=r['lon'],native_sun=float(m.lum(t,'Sun')),native_moon=float(m.lum(t,'Moon')),native_E=p,native_fullmoon=fm,native_ASC=float(m.loc(t)[1]),vj_sun=float(V.lon(t-o,V.S)),vj_moon=float(V.lon(t-o,V.M)),vj_E=v,vj_fullmoon=vf)
    for mode,delta in [('strict',0),('wide',40/3)]:
        for name,(l,h) in bands.items():
            for clk,f in [('native',fm),('vj',vf)]:row[f'{clk}_{name}_{mode}']=int(cyc_inside(f,l-delta,h+delta))
    row['native_tula']=int(cyc_inside(row['native_sun'],180,210));row['vj_tula']=int(cyc_inside(row['vj_sun'],180,210));row['native_dhanu_ASC']=int(cyc_inside(row['native_ASC'],240,270))
    rows.append(row)
summary={}
for b in (2,3):
    rr=[r for r in rows if r['branch']==b];summary[b]={'cells':len(rr)}
    for k in ('native_sun','native_moon','native_E','native_fullmoon','native_ASC','vj_sun','vj_moon','vj_E','vj_fullmoon'):
        summary[b][k]=[min(r[k] for r in rr),max(r[k] for r in rr)]
    for k in rr[0]:
        if k.endswith(('_strict','_wide','_tula','_ASC')) and k!='native_ASC':summary[b][k]=sum(r[k] for r in rr)
result=dict(scope='192 frozen cells; not all possible phase families. Month hypotheses are noncanonical.',archive_sha256=sha,kernel_hashes={f:hashlib.sha256((P/f).read_bytes()).hexdigest() for f in ['native_model.py','phase_model.py','variable_phase.py','vj.py','dbm.py','chronology.py','location_linked_trajectory.py']},summary=summary,analytic_VJ_purna=analytic,
    comparison={'Raghavan':{'sun':181,'moon':236,'E':55,'VJ_illustrative_next_fullmoon':(236+M/E*(180-55))%360},'unverified_2504_table':{'mean_sun':108+14/60,'moon':118+27/60,'listed_difference':10+13/60,'note':'not a true elongation if mixed mean and true; provenance and coordinate frame unverified'}})
(out/'results.json').write_text(json.dumps(result,indent=2)+'\n')
with (out/'cells.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
print(json.dumps(result,indent=2))
