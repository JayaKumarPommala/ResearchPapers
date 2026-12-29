"""Exhaust all 17 retained nominal-year phase IDs, not all possible SS phases.
Read-only native solver; no calendrical years, no calibration or new constants.
Run from engine/: python appendix_exaltation_audit.py
"""
import collections, csv, gzip, hashlib, json, logging
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
from chronology import VW, V, FreePhase, inside, mod, wrap, SY
from native_model import EPS, COMBOS, ROOT_DEG_TOL
from audit_scan import roots_for_boundary, stats_init, csvwrite, plain, P_SPEED_GUARD

P=Path(__file__).parent
OUT=P/'derived'/'appendix_exaltation_audit'
OUT.mkdir(parents=True,exist_ok=True)
logging.basicConfig(level=logging.INFO,format='%(asctime)s %(message)s',handlers=[logging.StreamHandler(),logging.FileHandler(OUT/'audit.log',mode='w')])
LOG=logging.getLogger('appendix_exaltation')
CLASSICAL={'Sun':(0,30),'Moon':(30,60),'Mars':(270,300),'Mercury':(150,180),'Jupiter':(90,120),'Venus':(330,360),'Saturn':(180,210)}
NODES={'Rahu':(30,60),'Ketu':(210,240)}
EX={**CLASSICAL,**NODES}
COMBO_PLANETS={k:tuple(('Mars','Mercury','Jupiter','Saturn')[i] for i in v) for k,v in COMBOS.items()}
DELTA={'synodic':F(5490,62),'civil':F(90),'solar':F(183,2)}
MONTHS=('amanta','purnimanta','solar_proxy')

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def label(seed):return ':'.join(map(str,seed))
def exact_gate():
    # Both endpoint phase intervals are half-open. Difference is open (192,216).
    return [{'convention':k,'days_fraction':str(t),'days':float(t),
             'Lagadha_elongation_advance_deg':float((t*F(744,61))%360),
             'elongation_fraction':str((t*F(744,61))%360),
             'Lagadha_lunar_nakshatra_advance':float((t*F(603,610))%27),
             'required_delta_min_exclusive_deg':192,'required_delta_max_exclusive_deg':216,
             'B_K_phase_pass':192<(t*F(744,61))%360<216} for k,t in DELTA.items()]

def calendar_count_gate():
    """Exact duration vs elapsed calendar labels (2 if inclusive, 3 otherwise);
    use every one of the 62 lunations in the inherited VJ cycle and crossing
    windows, not an absolute year. Solar proxy is distinct from named months.
    """
    out=[]
    for typ,(bw,kw) in enumerate(VW):
        for name,dt in DELTA.items():
            hit_star=hit_full=0
            for a,b,ki in kw:
                if a>=1830:continue
                a,b=a+float(dt),min(b,1830)+float(dt)
                hit_star+=sum(1 for _ in V.starwins(a,b,133+1/3,160))
                hit_full+=sum(1 for _ in V.arwins(a,b,typ))
            out.append(dict(month_scheme=MONTHS[typ],test='exact_duration_K_to_A',count_convention=name,
                 BK_same_named_month_pairs=None,KA_Phalguni_intervals=hit_star,KA_Phalguni_Phalguna_intervals=hit_full))
        for n in (2,3):
            bk=ka=0
            for l,h,bi in bw:
                for a,b,ki in kw:
                    if typ==2:
                        bidx=int(np.floor((V.S0+V.S*(l+h)/2)/30));kidx=int(np.floor((V.S0+V.S*(a+b)/2)/30))
                    else:bidx=bi;kidx=ki+(typ==1)
                    if kidx-bidx==n:bk+=1
            for a,b,ki in kw:
                if a>=1830:continue
                b=min(b,1830)
                if typ==2:
                    i=int(np.floor((V.S0+V.S*(a+b)/2)/30))+n
                    l=(i*30-V.S0)/V.S;h=((i+1)*30-V.S0)/V.S
                else:
                    j=ki+(typ==1)+n
                    l=(360*j-(180 if typ==1 else 0))/V.E;h=l+360/V.E
                ka+=sum(1 for _ in V.arwins(l,h,typ))
            out.append(dict(month_scheme=MONTHS[typ],test='named_month_index_shift',
                 count_convention='inclusive_three_labels' if n==2 else 'elapsed_three_labels',
                 BK_same_named_month_pairs=bk,KA_Phalguni_intervals=None,KA_Phalguni_Phalguna_intervals=ka))
    assert all(r['KA_Phalguni_Phalguna_intervals']==0 and r['BK_same_named_month_pairs'] in (0,None) for r in out)
    return out

