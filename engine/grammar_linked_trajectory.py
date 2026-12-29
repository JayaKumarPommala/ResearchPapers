"""Epoch-free grammatical-context constraint audit on 11 existing phase IDs.
No alteration of native SS/ VJ kernels. Full continuous DBM birth cells over the
inherited 371-sunrise, native obliquity, nominal-year branch; not global phase search.
"""
from pathlib import Path
from collections import Counter
from hashlib import sha256
import json,logging
import numpy as np
from scipy.optimize import brentq
from chronology import (VW,V,FreePhase,DBM,close,b_cells,a_cells,daylight,nominal,
                        mono_band,exactA,SY,EPS,inside,wrap,mod)
from native_model import ROOT_DEG_TOL
from audit_scan import csvwrite,plain
P=Path(__file__).resolve().parent
OUT=P/'derived'/'grammar_linked_trajectory'
OUT.mkdir(parents=True,exist_ok=True)
logging.basicConfig(level=logging.INFO,format='%(asctime)s %(message)s',handlers=[logging.StreamHandler(),logging.FileHandler(OUT/'audit.log',mode='w')])
LOG=logging.getLogger('grammar')
FILES=['native_model.py','phase_model.py','variable_phase.py','vj.py','chronology.py','audit_scan.py','dbm.py','constraint_rerun_witnesses.jsonl.gz','derived/appendix_exaltation_audit/results.json']
def hashes():return {f:sha256((P/f).read_bytes()).hexdigest() for f in FILES}
def ext(q,n=1):
    z=DBM(len(q.q)+n);z.q[:len(q.q),:len(q.q)]=q.q;z.o[:len(q.q),:len(q.q)]=q.o
    return z
def age(q,mode):
    a=(16,15,14) if mode=='completed' else (15,14,13)
    for i,y in zip((1,4,5),a):q.interval(i,7,y*366,(y+1)*SY)
    for i in range(1,5):q.add(i+1,i,0,True)
def state_check(m,q,k,typ,p,ki,mode):
    x=q.witness()
    if x is None:raise AssertionError('closed DBM lacks interior witness')
    t=x[1:6];v=t-x[6];s=m.state(t);vm=V.lon(v,V.M);vs=V.lon(v,V.S);ve=mod(vm-vs)
    if not (np.all(np.diff(t)>0) and abs(t[2]-k)<1e-8 and
        inside(s['moon'][0],226+2/3,240) and inside(s['moon'][1],186+2/3,200) and
        inside(s['phase'][1],60,72) and inside(s['lagna'][1],180,210) and
        inside(s['moon'][2],40,53+1/3) and inside(s['phase'][2],264,276) and
        inside(s['yoga'][2],173+1/3,186+2/3) and inside(s['lagna'][2],30,60) and
        inside(s['moon'][3],120,133+1/3) and inside(s['Jupiter'][3],120,150) and
        inside(s['phase'][3],*((144,156) if p==0 else (324,336))) and
        inside(s['moon'][4],133+1/3,160) and inside(vm[0],226+2/3,240) and
        inside(vm[1],186+2/3,200) and inside(ve[1],60,72) and
        inside(vm[2],40,53+1/3) and inside(ve[2],264,276) and inside(mod(vm[2]+vs[2]),173+1/3,186+2/3) and
        inside(vm[3],120,133+1/3) and inside(ve[3],*((144,156) if p==0 else (324,336))) and
        inside(vm[4],133+1/3,160) and
        abs(s['hours'][0]-12)<1e-6 and abs(s['hours'][3]-12)<1e-6 and
        abs(s['hours'][1]-12)<=s['daylight'][1]/10+1e-6 and abs(s['hours'][4]-12)<=s['daylight'][4]/2+1e-6 and
        -1-int(np.floor(t[1]))==371 and m.weekday()==3 and typ in m.months(t[1]) and typ in m.months(k) and m.month_at(t[4],typ,True)):
        raise AssertionError(('birth witness failed',t,s,vm,ve))
    a=np.array([16,15,14] if mode=='completed' else [15,14,13]);ag=x[7]-t[[0,3,4]]
    assert np.all(ag>=a*366-1e-7) and np.all(ag<(a+1)*SY+1e-7)
    if len(x)>8:
        assert k<x[8] and inside(m.ph(x[8]),276-1e-7,288+1e-7) and inside(mod(V.E*(x[8]-x[6])),276-1e-7,288+1e-7)
    return x

