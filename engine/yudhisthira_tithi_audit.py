"""Textual tithi variants tested in the existing frozen native/VJ solver.
No planetary constant/epoch/calibration changes; both models remain separate.
"""
import json,logging,gzip,base64,hashlib
from collections import Counter,defaultdict
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
from location_linked_trajectory import (site,SitePhase,MATHURA,VRAJA,HASTINA,dawn_dusk,
    make_base,local_day_death,reception,label,hashes,EPS,DBM,inside,wrap,mod,exactA,sister,later_varanavata,V,csvwrite,plain)
P=Path(__file__).resolve().parent; OLD=P/'derived'/'location_linked_trajectory';OUT=P/'derived'/'yudhisthira_tithi_audit';OUT.mkdir(exist_ok=True)
LOG=logging.getLogger('yudhisthira');LOG.setLevel(logging.INFO)
PURNAS=(5,10,15,20,25,30)
RANGE={'Purna_class':PURNAS,'full_moon_tithi':(15,), 'shukla_panchami':(5,), 'bright':tuple(range(1,16)), 'non_rikta':tuple(n for n in range(1,31) if n%5!=4)}
def tithi(e):return int(np.floor(float(mod(e))/12))+1
def pada(m):return int(np.floor((float(mod(m))%(40/3))/(10/3)+1e-10))+1
def phase_names(l,u):
    # E inclusive envelope; enumerate all numbers, accounting for wrap.
    if u<l:raise ValueError('phase envelope reversed')
    return sorted({n%30+1 for n in range(int(np.floor(l/12)),int(np.floor(u/12))+1)})
def vj_bounds(q):
    a,b,*_=q.bounds(6,1);return float(a*V.E),float(b*V.E)
def vj_gate(q,ns):
    a,b,*_=q.bounds(6,1);out=[]
    for n in ns:
        for l,u,_ in V.phases(a-1e-8,b+1e-8,12*(n-1),12*n):
            z=q.copy();z.interval(6,1,l,u)
            if z.close()==1:out.append(z)
    return out

def ybounds(m,q):
    x=q.witness();assert x is not None;t=x[1];assert abs(float(m.loc(t)[0])-12)<1e-6
    yl,yh,*_=q.bounds(0,1);assert abs(yh-yl)<1e-8
    wlo,whi=vj_bounds(q);e=float(m.ph(t));v=float(mod(V.E*(t-x[6])))
    d,s=dawn_dusk(m,[np.floor(t)]);d=float(d[0]);s=float(s[0]);lo=d+7*(s-d)/15;hi=d+8*(s-d)/15
    assert lo<t<hi
    E=np.array([float(m.ph(lo)),float(m.ph(hi))]);E[0]=e+float(wrap(E[0]-e));E[1]=e+float(wrap(E[1]-e));assert E[0]<=e<=E[1]
    moons=[float(m.lum(y,'Moon')) for y in (lo,t,hi)];vm=V.lon(t-x[6],V.M)
    # Necessary widened eighth-muhurta range: VJ origin held anywhere from
    # the prior cell, not proof of a full re-solve at different Y time.
    ve=[wlo+(lo-t)*V.E,whi+(hi-t)*V.E]
    return dict(native_phase=e,native_tithi=tithi(e),native_moon=float(m.lum(t,'Moon')),native_pada=pada(m.lum(t,'Moon')),
        native_sun=float(m.lum(t,'Sun')),VJ_phase_witness=v,VJ_noon_phase_range=[float(mod(wlo)),float(mod(whi))],VJ_noon_tithis=phase_names(wlo,whi),VJ_moon_witness=float(vm),VJ_pada_witness=pada(vm),
        native_eighth_muhurta_phase_range=E.tolist(),native_eighth_muhurta_tithis=phase_names(*E),native_eighth_muhurta_moon_range=[min(moons),max(moons)],VJ_eighth_muhurta_tithis=phase_names(*ve),
        native_eighth_muhurta_hours=[float(m.loc(lo)[0]),float(m.loc(hi)[0])],native_eighth_muhurta_day_bounds=[lo,hi])