def flags(m,t):
    a={g:float(m.graha(t,g)) for g in EX}
    x=[g for g,(lo,hi) in EX.items() if inside(a[g],lo,hi)]
    c=[k for k,gs in COMBO_PLANETS.items() if set(gs+('Rahu','Ketu'))==set(x)]
    return a,x,c

def possible_windows(k,blo,bhi,typ,svati=True):
    """Project the two exact VJ tithi/month/mansion windows onto the B time.
    Bounds open when coming from a difference of half-open phase windows.
    """
    out=[]
    for b0,b1,bi in VW[typ][0]:
        bs=list(V.starwins(b0,b1,186+2/3,200)) if svati else [(b0,b1)]
        for bl,bh in bs:
            for k0,k1,ki in VW[typ][1]:
                lo=max(blo,k-k1+bl);hi=min(bhi,k-k0+bh)
                if lo<hi:out.append((lo,hi,bl,bh,k0,k1,bi,ki))
    return out

def root_partition(m,k,bday,lo,hi,step):
    # Reuse native boundary solver. Split every natal predicate and projected
    # VJ interval edge; the remaining two nodes are antipodal by construction.
    g=np.linspace(lo,hi,max(2,int(np.ceil((hi-lo)*1440/step))+1))
    st=m.state(g)
    keys={'phase':(60,72),'lagna':(180,210),'svati':(186+2/3,200),
          'solar_month':(120,150)}
    st['Venus']=m.graha(g,'Venus')
    cuts=[lo,hi];stats=stats_init()
    for key,edges in keys.items():
        for e in edges:cuts+=roots_for_boundary(m,key,e,g,np.asarray(st[key]),stats)
    for body,edges in EX.items():
        if body=='Ketu':continue
        key={'Sun':'solar_month','Moon':'svati','Rahu':'node'}.get(body,body)
        for e in edges:cuts+=roots_for_boundary(m,key,e,g,np.asarray(st[key]),stats)
    p={typ:possible_windows(k,lo,hi,typ,True) for typ in m.months(k)}
    for arr in p.values():
        for l,h,*_ in arr:cuts.extend([l,h])
    clean=[]
    for t in sorted(cuts):
        if not clean or t-clean[-1]>1e-9:clean.append(t)
    result=[]
    # All open cells plus singleton boundaries (reported separately).
    atoms=[(a,b,(a+b)/2,False) for a,b in zip(clean,clean[1:])]+[(a,a,a,True) for a in clean]
    for a,b,t,point in atoms:
        st1=m.state(t)
        if not (inside(st1['phase'],60,72) and inside(st1['lagna'],180,210) and inside(st1['moon'],186+2/3,200)):continue
        months=[typ for typ in m.months(t) if typ in p and any(l<t<h for l,h,*_ in p[typ])]
        if not months:continue
        pos,x,c=flags(m,t)
        result.append(dict(B_day=bday,B_lo=a,B_hi=b,point=point,B_mid=t,
            hours_lo=float(m.loc(a)[0]),hours_hi=float(m.loc(b)[0]),months=[MONTHS[i] for i in months],
            B_K_min_days=k-b,B_K_max_days=k-a,
            B_phase_deg=float(st1['phase']),B_moon_deg=float(st1['moon']),B_lagna_deg=float(st1['lagna']),
            classical_count=sum(z in CLASSICAL for z in x),navagraha_count=len(x),exalted=x,combos=c,positions=pos))
    return result,stats

