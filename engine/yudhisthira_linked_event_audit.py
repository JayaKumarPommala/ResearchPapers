"""Re-audit independent Y-related root chronology using the existing archived DBM cells.
No epoch, no adjustment of native constants, no new planetary kernel.
All ambiguous durations and planned-event tithis are explicitly sensitivity hypotheses.
"""
import base64,csv,gzip,hashlib,json,logging
from collections import Counter,defaultdict
from functools import lru_cache
from pathlib import Path
import numpy as np
from location_linked_trajectory import site,HASTINA,dawn_dusk,DBM,V,SY,mono_band,hashes,csvwrite,plain,mod,inside
from grammar_linked_trajectory import ext
P=Path(__file__).resolve().parent
SRC=P/'derived'/'location_linked_trajectory'
OUT=P/'derived'/'yudhisthira_linked_event_audit'
OUT.mkdir(exist_ok=True)
log=logging.getLogger('y_linked');log.setLevel(logging.INFO)
LUN=360/V.E
NAMES=['Aśvinī','Bharaṇī','Kṛttikā','Rohiṇī','Mṛgaśiras','Ārdrā','Punarvasu','Puṣya','Āśleṣā','Maghā','Pūrva Phalgunī','Uttara Phalgunī','Hasta','Citrā','Svātī','Viśākhā','Anurādhā','Jyeṣṭhā','Mūla','Pūrva Āṣāḍhā','Uttara Āṣāḍhā','Śravaṇa','Dhaniṣṭhā','Śatabhiṣaj','Pūrva Bhādrapadā','Uttara Bhādrapadā','Revatī']
def bounds(q,i,j):return list(q.bounds(i,j)[:2])
def meets(q,i,j,lo,hi):
    z=q.copy();z.interval(i,j,lo,hi,False,False);return z.close()==1