def main():
    LOG.addHandler(logging.FileHandler(OUT/'audit.log',mode='w'));h=hashes()
    raw=OLD/'witnesses.json';b=raw.read_bytes() if raw.exists() else gzip.decompress(base64.b64decode(''.join(x.read_text() for x in sorted(OLD.glob('witnesses.json.gz.b64.part*')))))
    assert hashlib.sha256(b).hexdigest()==json.loads((OLD/'archive_manifest.json').read_text())['uncompressed_sha256']
    w=json.loads(b);w=[r for r in w if r['tag']=='fixed48_local_day_native_varana'];assert len(w)==192
    rows=[];count=Counter()
    for r in w:
        q=DBM(q=np.array(r['matrix']),o=np.array(r['open']));assert q.close()==1;m=site((r['lat'],r['lon']));yp=ybounds(m,q);assert label(q,m)==r['branch']
        out={k:r[k] for k in ('lat','lon','branch','mode','month','relative_days')};out.update(yp)
        for name,ns in RANGE.items():
            n=yp['native_tithi'] in ns;v=bool(vj_gate(q,ns));env=bool(set(yp['native_eighth_muhurta_tithis'])&set(ns));v_env=bool(set(yp['VJ_eighth_muhurta_tithis'])&set(ns))
            out.update({name+'_native':n,name+'_VJ':v,name+'_joint':n and v,name+'_native_eighth_envelope':env,name+'_VJ_eighth_envelope':v_env});count[(r['branch'],name,'native')]+=n;count[(r['branch'],name,'VJ')]+=v;count[(r['branch'],name,'joint')]+=n and v;count[(r['branch'],name,'eighth_envelope_native')]+=env
        rows.append(out)
    csvwrite(OUT/'location_cells.csv',rows)
    summary=[]
    for br in (2,3):
        r=[a for a in rows if a['branch']==br];d=dict(branch=br,cells=len(r),sites=len({(a['lat'],a['lon']) for a in r}),native_tithis=sorted({a['native_tithi'] for a in r}),native_padas=sorted({a['native_pada'] for a in r}),VJ_tithis=sorted(set().union(*(set(a['VJ_noon_tithis']) for a in r))),VJ_padas_witness=sorted({a['VJ_pada_witness'] for a in r}),
        native_E_range=[min(a['native_phase'] for a in r),max(a['native_phase'] for a in r)],native_moon_range=[min(a['native_moon'] for a in r),max(a['native_moon'] for a in r)],native_eighth_E_range=[min(a['native_eighth_muhurta_phase_range'][0] for a in r),max(a['native_eighth_muhurta_phase_range'][1] for a in r)],native_eighth_tithis=sorted(set().union(*(set(a['native_eighth_muhurta_tithis']) for a in r))),VJ_eighth_tithis=sorted(set().union(*(set(a['VJ_eighth_muhurta_tithis']) for a in r))),
        tests={name:{k:count[(br,name,k)] for k in ('native','VJ','joint','eighth_envelope_native')} for name in RANGE});summary.append(d);LOG.info('branch=%d cells=%d native=%s VJ=%s Purna=%s',br,len(r),d['native_tithis'],d['VJ_tithis'],d['tests']['Purna_class'])
    # Reopen the eleven previous IDs at the same illustrative 31N/80E P site.
    # No historical years; not a new global phase search or location grid.
    prior=json.loads((P/'derived'/'appendix_exaltation_audit'/'results.json').read_text());fams=[r for r in prior['families'] if r['conditional_combos']];assert len(fams)==11
    scan=[]
    for f in fams:
        slow,sign,anchor=map(int,f['seed'].split(':'));combo=f['conditional_combos'][0]
        def S(c):return SitePhase('table',sign,anchor,slow,float(np.degrees(EPS)),*c)
        m=S(MATHURA);b=S(VRAJA);p=S((31,80));ht=S(HASTINA);mid=float(m.solar_event(0));k=brentq(lambda x:float(m.hclock(x,'limb')),mid-48/1440,mid+48/1440,xtol=2e-11,rtol=9e-16)
        ss9=float(m.phase_event(k,276));ss10=float(m.phase_event(k,288));ds,ss=dawn_dusk(m,[-1,0]);dv,sv=dawn_dusk(b,[-1,0]);dawn=min(ds[1],dv[1]);mu=min(ds[1]-ss[0],dv[1]-sv[0])/15
        st=Counter();base=make_base(m,b,p,k,combo,st,.25);n=Counter();sets=defaultdict(set);records=[]
        for typ,pak,mode,qki,q in base:
            y=float(q.witness()[1]);t=tithi(m.ph(y));n['base']+=1;sets['base'].add(t)
            native=t in PURNAS;mean=bool(vj_gate(q,PURNAS));n['base_purna_native']+=native;n['base_purna_VJ']+=mean;n['base_purna_joint']+=native and mean
            night=sister(m,q,k,qki,ss9,ss10,dawn)
            if night is None:continue
            n['same_night']+=1;sets['same_night'].add(t);n['same_night_purna_native']+=native;n['same_night_purna_joint']+=native and bool(vj_gate(night,PURNAS))
            for a in exactA(m,night,st):
                n['night_exactA']+=1;n['night_exactA_purna_native']+=native;n['night_exactA_purna_joint']+=native and bool(vj_gate(a,PURNAS))
                if native:
                    for z in local_day_death(m,p,ht,a,'native'):
                        for ar in reception(ht,z,'fixed48'):
                            n['night_exactA_purna_native_late']+=1
                            for tag,v in later_varanavata(m,ar,typ,(13*366,14*(1577917828/4320000)),'native',st):
                                n['night_exactA_purna_native_late_varana']+=tag=='bright'
            el=sister(m,q,k,qki,ss9,ss10,dawn,mu)
            if el is None:continue
            n['elapsed_mu']+=1;sets['elapsed_mu'].add(t);n['elapsed_purna_native']+=native;n['elapsed_purna_joint']+=native and bool(vj_gate(el,PURNAS))
            for a in exactA(m,el,st):
                n['elapsed_exactA']+=1;n['elapsed_exactA_purna_native']+=native;n['elapsed_exactA_purna_joint']+=native and bool(vj_gate(a,PURNAS));records.append(dict(Y_noon=y,Y_tithi=t,VJ_tithis=phase_names(*vj_bounds(a))))
        names=('base','base_purna_native','base_purna_VJ','base_purna_joint','same_night','same_night_purna_native','same_night_purna_joint','night_exactA','night_exactA_purna_native','night_exactA_purna_joint','night_exactA_purna_native_late','night_exactA_purna_native_late_varana','elapsed_mu','elapsed_purna_native','elapsed_purna_joint','elapsed_exactA','elapsed_exactA_purna_native','elapsed_exactA_purna_joint')
        r=dict(family=f['family'],seed=f['seed'],combo=combo,**{k:n[k] for k in names},base_tithis=sorted(sets['base']),same_night_tithis=sorted(sets['same_night']),elapsed_tithis=sorted(sets['elapsed_mu']),exactA_birth_tithis=records);scan.append(r);LOG.info('family=%s base=%s Purna=%s night=%s Purna=%s elapsed=%s Purna=%s',r['family'],r['base'],r['base_purna_native'],r['same_night'],r['same_night_purna_native'],r['elapsed_mu'],r['elapsed_purna_native'])
    assert h==hashes()
    csvwrite(OUT/'reopened_family_scan.csv',[{k:v for k,v in r.items() if k!='exactA_birth_tithis'} for r in scan]);(OUT/'results.json').write_text(json.dumps(plain(dict(scope='all 192 prior location-linked late/Varanavata cells; 11 retained IDs replayed at 31N 80E; variant tests only, no global search',location_summary=summary,reopened=scan,kernel_hashes_before_after=h)),indent=2));print(json.dumps(plain(summary),indent=2))
if __name__=='__main__':main()