def make_base(m,k,combo,stats,step):
    # All H, Y noon candidates under original search envelope; no heliacal or
    # other new screening. Root partitions of B mid-day from existing solver.
    h=m.solar_event(np.arange(0,741,dtype=float),True)
    hs=m.state(h); H={p:h[inside(hs['moon'],120,133+1/3)&inside(hs['phase'],*r)&inside(hs['Jupiter'],120,150)] for p,r in enumerate(((144,156),(324,336)))}
    y=m.solar_event(np.arange(-740,0,dtype=float),True);Y=y[inside(m.lum(y,'Moon'),226+2/3,240)]
    pre=[]
    for l,u,lop,uop,c,sv,types in b_cells(m,step,stats):
        if c!=combo or not sv:continue
        for typ in set(types)&set(m.months(k)):
            for b0,b1,bi in VW[typ][0]:
                for bl,bh in V.starwins(b0,b1,186+2/3,200):
                    for k0,k1,ki in VW[typ][1]:
                        kl=max(k0,bl+k-u);kh=min(k1,bh+k-l)
                        if kl>=kh:continue
                        for p,hh in H.items():
                            for hv in hh:
                                hv=float(hv)
                                if not k<hv<u+740:continue
                                for h0,h1 in V.bhwins(kl+hv-k-1e-7,kh+hv-k+1e-7,p):
                                    aa=max(kl,h0-hv+k);bb=min(kh,h1-hv+k)
                                    if aa>=bb:continue
                                    for yy in Y[(Y<u)&(Y>hv-740)]:
                                        yy=float(yy)
                                        for y0,y1 in V.starwins(aa+yy-k-1e-7,bb+yy-k+1e-7,226+2/3,240):
                                            if max(aa,y0-yy+k)>=min(bb,y1-yy+k):continue
                                            for mode in ('completed','running'):
                                                q=DBM()
                                                for idx,val in ((1,yy),(3,k),(4,hv)):q.interval(0,idx,val,val,False,False)
                                                q.interval(0,2,l,u,lop,uop);q.add(2,4,740,True)
                                                q.interval(0,5,hv,yy+1100,True,True)
                                                for idx,win in ((1,(y0,y1)),(2,(bl,bh)),(3,(k0,k1)),(4,(h0,h1))):q.interval(6,idx,*win)
                                                age(q,mode)
                                                if close(q,stats):
                                                    for z in nominal(m,q,yy,hv,stats):pre.append((typ,p,mode,ki,z))
    if not pre:return []
    lo=min(z.bounds(0,5)[0] for *_,z in pre);hi=max(z.bounds(0,5)[1] for *_,z in pre)
    A=a_cells(m,lo,hi,{z[0] for z in pre},stats)
    out=[]
    for typ,p,mode,ki,q in pre:
        v0,v1,*_=q.bounds(6,5)
        for a0,a1 in V.arwins(v0-1e-7,v1+1e-7,typ):
            for al,ah in A.get(typ,[]):
                z=q.copy();z.interval(0,5,al,ah);z.interval(6,5,a0,a1)
                if close(z,stats):
                    state_check(m,z,k,typ,p,ki,mode)
                    out.append((typ,p,mode,ki,z))
    return out

def sister(m,z,k,ki,ss9,ss10,dawn,cap=None,central=None):
    """One single D event, same local night and dark Navami in both clocks.
    Tithi is half-open. If capped, bound pairwise birth separation only."""
    q=ext(z);lo=max(k,ss9);hi=min(dawn,ss10)
    if central is not None:
        a,b=central
        if not a<=k<b:return None
        lo=max(lo,a);hi=min(hi,b)
    if cap is not None:hi=min(hi,k+cap)
    if lo>=hi:return None
    q.interval(0,8,lo,hi);q.add(8,3,0,True)
    q.interval(6,8,(360*ki+276)/V.E,(360*ki+288)/V.E)
    return q if q.close()==1 else None

