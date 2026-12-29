"""Y/V age discrimination on retained native-SS/VJ cells.
No modified constants, dates, ephemerides, or commentary-derived constraints.
Calendar boundary counts use correlated DBMs, not independent interval endpoints.
"""
import itertools, hashlib, json, math, logging
from pathlib import Path
import numpy as np
from yudhisthira_month_age_audit import SRC, DBM, V, SY, site, hashes, csvwrite, plain, clip, bounds, audit_projection, LUN
from location_linked_trajectory import RATE, wrap
OUT=Path(__file__).resolve().parent/'derived'/'yudhisthira_varanavata_age_audit'
OUT.mkdir(exist_ok=True)
LOG=logging.getLogger('varanavata_age');LOG.setLevel(logging.INFO)
ER=RATE['Moon']-RATE['Sun']; SLUN=360/ER
def split_bins(q,unit):
    """Exact feasible joint calendar bins for three events."""
    axes=[range(math.floor(q.bounds(6,i)[0]/unit),math.floor(q.bounds(6,i)[1]/unit)+1) for i in (1,7,10)]
    out=set()
    for ks in itertools.product(*axes):
        z=q.copy()
        for i,k in zip((1,7,10),ks):z.interval(6,i,k*unit,(k+1)*unit)
        if z.close()==1:out.add((ks[2]-ks[0],ks[2]-ks[1],ks[1]-ks[0]))
    assert out
    return sorted(out)
def turn(m,y,v):
    # True phase unwrapping anchored to the native mean phase. The small
    # bounded correction does not carry an extra 360-degree cycle.
    def corr(t):return float(wrap(m.ph(t)-m.mean(t,'Moon')+m.mean(t,'Sun')))
    return (v-y)*ER+corr(v)-corr(y)
def envelope(vals):return [min(vals),max(vals)]
def main():
    LOG.addHandler(logging.FileHandler(OUT/'audit.log',mode='w',encoding='utf8'))
    kh=hashes()
    raw=(SRC/'witnesses.json').read_bytes()
    assert hashlib.sha256(raw).hexdigest()==json.loads((SRC/'archive_manifest.json').read_text())['uncompressed_sha256']
    ww=[r for r in json.loads(raw) if r['tag']=='fixed48_local_day_native_varana'];assert len(ww)==192
    projection=audit_projection(ww)
    rows=[];maxunwrap=0
    for r in ww:
        q=DBM(q=r['matrix'],o=r['open']);assert q.close()==1
        m=site((r['lat'],r['lon']))
        y0,y1=bounds(q,0,1);assert y1-y0<1e-7;y=(y0+y1)/2
        rv=bounds(q,7,10);age=bounds(q,1,10);v=bounds(q,0,10)
        turns=[turn(m,y,x) for x in v]
        for x,z in zip(v,turns):
            # Independent dense native phase-path unwrapping (<= 2 days).
            sample=np.linspace(y,x,math.ceil((x-y)/2)+1)
            p=np.rad2deg(np.unwrap(np.deg2rad(m.ph(sample))))
            maxunwrap=max(maxunwrap,abs((p[-1]-p[0])-z))
        assert maxunwrap<1e-6
        row={'branch':r['branch'],'lat':r['lat'],'lon':r['lon'],'mode':r['mode'],'month':r['month'],
             'Y_age_at_V_days':age,'R_to_V_days':rv,
             'VJ_year_boundary_counts_YV_RV_YR':split_bins(q,366),
             'VJ_lunation_boundary_counts_YV_RV_YR':split_bins(q,LUN),
             'VJ_elapsed_tithis':[d*V.E/12 for d in age],
             'SS_elapsed_tithis':[d/12 for d in turns],
             'SS_completed_true_phase_cycles':[int(d//360) for d in turns],
             'SS_newmoon_crossings':[int((float(m.ph(y))+d)//360) for d in turns]}
        for label,yr,lun in [('VJ',366,LUN),('SS',SY,SLUN)]:
            row[label+'_completed_years']=[math.floor(x/yr) for x in age]
            row[label+'_elapsed_lunations']=[x/lun for x in age]
            row[label+'_remaining_days_after_30_years']=[x-30*yr for x in age]
            for months in (0,6):
                dur=13*yr+months*lun
                key=f'{label}_RtoV_13y_{months}m'
                row[key+'_exact']=clip(q,7,10,dur,dur)
                row[key+'_completed_band']=clip(q,7,10,dur,dur+yr,True)
                # If co-residence begins after public reception, exact duration
                # implies this derived unmeasured lag; not a new textual datum.
                row[key+'_required_delayed_start_days']=[x-dur for x in rv]
            # 42 years before war +36 years rule, or +1 separate lac house year.
            # Six-month terms: 3 independent half-years; 2 if one overlaps.
            # 1 is deliberately extreme sensitivity only.
            for years,months,ordinal in itertools.product((78,79),(6,12,18),(False,True)):
                residual_low=(years-int(ordinal))*yr+months*lun
                residual_high=years*yr+months*lun
                # Required Y age at V, eliminating independent later duration.
                key=f'{label}_life_{years}y_{months}m_'+('ordinal36' if ordinal else 'exact36')
                for age_mode,al,ah in [('exact108',108,108),('completed108',108,109),('running108',107,108)]:
                    l=al*yr-residual_high;h=ah*yr-residual_low
                    row[key+'_'+age_mode]=clip(q,1,10,l,h,ah!=al)
                row[key+'_min_overrun_108_days']=age[0]+residual_low-108*yr
        rows.append(row)
    csvwrite(OUT/'cells.csv',rows)
    results={}
    for branch in (2,3):
        a=[r for r in rows if r['branch']==branch]
        s={'cells':len(a)}
        for k,v in a[0].items():
            if isinstance(v,bool):s[k]=sum(r[k] for r in a)
            elif k.endswith('counts_YV_RV_YR'):s[k]=sorted({tuple(x) for r in a for x in r[k]})
            elif isinstance(v,list) and len(v)==2:s[k]=[min(r[k][0] for r in a),max(r[k][1] for r in a)]
            elif k.endswith('overrun_108_days'):s[k]=min(r[k] for r in a)
        results[branch]=s
        LOG.info('branch %s %s',branch,s)
    # Check all boolean age/calendar gates for selective branch effects.
    keys=[k for k,v in rows[0].items() if isinstance(v,bool)]
    selective={k:[results[b][k] for b in (2,3)] for k in keys if bool(results[2][k])!=bool(results[3][k])}
    assert hashes()==kh
    out={'scope':'192 retained cells, 96 per branch; not global new scan','projection':projection,'branches':results,'age_gate_count':len(keys),'selective_gates':selective,'max_phase_unwrap_error_deg':maxunwrap,'native_kernel_hashes':kh,'SS_mean_lunation_days':SLUN,'VJ_lunation_days':LUN,'no_epoch':True}
    (OUT/'results.json').write_text(json.dumps(plain(out),ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    print(json.dumps(plain(out),ensure_ascii=False,indent=2))
if __name__=='__main__':main()