def replay(m,rs,k):
    t=np.array([r['local'] for r in rs]);v=t-np.array([r['VJ_origin'] for r in rs])[:,None]
    st=m.state(t)
    calc={g:m.graha(t,g) for g in EX}
    err=max(float(np.max(abs(wrap(calc[g]-np.array([r['grahas'][g] for r in rs]))))) for g in EX)
    vm=V.lon(v,V.M);vs=V.lon(v,V.S);ve=mod(vm-vs)
    veerr=max(float(np.max(abs(wrap(vm-np.array([r['VJ']['Moon'] for r in rs]))))),float(np.max(abs(wrap(ve-np.array([r['VJ']['elong'] for r in rs]))))))
    p=np.array([r['paksha'] for r in rs]);phase_lo=np.where(p==0,144,324)
    ages=np.array([r['arrival_ages'] for r in rs])*366
    target=np.array([[16,15,14] if r['mode']=='completed' else [15,14,13] for r in rs])
    agepass=np.all((ages>=target*366-1e-7)&(ages<(target+1)*SY+1e-7),axis=1)
    # Same VJ origin and same actual arrival instant for Y, H, A.
    arrivals=t[:,[0,3,4]]+ages
    agepass &= np.max(np.abs(arrivals-arrivals[:,[0]]),axis=1)<1e-7
    tests=(agepass&np.all(np.diff(t,axis=1)>0,axis=1)&(abs(t[:,2]-k)<1e-8)
           &inside(st['moon'][:,0],226+2/3,240)&inside(st['moon'][:,1],186+2/3,200)
           &inside(st['phase'][:,1],60,72)&inside(st['lagna'][:,1],180,210)
           &inside(st['moon'][:,2],40,53+1/3)&inside(st['phase'][:,2],264,276)
           &inside(st['yoga'][:,2],173+1/3,186+2/3)&inside(st['lagna'][:,2],30,60)
           &inside(st['moon'][:,3],120,133+1/3)&inside(st['phase'][:,3],phase_lo,phase_lo+12)
           &inside(st['Jupiter'][:,3],120,150)&inside(st['moon'][:,4],133+1/3,160)
           &inside(vm[:,1],186+2/3,200)&inside(ve[:,1],60,72)&inside(ve[:,2],264,276)
           &inside(vm[:,2],40,53+1/3)&inside(vm[:,0],226+2/3,240)
           &inside(vm[:,3],120,133+1/3)&inside(ve[:,3],phase_lo,phase_lo+12)
           &inside(vm[:,4],133+1/3,160)&(abs(st['hours'][:,0]-12)<1e-6)
           &(abs(st['hours'][:,3]-12)<1e-6)&(abs(st['hours'][:,1]-12)<=st['daylight'][:,1]/10+1e-6)
           &(abs(st['hours'][:,4]-12)<=st['daylight'][:,4]/2+1e-6)
           &((-1-np.floor(t[:,1]).astype(int))%7==0))
    if not np.all(tests) or err>1e-7 or veerr>1e-7:raise AssertionError((err,veerr,int((~tests).sum())))
    c=collections.Counter();max7=max9=0; five=0
    for i in range(len(rs)):
        x=[g for g,(l,h) in EX.items() if inside(calc[g][i,1],l,h)]
        c[','.join(x)]+=1
        max7=max(max7,sum(g in CLASSICAL for g in x));max9=max(max9,len(x))
        five+=len(x)==5
    return dict(witness_count=len(rs),replay_failures=0,max_graha_residual_deg=err,max_VJ_residual_deg=veerr,
        witness_max_classical=max7,witness_max_NAV=max9,witness_exact5_count=five,witness_exaltation_patterns=dict(c),
        BK_witness_days=[float(np.min(t[:,2]-t[:,1])),float(np.max(t[:,2]-t[:,1]))],
        KA_witness_days=[float(np.min(t[:,4]-t[:,2])),float(np.max(t[:,4]-t[:,2]))])