def altitude(m,t,k):
    # Text "abhyudite" diagnostic: ecliptic-latitude zero approximation, not
    # exact heliacal rise or visibility. All results far from zero in this set.
    ra,dec=m.radec(m.graha(t,k),m.ayana(t));ha=np.deg2rad(wrap(m.theta(t)-ra));phi=np.deg2rad(27.49)
    return float(np.rad2deg(np.arcsin(np.sin(phi)*np.sin(dec)+np.cos(phi)*np.cos(dec)*np.cos(ha))))

def later_death(m,q,stats,age_gate=True,spring_gate=True,star_gate=True):
    """Conditional same-event recitation/death version; 14 completed years
    (age band not exact day), 16–17 elapsed days to public arrival as sensitivity,
    spring (inherited tropical solar 330°..30° / VJ days 61..122), Uttara Phalguni.
    The primary text does not establish all these numerical mappings."""
    lo,hi,*_=q.bounds(0,7);lo-=17;hi-=16
    if lo>=hi:return []
    ssseas=mono_band(m,lambda t:mod(m.lum(t,'Sun')+m.ayana(t)-330),lo,hi,0,60,stats,step=1.) if spring_gate else [(lo,hi)]
    ssstar=mono_band(m,lambda t:m.lum(t,'Moon'),lo,hi,146+2/3,160,stats) if star_gate in (True,'both','native') else [(lo,hi)]
    a,b,*_=q.bounds(6,7);a-=17;b-=16
    vwins=[]
    for n in range(int(a//366)-1,int(b//366)+2):
        l=max(a,n*366+61) if spring_gate else max(a,n*366);u=min(b,n*366+122) if spring_gate else min(b,(n+1)*366)
        if l<u:vwins+=list(V.starwins(l,u,146+2/3,160)) if star_gate in (True,'both','VJ') else [(l,u)]
    out=[];idx=len(q.q)
    for l,u in ssseas:
        for l2,u2 in ssstar:
            L=max(l,l2);U=min(u,u2)
            if L>=U:continue
            for vl,vh in vwins:
                z=ext(q);z.interval(idx,7,16,17,False,False);z.interval(0,idx,L,U);z.interval(6,idx,vl,vh)
                if age_gate:z.interval(5,idx,14*366,15*SY)
                if close(z,stats):out.append(z)
    return out

def later_varanavata(m,q,typ,span,clock,stats):
    # Ādi 1.133.30 eighth *ahani* interpreted conditionally as tithi.
    # Appendix 67.51 residence period interpreted as departure gap sensitivity.
    al,ah,*_=q.bounds(0,7);l,u=al+span[0],ah+span[1]
    v0,v1,*_=q.bounds(6,7);v0+=span[0];v1+=span[1]
    out=[];idx=len(q.q)
    for tag,ph in (('bright',(84,96)),('dark',(264,276))):
        ss=[(l,u)] if clock=='VJ' else [(c,d) for a,b in mono_band(m,lambda t:m.lum(t,'Moon'),l,u,40,53+1/3,stats)
            for c,d in mono_band(m,m.ph,a,b,*ph,stats) if m.month_at((c+d)/2,typ,True)]
        vv=[(v0,v1)] if clock=='native' else [(e,f) for a,b,ki in V.phases(v0,v1,*ph)
            if V.month(ki,typ,ph[0]>=180,1) for e,f in V.starwins(a,b,40,53+1/3)]
        for c,d in ss:
            for e,f in vv:
                z=ext(q);z.interval(7,idx,*span,False,False);z.interval(0,idx,c,d);z.interval(6,idx,e,f)
                if close(z,stats):out.append((tag,z))
    return out

def bounds(q):
    return {name:list(q.bounds(i,j)[:2]) for name,i,j in (
        ('Y_to_B',1,2),('B_to_K',2,3),('K_to_H',3,4),('H_to_A',4,5),('K_to_A',3,5),
        ('K_to_D',3,8)) if max(i,j)<len(q.q)}
def main():
    h=hashes()
    prior=json.load(open(P/'derived'/'appendix_exaltation_audit'/'results.json'))
    families=[r for r in prior['families'] if r['conditional_combos']];assert len(families)==11
    rows=[];matrices=[];selected=[];details=[];exact_cells=[];death_sens=[];varana_sens=[];birthday_sens=[]
    for fam in families:
        idx=fam['family'];seed=tuple(map(int,fam['seed'].split(':')));s,sg,d=seed;m=FreePhase('table',sg,d,s,float(np.degrees(EPS)))
        mid=float(m.solar_event(0));k=brentq(lambda x:float(m.hclock(x,'limb')),mid-48/1440,mid+48/1440,xtol=2e-11,rtol=9e-16)
        assert abs(float(m.hclock(k,'limb')))<ROOT_DEG_TOL
        dawns,dusks=daylight(m,np.array([-1.,0.]));dawn=float(dawns[1]);dusk=float(dusks[0]);night_mid=(dawn+dusk)/2;night_mu=(dawn-dusk)/15
        ss9=float(m.phase_event(k,276));ss10=float(m.phase_event(k,288))
        st=Counter();cells=make_base(m,k,fam['conditional_combos'][0],st,.25)
        coarse=make_base(m,k,fam['conditional_combos'][0],Counter(),1.)
        assert len(coarse)==len(cells),('partition step discrepancy',idx,len(coarse),len(cells))
        assert cells
        n=Counter();n['base']=len(cells);nj=[];ss_exact=[];jup=[];minD=[]
        for typ,p,mode,ki,q in cells:
            x=q.witness();jup.append(altitude(m,float(x[4]),'Jupiter'))
            same=sister(m,q,k,ki,ss9,ss10,dawn)
            if same is None:continue
            n['same_night']+=1;minD.append(same.bounds(3,8)[0]);state_check(m,same,k,typ,p,ki,mode)
            # Additional readings are independent branches on the same-night gate.
            for name,cap,central in [('elapsed_48min',48/1440,None),('elapsed_night_mu',night_mu,None),
                ('fixed_midnight_48min',None,(mid-24/1440,mid+24/1440)),
                ('central_night_fifteenth',None,(night_mid-night_mu/2,night_mid+night_mu/2))]:
                zz=sister(m,q,k,ki,ss9,ss10,dawn,cap,central)
                if zz is None:continue
                n[name]+=1;xx=state_check(m,zz,k,typ,p,ki,mode)
                if name=='elapsed_night_mu':
                    nj.append((typ,p,mode,ki,zz))
                if name=='elapsed_48min':
                    matrices.append(dict(family=idx,seed=fam['seed'],month=typ,paksha=p,mode=mode,ki=ki,matrix=zz.q.tolist(),open=zz.o.tolist(),bounds=bounds(zz),witness=xx.tolist()))
            if same.bounds(3,8)[0] <= 48/1440:n['necessary_48min_bound']+=1
        # Birth Phalguni junction is optional, not required by dual grammar.
        # Reuse the existing exactA routine to test native and Lagadha equality.
        for typ,p,mode,ki,q in nj:
            for a in exactA(m,q,st):
                n['joint_exact_Phalguni_boundary']+=1
                ss_exact.append((typ,p,mode,ki,a))
                # Exact joint sector boundary is a sensitivity; verify both
                # native longitude and Lagadha mean longitude on new witness.
                xx=state_check(m,a,k,typ,p,ki,mode)
                assert abs(float(wrap(m.lum(xx[5],'Moon')-146-2/3)))<1e-6
                assert abs(float(wrap(V.lon(xx[5]-xx[6],V.M)-146-2/3)))<1e-6
                exact_cells.append(dict(family=idx,mode=mode,month=typ,bounds=bounds(a),
                    witness=xx.tolist(),native_A_moon_deg=float(m.lum(xx[5],'Moon')),
                    VJ_A_moon_deg=float(V.lon(xx[5]-xx[6],V.M)),
                    relative_birth_days=(xx[1:6]-xx[1]).tolist(),
                    grahas={body:np.asarray(m.graha(xx[1:6],body)).tolist() for body in ('Sun','Moon','Mercury','Venus','Mars','Jupiter','Saturn','Rahu','Ketu')},
                    matrix=a.q.tolist(),open=a.o.tolist()))
            dd=later_death(m,q,st)
            n['death_spring_uttara_full_age_cells']+=len(dd)
            if dd:
                for z in dd:
                    selected.append(dict(family=idx,tier='shared_elapsed_mu_and_later_death',mode=mode,bounds=bounds(z),witness=z.witness().tolist()))
            # Independently test SS-only junction; use every local daylight cell.
            al,ah,*_=q.bounds(0,5)
            f=lambda t:float(wrap(m.lum(t,'Moon')-(146+2/3)))
            if al<ah and f(al)*f(ah)<=0 and abs(f(al)-f(ah))<180:
                rr=brentq(f,al,ah,xtol=2e-11,rtol=9e-16)
                z=q.copy();z.interval(0,5,rr,rr,False,False)
                if z.close()==1:n['native_exact_Phalguni_boundary']+=1
        # Diagnose exactly which part of the later event blocks the selected
        # family. Keep all alternatives as separate sensitivities.
        if nj:
            for a,spr,star in ((False,False,False),(True,False,False),(False,True,False),(False,False,True),(True,True,False),(True,False,True),(False,True,True),(True,True,True)):
                hits=sum(len(later_death(m,q,st,a,spr,star)) for *_,q in nj)
                death_sens.append(dict(family=idx,completed_14_band=a,spring=spr,Uttara_Phalguni='both' if star else 'none',feasible_cells=hits))
            # Disentangle actual corrected position from the mean VJ nakshatra.
            # This is a model-sensitivity run, not a waiver of the two-clock gate.
            for star in ('native','VJ'):
                for a,spr in ((False,False),(True,True)):
                    dd=[z for *_,q in nj for z in later_death(m,q,st,a,spr,star)]
                    death_sens.append(dict(family=idx,completed_14_band=a,spring=spr,Uttara_Phalguni=star,feasible_cells=len(dd),
                        Y_noon_options=sorted({round(z.witness()[1],8) for z in dd})))
                    if a and spr:
                        for z in dd:
                            selected.append(dict(family=idx,tier='later_death_'+star+'_star_only',mode='completed',bounds=bounds(z),witness=z.witness().tolist()))
        # Birthday completion wording: narrower native/VJ 14-year bracket.
        for star in ('native','VJ',True):
            hits=0
            for *_,q in ss_exact:
                for z in later_death(m,q,st,False,True,star):
                    z.interval(5,len(z.q)-1,14*SY,14*366,False,False)
                    hits+=z.close()==1
            if ss_exact:birthday_sens.append(dict(family=idx,clock='both' if star is True else star,passed=hits))
        # Lac-house departure: compare exact-ish 13-year bracket vs completed
        # age band; the original text does not assert an exact departure instant.
        if ss_exact:
            for stage in ('birth','death_native'):
                for span_name,span in [('13_year_clock_bracket',(13*SY,13*366)),('13_completed_year_band',(13*366,14*SY))]:
                    for clock in ('native','VJ','both'):
                        hit=[]
                        for typ,p,mode,ki,q in ss_exact:
                            qs=[q] if stage=='birth' else later_death(m,q,st,True,True,'native')
                            for a in qs:hit+=later_varanavata(m,a,typ,span,clock,st)
                        varana_sens.append(dict(family=idx,stage=stage,relative_year_convention=span_name,clock=clock,
                           bright=sum(tag=='bright' for tag,_ in hit),dark=sum(tag=='dark' for tag,_ in hit),
                           Y_noon_options=sorted({round(a.witness()[1],8) for _,a in hit})))
        for typ,p,mode,ki,z in ss_exact:
            dd=later_death(m,z,st);n['joint_boundary_and_death_cells']+=len(dd)
            for star in ('native','VJ'):
                single=later_death(m,z,st,True,True,star)
                n['joint_boundary_and_death_'+star+'_star_only']+=len(single)
                for a in single:selected.append(dict(family=idx,tier='joint_boundary_and_later_death_'+star+'_star_only',mode=mode,bounds=bounds(a),witness=a.witness().tolist()))
            
            for a in dd:selected.append(dict(family=idx,tier='shared_elapsed_mu_joint_boundary_and_later_death',mode=mode,bounds=bounds(a),witness=a.witness().tolist()))
        row=dict(family=idx,seed=fam['seed'],combo=fam['conditional_combos'][0],
            base_1min=len(coarse),K_elong_deg=float(m.ph(k)),K_offset_min=(k-mid)*1440,SS_K_to_Navami_min=(ss9-k)*1440,
            SS_Navami_vs_mid_min=(ss9-mid)*1440,dawn_vs_mid_min=(dawn-mid)*1440,
            local_night_mu_min=night_mu*1440,minimum_joint_K_to_D_min=min(minD)*1440 if minD else None,
            Jupiter_altitude_min_deg=min(jup),Jupiter_altitude_max_deg=max(jup),
            **{name:n[name] for name in ('base','same_night','elapsed_48min','elapsed_night_mu','fixed_midnight_48min','central_night_fifteenth','native_exact_Phalguni_boundary','joint_exact_Phalguni_boundary','death_spring_uttara_full_age_cells','joint_boundary_and_death_cells','joint_boundary_and_death_native_star_only','joint_boundary_and_death_VJ_star_only')})
        rows.append(row);details.append(dict(family=idx,statistics=dict(st)))
        LOG.info('family %02d: base=%d night=%d <=48m=%d night-mu=%d central=%d Phalgunis exact both=%d later death=%d both=%d',idx,n['base'],n['same_night'],n['elapsed_48min'],n['elapsed_night_mu'],n['central_night_fifteenth'],n['joint_exact_Phalguni_boundary'],n['death_spring_uttara_full_age_cells'],n['joint_boundary_and_death_cells'])
    assert h==hashes()
    keys=('base','same_night','elapsed_48min','elapsed_night_mu','fixed_midnight_48min','central_night_fifteenth','native_exact_Phalguni_boundary','joint_exact_Phalguni_boundary','death_spring_uttara_full_age_cells','joint_boundary_and_death_cells','joint_boundary_and_death_native_star_only','joint_boundary_and_death_VJ_star_only')
    counts={k:[r['family'] for r in rows if r[k]>0] for k in keys}
    res={'scope':'11 retained phase IDs only; continuous strict DBM over original 371-crossing nominal-year branch, both completed/running age modes; fixed native epsilon. Subsequent exact-boundary and later-event tests use tighter elapsed local-night/15 gate. No historical calendar year, changed constants, external ephemeris, commentary. New grammar gates conditional across source witnesses. Not a global phase-space enumeration.',
         'hashes_before_after':h,'counts':counts,'families':rows,'details':details,
         'bounded_48min_cells':len(matrices),'exact_joint_boundary_cells':len(exact_cells),'later_event_witnesses':len(selected),'later_event_sensitivity':death_sens,'tight_birthday_sensitivity':birthday_sens,'Varanavata_sensitivity':varana_sens}
    csvwrite(OUT/'families.csv',rows);(OUT/'results.json').write_text(json.dumps(plain(res),indent=2),encoding='utf-8')
    (OUT/'bounded_48min_cells.json').write_text(json.dumps(plain(matrices),indent=2),encoding='utf-8')
    (OUT/'later_event_witnesses.json').write_text(json.dumps(plain(selected),indent=2),encoding='utf-8')
    (OUT/'exact_joint_boundary_cells.json').write_text(json.dumps(plain(exact_cells),indent=2),encoding='utf-8')
    csvwrite(OUT/'later_event_sensitivity.csv',death_sens)
    csvwrite(OUT/'Varanavata_sensitivity.csv',varana_sens)
    csvwrite(OUT/'tight_birthday_sensitivity.csv',birthday_sens)
    LOG.info('survivors: %s',counts)
if __name__=='__main__':main()
