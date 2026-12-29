"""Epoch-free extension of retained closed DBM cells. No new seeds/constants.
Trial sunrise window is a feasibility demonstration, not a claimed age/gestation.
"""
import base64,gzip,hashlib,json,logging,csv
from pathlib import Path
from collections import defaultdict
import numpy as np
from location_linked_trajectory import site,dawn_dusk,V,SY,DBM
P=Path(__file__).resolve().parent
src=P/'derived/location_linked_trajectory'
out=P/'derived/karna_vidura_audit';out.mkdir(exist_ok=True)
log=logging.getLogger('karna_vidura');log.setLevel(logging.INFO)
log.addHandler(logging.FileHandler(out/'audit.log',mode='w'))
raw=gzip.decompress(base64.b64decode(''.join(p.read_text() for p in sorted(src.glob('witnesses.json.gz.b64.part*')))))
assert hashlib.sha256(raw).hexdigest()==json.loads((src/'archive_manifest.json').read_text())['uncompressed_sha256']
cells=[r for r in json.loads(raw) if r['tag']=='fixed48_local_day_native_varana']
assert len(cells)==192
rows=[]
for i,r in enumerate(cells):
    q=DBM(q=r['matrix'],o=r['open']);assert q.close()==1
    x=q.witness();assert x is not None
    y=float(x[1]);origin=float(x[6])
    # Location of Kunti's palace uncertain. Use existing retained site's
    # latitude/longitude as proxy only; no claim of precise historical birthplace.
    m=site((r['lat'],r['lon']))
    ds,_=dawn_dusk(m,np.arange(np.floor(y-2*SY)-1,np.ceil(y-SY)+1))
    ds=ds[(ds>=y-2*SY)&(ds<y-SY)]
    ss=np.asarray(m.ph(ds));vj=(V.E*(ds-origin))%360
    mask=(ss>=120)&(ss<180)&(vj>=120)&(vj<180)
    both=ds[mask];assert len(both)>0,(i,r['branch'])
    j=np.flatnonzero(mask)[0];t=float(ds[j])
    # Strict order Vidura < Karna < Y can always be projected existentially:
    # C < X < marriage < Y in Vana; X=C < marriage < Y in Bhagavata.
    # No assertion that Vidura predates Karna in original text.
    row=dict(cell=i,branch=r['branch'],lat=r['lat'],lon=r['lon'],
        trial_joint_dawns=int(mask.sum()),SS_dawns=int(((ss>=120)&(ss<180)).sum()),
        VJ_dawns=int(((vj>=120)&(vj<180)).sum()),
        example_conception_days_before_Y=y-t,
        SS_phase_deg=float(ss[j]),VJ_phase_deg=float(vj[j]),
        SS_sun_deg=float(m.lum(t,'Sun')),SS_moon_deg=float(m.lum(t,'Moon')),
        VJ_sun_deg=float(V.lon(t-origin,V.S)),VJ_moon_deg=float(V.lon(t-origin,V.M)))
    rows.append(row)
    log.info('cell=%d B%d joint=%d SS=%d VJ=%d example E_SS=%.9f E_VJ=%.9f',i,r['branch'],row['trial_joint_dawns'],row['SS_dawns'],row['VJ_dawns'],ss[j],vj[j])
summary={}
for b in (2,3):
    rr=[r for r in rows if r['branch']==b]
    summary['B'+str(b)]={'cells':len(rr),'joint_feasible':sum(r['trial_joint_dawns']>0 for r in rr),
        'example_dawns_per_cell':[min(r['trial_joint_dawns'] for r in rr),max(r['trial_joint_dawns'] for r in rr)],
        'example_first_dawn_days_before_Y':[min(r['example_conception_days_before_Y'] for r in rr),max(r['example_conception_days_before_Y'] for r in rr)]}
result={'scope':'192 inherited location/age cells; existence witnesses only; trial window not textual birth age',
 'archive_sha256':hashlib.sha256(raw).hexdigest(),'unchanged_kernels_sha256':{f:hashlib.sha256((P/f).read_bytes()).hexdigest() for f in ['native_model.py','phase_model.py','variable_phase.py','vj.py','dbm.py','chronology.py']},
 'trial_conception_window_days_before_Y':[SY,2*SY],'conditional_elongation_deg':[120,180],
 'summary':summary,'VJ_100_year_days':100*V.Y,'SS_100_year_days':100*SY,
 'vidura_conditional_age_bridge':{'assumptions':['100-year shudra state = lifespan','same endpoint as merger','Y lifespan exactly 108 years','postwar reign exactly 36 years','merger in elapsed year band 15–16 after war'],'Y_age_at_merger_years':[87,88],'Vidura_older_years':[12,13],'VJ_gap_days':[12*V.Y,13*V.Y],'SS_gap_days':[12*SY,13*SY],'status':'sensitivity only; whole literal Appendix 67 closure failed both branches in previous audit'},
 'birth_order':'Karna < Y, Vidura < Y; relative Karna/Vidura order not independently quantified',
 'constraint_conclusion':'Neither branch rejected. Divine identity is not an angular observation.'}
(out/'results.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n')
with (out/'cells.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
log.info('summary %s',summary);print(json.dumps(result,indent=2))