def main():
    files=['native_model.py','phase_model.py','variable_phase.py','vj.py','chronology.py','audit_scan.py','constraint_rerun_witnesses.jsonl.gz']
    hashes={f:sha(P/f) for f in files}
    d=collections.defaultdict(list)
    for line in gzip.open(P/'constraint_rerun_witnesses.jsonl.gz','rt'):
        r=json.loads(line)
        if r['tier']=='nominal_years':d[tuple(r['seed'])].append(r)
    assert len(d)==17 and sum(map(len,d.values()))==2570
    families=[];intervals=[];offsets=[]
    for n,(seed,rs) in enumerate(sorted(d.items()),1):
        s,sg,day=seed;m=FreePhase('table',sg,day,s,float(np.degrees(EPS)))
        mid=float(m.solar_event(0));k=brentq(lambda t:float(m.hclock(t,'limb')),mid-48/1440,mid+48/1440,xtol=2e-11,rtol=9e-16)
        assert abs(float(m.hclock(k,'limb')))<ROOT_DEG_TOL and m.weekday()==3
        row={'family':n,'seed':label(seed),**replay(m,rs,k)}
        # Test every Wednesday B day within the original 0–740-day window;
        # reject only by exact projection of VJ phase/month windows.
        days=np.arange(-740,0);days=days[days%7==6];lo,hi=m.middle_window(days.astype(float))
        eligible=[]
        for bday,l,h in zip(days,lo,hi):
            if any(possible_windows(k,float(l),float(h),typ,True) for typ in m.months(k)):
                eligible.append((int(bday),float(l),float(h)))
        summaries=[];allfine=[]
        for step in (1.,.25):
            out=[];nstats=collections.Counter()
            for bday,l,h in eligible:
                rr,stats=root_partition(m,k,bday,l,h,step)
                out+=rr
                nstats.update({k:v for k,v in stats.items() if k!='max_root_error'})
                nstats['max_root_error']=max(nstats['max_root_error'],stats['max_root_error'])
            # Compare positive-duration signatures and maxima, not root-step-dependent count.
            sig=sorted({(z['B_day'],tuple(z['exalted']),tuple(z['months'])) for z in out if not z['point']})
            summaries.append((sig,max((r['classical_count'] for r in out),default=-1),max((r['navagraha_count'] for r in out),default=-1)))
            if step==.25:allfine=out;row['fine_partition_stats']=dict(nstats)
        if summaries[0]!=summaries[1]:raise AssertionError(('partition stability',seed,summaries))
        combos=sorted({c for r in allfine if not r['point'] for c in r['combos']})
        row.update(B_days_checked=len(days),B_days_with_VJ_projection=[int(x[0]) for x in eligible],
            partition_atoms=len(allfine),max_classical=summaries[1][1],max_NAV=summaries[1][2],
            conditional_combos=combos,partition_stable=True,midnight_offset_minutes=(k-mid)*1440,
            exact_App_I_offsets_pass=False,all_constraints_pass=False)
        # Existence backed by complete replayed Y/B/K/H/A witnesses; non-existence
        # for other combos in the entire B/K projected time window (a superset).
        row['conditional_five_has_full_archived_witness']=row['witness_exact5_count']>0
        # Independent conservative padded-grid envelope over the entire eligible
        # middle-day window (not only accepted B/K atoms), using the engine's
        # existing 100 deg/day speed guard. Not a formal global derivative proof.
        guard7=guard9=0;guard_combos=set();pad_max=0.
        for _,l,h in eligible:
            grid=np.linspace(l,h,int(np.ceil((h-l)*5760))+1)
            pad=P_SPEED_GUARD*(grid[1]-grid[0])/2;pad_max=max(pad_max,pad)
            masks={g:abs(wrap(m.graha(grid,g)-(a+b)/2))<=(b-a)/2+pad for g,(a,b) in EX.items()}
            guard7=max(guard7,int(np.max(np.sum([masks[g] for g in CLASSICAL],axis=0))))
            guard9=max(guard9,int(np.max(np.sum(list(masks.values()),axis=0))))
            guard_combos.update(c for c,gs in COMBO_PLANETS.items() if np.any(np.logical_and.reduce([masks[g] for g in (*gs,'Rahu','Ketu')])))
        row.update(padded_grid_max_classical=guard7,padded_grid_max_NAV=guard9,padded_grid_combos=sorted(guard_combos),padded_grid_max_padding_deg=pad_max)
        assert (guard7,guard9,sorted(guard_combos))==(row['max_classical'],row['max_NAV'],combos)
        assert bool(combos)==row['conditional_five_has_full_archived_witness'],('need full DBM check',seed)
        for r in allfine:intervals.append({'family':n,'seed':label(seed),**r})
        for name,dt in DELTA.items():
            b=k-float(dt);a=k+float(dt)
            x,y=m.state(b),m.state(a)
            kk=m.state(k)
            offsets.append(dict(family=n,seed=label(seed),month_convention=name,days=float(dt),
                native_B_moon=float(x['moon']),native_B_phase=float(x['phase']),native_B_local_hour=float(x['hours']),
                native_B_lagna=float(x['lagna']),native_B_shukla_shashthi=bool(inside(x['phase'],60,72)),
                native_B_Svati=bool(inside(x['moon'],186+2/3,200)),native_B_Tula=bool(inside(x['lagna'],180,210)),
                native_B_midday=bool(abs(x['hours']-12)<=x['daylight']/10),
                native_A_moon=float(y['moon']),native_A_Phalguni=bool(inside(y['moon'],133+1/3,160)),
                native_A_daytime=bool(abs(y['hours']-12)<=y['daylight']/2),
                native_A_Phalguna_month_options=[MONTHS[i] for i in range(3) if m.month_at(a,i,True)],
                Lagadha_B_K_phase_pass=False))
        families.append(row)
        LOG.info('family %02d %s: replay %d, projected B days %s, max classical/nav %d/%d, combos %s, exact offsets FAIL',n,label(seed),len(rs),row['B_days_with_VJ_projection'],row['max_classical'],row['max_NAV'],combos)
    assert hashes=={f:sha(P/f) for f in files}
    total=dict(families=len(families),nominal_witnesses=sum(r['witness_count'] for r in families),
         witness_exact5=sum(r['witness_exact5_count'] for r in families),
         conditional_five_families=sum(bool(r['conditional_combos']) for r in families),
         combo_family_counts={c:sum(c in r['conditional_combos'] for r in families) for c in COMBOS},
         classical_five_families=sum(r['max_classical']>=5 for r in families),
         max_classical=max(r['max_classical'] for r in families),max_NAV=max(r['max_NAV'] for r in families),
         exact_App_I_families=0,all_constraints_families=0,days_checked=sum(r['B_days_checked'] for r in families),
         BK_range_days=[min(r['BK_witness_days'][0] for r in families),max(r['BK_witness_days'][1] for r in families)],
         KA_range_days=[min(r['KA_witness_days'][0] for r in families),max(r['KA_witness_days'][1] for r in families)],
         max_replay_residual_deg=max(r['max_graha_residual_deg'] for r in families),
         max_root_error_deg=max(r['fine_partition_stats']['max_root_error'] for r in families))
    csvwrite(OUT/'families.csv',families);csvwrite(OUT/'B_interval_cells.csv',intervals);csvwrite(OUT/'exact_offset_native_checks.csv',offsets);csvwrite(OUT/'lagadha_exact_offsets.csv',exact_gate());csvwrite(OUT/'lagadha_month_count_checks.csv',calendar_count_gate())
    result={'scope':'all 17 archived nominal phase IDs; all 2570 archived nominal witnesses; all Wednesday days in original -740..-1 envelope, B mid-day interval partitions at 1 and 0.25 minutes; no historical year or fitting. Continuous B/K projection is a superset of full trajectory; archived full witnesses demonstrate each surviving combo. Not a global phase-space or formal interval-arithmetic proof.',
            'textual_sources':{'Appendix_I_67_61':'arjunāt keśavo jyeṣṭhas tribhir māsair mahābhujaḥ','Appendix_I_67_62':'kṛṣṇāt saṃkarṣaṇo jyeṣṭhas tribhir māsair mahābalaḥ','Garga_1_10_27_variant':'uccair grahaih pañcabhir āvṛte ca; alternate uccairgṛhaiḥ; neither names grahas nor node exaltation signs'},
            'unchanged_sha256':hashes,'totals':total,'exact_offsets':exact_gate(),'calendar_counts':calendar_count_gate(),'families':families}
    (OUT/'results.json').write_text(json.dumps(plain(result),indent=2),encoding='utf8')
    LOG.info('TOTAL %s',total)

if __name__=='__main__':main()