def margin(lo,hi,target):return max(lo-target,target-hi,0)
def star(l):return NAMES[int(float(mod(l))//(40/3))]
def _fwin(m,lo,hi):
    for a,b in mono_band(m,m.ph,lo,hi,336,348,Counter()):
        for day in range(int(np.floor(a))-1,int(np.ceil(b))+1):
            ds,ss=dawn_dusk(m,[day,day+1]);l=max(a,float(ss[0]));u=min(b,float(ds[1]))
            if l<u:yield l,u
@lru_cache(maxsize=1024)
def fwin(m,lo,hi):return tuple(_fwin(m,lo,hi))
def fire(q,m,delay):
    # 1.135.4 is an intended date, NOT an attested actual-event tithi.
    # Timing from 1.136.1 is a full-year residence; no precise upper bound.
    # Conditional test of a dark-14 night within one mean lunation after the
    # full-year anniversary (with alternate ten-night offset).
    lo,hi=bounds(q,0,10);hmin=366+delay;hmax=max(SY,366)+delay+LUN
    possible=[];joint=[];v0,v1=bounds(q,6,10)
    for l,u in fwin(m,lo+hmin,hi+hmax):
        z=ext(q);z.interval(10,11,hmin,hmax,False,False);z.interval(0,11,l,u)
        if z.close()!=1:continue
        possible.append(z)
        for a,b,k in V.phases(v0+hmin,v1+hmax,336,348):
            zz=z.copy();zz.interval(6,11,a,b)
            if zz.close()==1:joint.append(zz)
    def proj(xs):
        return [min(bounds(x,10,11)[0] for x in xs),max(bounds(x,10,11)[1] for x in xs)] if xs else None
    return dict(native=bool(possible),joint=bool(joint),native_gap=proj(possible),joint_gap=proj(joint))
def audit_projection(ww):
    # Closed DBM projection is exact under difference constraints. Check all
    # 96 pairs, strictness matrix included; do not merely compare marginals.
    groups=defaultdict(lambda:defaultdict(list))
    for r in ww:
        q=DBM(q=np.array(r['matrix']),o=np.array(r['open']));assert q.close()==1
        inds=[i for i in range(len(q.q)) if i!=1]
        groups[(r['lat'],r['lon'],r['mode'],r['month'])][r['branch']].append((q.q[np.ix_(inds,inds)],q.o[np.ix_(inds,inds)]))
    matches=0;maxerr=0
    for key,s in groups.items():
        assert len(s[2])==len(s[3])
        used=set()
        for a,ao in s[2]:
            opts=[]
            for i,(b,bo) in enumerate(s[3]):
                if i in used or not np.array_equal(ao,bo):continue
                err=float(np.max(np.abs(a-b)))
                if err<1e-10:opts.append((err,i))
            if opts:
                err,i=min(opts);used.add(i);matches+=1;maxerr=max(maxerr,err)
    result=dict(location_mode_month_groups=len(groups),matched_pairs=matches,expected_pairs=96,maximum_matrix_delta_days=maxerr,all_projected_cells_identical=matches==96 and maxerr==0)
    assert result['all_projected_cells_identical'],result
    return result
def main():
    log.addHandler(logging.FileHandler(OUT/'audit.log',mode='w',encoding='utf8'));h=hashes()
    raw=SRC/'witnesses.json'
    b=raw.read_bytes() if raw.exists() else gzip.decompress(base64.b64decode(''.join(p.read_text() for p in sorted(SRC.glob('witnesses.json.gz.b64.part*')))))
    assert hashlib.sha256(b).hexdigest()==json.loads((SRC/'archive_manifest.json').read_text())['uncompressed_sha256']
    ww=[x for x in json.loads(b) if x['tag']=='fixed48_local_day_native_varana'];assert len(ww)==192
    projection=audit_projection(ww);log.info('closed DBM projection without Y: %s',projection)
    ht=site(HASTINA);rows=[];fcache={}
    for r in ww:
        q=DBM(q=np.array(r['matrix']),o=np.array(r['open']));assert q.close()==1 and len(q.q)==11
        s=site((r['lat'],r['lon']));x=q.witness();assert x is not None
        y,hb=x[1],x[4];assert abs(float(s.loc(y)[0])-12)<1e-6
        # Site-local day at Hastinapura containing Bheema's noon birth (different
        # geographic proxy). Same ahani gives a window, not identical instants.
        hd=int(np.floor(hb));dawn,dusk=dawn_dusk(ht,[hd-1,hd,hd+1,hd+2]);j=next(i for i in range(3) if dawn[i]<=hb<dawn[i+1]);D=(float(dawn[j]),float(dawn[j+1]))
        dl=(float(dawn[j]),float(dusk[j]));assert dl[0]<=hb<dl[1]
        gy=[D[0]-y,D[1]-y];gy_daylight=[dl[0]-y,dl[1]-y]
        # Literal repeat of the two-year holding period, with news/handling
        # allowed any nonnegative lag, demands at least two years from Y to D.
        lo_year=min(SY,366,12*LUN);two_year_shortfall=2*lo_year-gy[1]
        # One-year variant is only a hypothetical minimum, not the stated CE
        # duration in 1.107.22; no minimum gestation is manufactured.
        y_h=bounds(q,1,4);h_a=bounds(q,4,5);r_y=bounds(q,1,7);rv=bounds(q,7,10);yv=bounds(q,1,10)
        f=float(s.phase_event(y,180));pf=float(s.phase_event(y,168));vf=x[6]+(np.floor(V.E*(y-x[6])/360)*360+180)/V.E
        nfm=float(s.lum(f,'Moon'));vfm=float(V.lon(vf-x[6],V.M))
        row=dict(lat=r['lat'],lon=r['lon'],branch=r['branch'],mode=r['mode'],month=r['month'],
                 Y_H_gap=y_h,H_A_gap=h_a,Y_D_same_sunrise_day_gap=gy,Y_D_same_daylight_gap=gy_daylight,
                 Y_D_two_year_shortfall_min=two_year_shortfall,Y_D_two_year_repeat_necessary=gy[1]>=2*lo_year,
                 Y_D_one_year_minimum_hypothesis=gy[1]>=lo_year,
                 Y_H_exact_VJ_year=meets(q,1,4,366,366),Y_H_exact_SS_year=meets(q,1,4,SY,SY),
                 Y_H_exact_12_lunations=meets(q,1,4,12*LUN,12*LUN),Y_H_exact_13_lunations=meets(q,1,4,13*LUN,13*LUN),
                 H_A_min_one_vow_year=h_a[1]>=366, H_A_after_vow_gap=[h_a[0]-max(SY,366),h_a[1]-min(SY,366)],
                 arrival_age_days=r_y,reception_to_varana=rv,Y_to_varana=yv,
                 exact_13yr_VJ_reception_to_varana=meets(q,7,10,13*366,13*366),
                 exact_13yr_SS_reception_to_varana=meets(q,7,10,13*SY,13*SY),
                 Y_native_sun=float(s.lum(y,'Sun')),Y_native_moon=float(s.lum(y,'Moon')),Y_native_phase=float(s.ph(y)),
                 days_until_Purnima_tithi=pf-y,days_until_full_moon=f-y,
                 Moon_at_next_full_moon=nfm,full_moon_mansion=star(nfm),VJ_full_moon_mansion_witness=star(vfm),
                 VJ_Moon_at_full_moon_witness=vfm)
        # Exact stated-duration closure sensitivity, not a hard historical
        # lifespan. Treat 108 as a completed-age band; half-year periods are
        # converted as 6 lunations for the most favorable lower bound.
        # Remaining after departure: 1y residence + 1,5,23,13,36 years =
        # 79 years; 6m+6m+6m = 18 lunations sequential, 12 if two overlap.
        # Omitting residence entirely -> 78 years for sensitivity.
        for key,ys,ls in [('sequential',79,18),('overlap_six_months',79,12),('omit_residence_overlap',78,12)]:
            min_after=ys*min(SY,366)+ls*LUN;max_after=ys*max(SY,366)+ls*LUN
            death=[yv[0]+min_after,yv[1]+max_after]
            # Permit either SS or VJ civil year in broad completed-108 band.
            max108=109*max(SY,366)
            row[key+'_lifetime_days']=death
            row[key+'_108_completed_possible']=death[0]<max108 and death[1]>=108*min(SY,366)
            row[key+'_minimum_overrun_days']=max(0,death[0]-max108)
            # CE 16.1.1 uses the 36th year, not precisely 36 elapsed.
            # Separate 35..36 interval instead of the Appendix's 36 years.
            ordlo=death[0]-min(SY,366)
            row[key+'_36th_ordinal_lifetime_days']=[ordlo,death[1]]
            row[key+'_36th_ordinal_108_completed_possible']=ordlo<max108 and death[1]>=108*min(SY,366)
            row[key+'_36th_ordinal_minimum_overrun_days']=max(0,ordlo-max108)
        row['Y_to_K_gap']=bounds(q,1,3)
        # Logical comparison only: if Y dies during age 108 and K departs
        # before him, K's terrestrial duration must be shorter by Y-to-K gap.
        # No 125-year lifespan used in solving.
        row['K_max_days_if_Y_dies_age108']=109*max(SY,366)-row['Y_to_K_gap'][0]
        # Conditional subsequent planned dark-fourteenth tests (site proxy
        # Hastinapura is explicitly not asserted as ancient Varanavata).
        for delay in (0,10):
            key=(r['branch'],r['mode'],r['month'],delay,*bounds(q,0,10),*bounds(q,6,10))
            # All calculations operate on full DBMs: do not reuse feasibility
            # from different correlated matrices. Reuse only exact matrix.
            key+=(q.q.tobytes(),q.o.tobytes())
            if key not in fcache:fcache[key]=fire(q,ht,delay)
            for k,v in fcache[key].items():row[f'planned_dark14_offset{delay}_{k}']=v
        rows.append(row)
    csvwrite(OUT/'cells.csv',rows)
    summary=[]
    for br in (2,3):
        cells=[r for r in rows if r['branch']==br]
        agg=dict(branch=br,cells=len(cells),sites=len({(r['lat'],r['lon']) for r in cells}))
        for k in cells[0]:
            vals=[r[k] for r in cells]
            if isinstance(vals[0],bool) or isinstance(vals[0],np.bool_):agg[k+'_passes']=int(sum(vals))
            elif isinstance(vals[0],list) and len(vals[0])==2 and all(v is not None for v in vals):agg[k+'_envelope']=[min(v[0] for v in vals),max(v[1] for v in vals)]
            elif isinstance(vals[0],(float,np.floating)):agg[k+'_range']=[min(vals),max(vals)]
            elif k in ('full_moon_mansion','VJ_full_moon_mansion_witness'):agg[k]=sorted(set(vals))
        summary.append(agg);log.info('branch=%s cells=%s Y-H=%s Y-D=%s two-year shortfall=%s fire native=%s joint=%s lifetime min overrun=%s',br,len(cells),agg['Y_H_gap_envelope'],agg['Y_D_same_sunrise_day_gap_envelope'],agg['Y_D_two_year_shortfall_min_range'],agg['planned_dark14_offset0_native_passes'],agg['planned_dark14_offset0_joint_passes'],agg['overlap_six_months_minimum_overrun_days_range'])
    assert h==hashes()
    result=dict(scope='192 retained correlated location-linked witnesses; no global rescan; proposed timing interpretations separately tested',native_year=SY,VJ_year=366,VJ_lunation=LUN,summary=summary,projection_without_Y=projection,unchanged_hashes=h)
    (OUT/'results.json').write_text(json.dumps(plain(result),indent=2,ensure_ascii=False)+'\n',encoding='utf8')
    print(json.dumps(plain(summary),indent=2,ensure_ascii=False))
if __name__=='__main__':main()
