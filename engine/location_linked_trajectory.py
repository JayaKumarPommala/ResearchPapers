"""Site-specific horizon and reception timing audit on frozen phase family 5.
No changes to any planetary kernel, constants, or phase origins. Grid is a
sensitivity study, not a localization of ancient Shatashringa.
"""
from dataclasses import dataclass
from collections import Counter
from pathlib import Path
import json,logging
import numpy as np
from scipy.optimize import brentq
from unittest.mock import patch
# Original module configures a truncating FileHandler at import. Suppress only
# that import-time logger side effect so its verified prior log remains immutable.
with patch('logging.FileHandler',lambda *args,**kwargs:logging.NullHandler()):
    from grammar_linked_trajectory import (hashes,age,sister,later_death,later_varanavata,ext,bounds)
from chronology import (FreePhase, VW,V,DBM,close,b_cells,a_cells,daylight,nominal,mono_band,exactA,SY,EPS,inside,wrap,mod)
from native_model import RATE,ROOT_DEG_TOL
from audit_scan import csvwrite,plain
P=Path(__file__).resolve().parent
OUT=P/'derived'/'location_linked_trajectory';OUT.mkdir(exist_ok=True)
log=logging.getLogger('location');log.setLevel(logging.INFO)
MATHURA=(27.49,77.67);VRAJA=(27.44,77.72);HASTINA=(29.16,78.02)
SEED=(42692305,391,-1)
@dataclass(frozen=True)
class SitePhase(FreePhase):
    lat:float=27.49
    lon:float=77.67
    def theta(self,t):return mod(super().theta(t)+(self.lon-MATHURA[1]))
    def loc(self,t,s=None):
        e=np.deg2rad(self.eps_deg);phi=np.deg2rad(self.lat)
        if s is None:s=self.lum(t,'Sun')
        a=self.ayana(t);ra,dec=self.radec(s,a);theta=self.theta(t);th=np.deg2rad(theta);ha=wrap(theta-ra)
        hr=mod(180+ha)/15;X=np.cos(phi)*np.cos(th);Y=np.cos(phi)*np.sin(th)*np.cos(e)+np.sin(phi)*np.sin(e)
        asc=mod(np.rad2deg(np.arctan2(X,-Y))-a)
        dl=2*np.rad2deg(np.arccos(np.clip(-np.tan(phi)*np.tan(dec),-1,1)))/15
        return hr,asc,dl,a
    def solar_event(self,d,noon=False):
        a=np.asarray(d,dtype=float)+(.5 if noon else 0);t=a.copy()
        for _ in range(8):t=t-self.solar_residual(t,noon)/360
        if np.any(abs(self.solar_residual(t,noon))>ROOT_DEG_TOL):raise ArithmeticError('site solar residual')
        return t
    def hclock(self,t,kind):
        e=np.deg2rad(self.eps_deg);phi=np.deg2rad(self.lat);m=self.lum(t,'Moon');a=self.ayana(t);b=np.deg2rad(4.5*self.sine(m-self.mean(t,'Rahu')));l=np.deg2rad(m+a);th=np.deg2rad(self.theta(t))
        X=np.cos(b)*np.cos(l);Y=np.cos(b)*np.sin(l)*np.cos(e)-np.sin(b)*np.sin(e);Z=np.cos(b)*np.sin(l)*np.sin(e)+np.sin(b)*np.cos(e)
        h=np.arcsin(np.clip(np.sin(phi)*Z+np.cos(phi)*(X*np.cos(th)+Y*np.sin(th)),-1,1))
        if kind=='geo':return np.rad2deg(h)
        v=wrap(self.lum(np.asarray(t)+.001,'Moon')-self.lum(np.asarray(t)-.001,'Moon'))/.002/RATE['Moon'];p=np.sqrt(10)*1600/324000*v
        top=np.arctan2(np.sin(h)-p,np.cos(h))
        if kind=='limb':top+=np.arcsin(np.clip(np.pi*480/324000*v,-1,1))
        return np.rad2deg(top)
def site(coords):return SitePhase('table',-1,42692305,391,float(np.degrees(EPS)),*coords)
def altitude(m,t,body):
    ra,dec=m.radec(m.graha(t,body),m.ayana(t));ha=np.deg2rad(wrap(m.theta(t)-ra));phi=np.deg2rad(m.lat)
    return float(np.rad2deg(np.arcsin(np.sin(phi)*np.sin(dec)+np.cos(phi)*np.cos(dec)*np.cos(ha))))
def make_base(m,bsite,psite,k,combo,stats,step):
    # All H, Y noon candidates under original search envelope; no heliacal or
    # other new screening. Root partitions of B mid-day from existing solver.
    h=psite.solar_event(np.arange(0,741,dtype=float),True)
    hs=m.state(h); H={p:h[inside(hs['moon'],120,133+1/3)&inside(hs['phase'],*r)&inside(hs['Jupiter'],120,150)] for p,r in enumerate(((144,156),(324,336)))}
    y=psite.solar_event(np.arange(-740,0,dtype=float),True);Y=y[inside(m.lum(y,'Moon'),226+2/3,240)]
    pre=[]
    for l,u,lop,uop,c,sv,types in b_cells(bsite,step,stats):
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
    A=a_cells(psite,lo,hi,{z[0] for z in pre},stats)
    out=[]
    for typ,p,mode,ki,q in pre:
        v0,v1,*_=q.bounds(6,5)
        for a0,a1 in V.arwins(v0-1e-7,v1+1e-7,typ):
            for al,ah in A.get(typ,[]):
                z=q.copy();z.interval(0,5,al,ah);z.interval(6,5,a0,a1)
                if close(z,stats):
                    out.append((typ,p,mode,ki,z))
    return out

def dawn_dusk(m,days):
    # Generalized bracket, including higher latitude; same definition as chronology.daylight.
    no=m.solar_event(np.asarray(days,dtype=float),True);rs=[]
    for side in (-1,1):
        lo=no-.45 if side<0 else no.copy();hi=no.copy() if side<0 else no+.45
        def resid(t):
            hr,_,dl,_=m.loc(t);return hr-12-side*dl/2
        assert np.all(resid(lo)<=0) and np.all(resid(hi)>=0)
        for _ in range(35):
            mid=(lo+hi)/2;z=resid(mid)>=0;hi=np.where(z,mid,hi);lo=np.where(z,lo,mid)
        t=(lo+hi)/2;assert np.all(abs(resid(t))<2e-7)
        rs.append(t)
    return rs

def reception(m,q,mode):
    # Same event as public reception/age only conditionally; 1.117.10
    # describes townspeople coming out, not first arrival at gates (1.117.8).
    a,b,*_=q.bounds(0,7);days=np.arange(np.floor(a)-1,np.ceil(b)+1)
    ds,ss=dawn_dusk(m,days);out=[]
    for d,s in zip(ds,ss):
        mu=(s-d)/15 if mode=='seasonal' else 48/1440
        if mode=='first48':l,u=d,d+mu;op=True
        else:l=u=d+mu;op=False
        if l>b or u<a:continue
        z=q.copy();z.interval(0,7,l,u,False,op)
        if z.close()==1:out.append(z)
    return out

def local_day_death(m,psite,ht,q,star,daylight_only=False):
    # q has exact reception or morning band. Count named local sunrise days,
    # inclusive 17th day (date index -16); actual elapsed interval emerges.
    # Reuse same seasonal/age/stellar gates via intersection; broaden elapsed
    # gate first by implementing window based on local sunrise labels.
    a,b,*_=q.bounds(0,7);days=np.arange(np.floor(a)-1,np.ceil(b)+1)
    d0,d1=dawn_dusk(ht,days);out=[];idx=len(q.q);st=Counter()
    pd,pe=dawn_dusk(psite,days-16);pn,_=dawn_dusk(psite,days-15)
    end=pe if daylight_only else pn
    # Necessary endpoint/midpoint bounds (monotone Sun and Moon); speeds in the
    # inherited kernel are below 2 and 20 deg/day, respectively.
    mt=(pd+end)/2;sun=mod(m.lum(mt,'Sun')+m.ayana(mt)-330)
    ok=inside(sun,0,62)|inside(sun,358,360)
    if star in ('both','native'):
        moon=m.lum(mt,'Moon');ok &= inside(moon,126+2/3,180)
    days,d0,d1,pd,end=[v[ok] for v in (days,d0,d1,pd,end)]
    for day,rd,rs,lo,hi in zip(days,d0,d1,pd,end):
        if max(a,rd)>=min(b+1e-10,rs):continue
        z0=q.copy();z0.interval(0,7,rd,rs)
        if z0.close()!=1:continue
        lo=float(lo);hi=float(hi)
        ssseas=mono_band(m,lambda t:mod(m.lum(t,'Sun')+m.ayana(t)-330),lo,hi,0,60,st,step=.25)
        ssstar=mono_band(m,lambda t:m.lum(t,'Moon'),lo,hi,146+2/3,160,st,step=.25) if star in ('both','native') else [(lo,hi)]
        v0,v1,*_=z0.bounds(6,7);v0-=18;v1-=14
        vwins=[]
        for n in range(int(v0//366)-1,int(v1//366)+2):
            l=max(v0,n*366+61);u=min(v1,n*366+122)
            if l<u:vwins+=list(V.starwins(l,u,146+2/3,160)) if star in ('both','VJ') else [(l,u)]
        for l,u in ssseas:
            for l2,u2 in ssstar:
                L=max(l,l2);U=min(u,u2)
                if L>=U:continue
                for vl,vh in vwins:
                    z=ext(z0);z.interval(0,idx,L,U);z.interval(6,idx,vl,vh);z.interval(5,idx,14*366,15*SY)
                    if z.close()==1:out.append(z)
    return out

def label(q,psite):
    # identify noon by its day, independent of longitude shift. Prior branch 1/2/3.
    day=int(np.floor(q.witness()[1]));return {-478:1,-423:2,-396:3}.get(day,day)
def record(q,psite,bsite,m,ht,tag,typ,mode):
    x=q.witness();assert x is not None
    t=x[1:6];s=m.state(t);v=t-x[6];vm=V.lon(v,V.M)
    assert np.all(np.diff(t)>0) and inside(s['moon'][0],226+2/3,240) and inside(s['moon'][1],186+2/3,200) and inside(s['moon'][2],40,53+1/3) and inside(s['moon'][3],120,133+1/3)
    assert inside(s['Jupiter'][3],120,150) and inside(s['phase'][1],60,72) and inside(s['phase'][2],264,276)
    assert abs(float(wrap(s['moon'][4]-146-2/3)))<1e-6 and abs(float(wrap(vm[4]-146-2/3)))<1e-6
    assert abs(float(psite.loc(t[0])[0])-12)<1e-6 and abs(float(psite.loc(t[3])[0])-12)<1e-6
    hr,asc,dl,_=bsite.loc(t[1]);assert abs(hr-12)<=dl/10+1e-7 and inside(asc,180,210)
    hr,asc,dl,_=psite.loc(t[4]);assert abs(hr-12)<=dl/2+1e-7
    return dict(tag=tag,mode=mode,month=typ,branch=label(q,psite),lat=psite.lat,lon=psite.lon,
        relative_days=(t-t[0]).tolist(),B_to_K_days=list(q.bounds(2,3)[:2]),K_to_H_days=list(q.bounds(3,4)[:2]),H_to_A_days=list(q.bounds(4,5)[:2]),Y_to_B_days=list(q.bounds(1,2)[:2]),
        Y_star=float(s['moon'][0]),H_star=float(s['moon'][3]),H_jupiter=float(s['Jupiter'][3]),Jupiter_alt_deg=altitude(psite,t[3],'Jupiter'),
        B_lagna_deg=float(bsite.loc(t[1])[1]),K_lagna_deg=float(m.loc(t[2])[1]),A_lagna_deg=float(psite.loc(t[4])[1]),A_hours=float(psite.loc(t[4])[0]),
        reception_hours=float(ht.loc(x[7])[0]),witness=x.tolist(),matrix=q.q.tolist(),open=q.o.tolist())

def run(m,bsite,psite,ht,k,step=.25,full=True):
    st=Counter();base=make_base(m,bsite,psite,k,'A',st,step)
    mid=float(m.solar_event(0));ss9=float(m.phase_event(k,276));ss10=float(m.phase_event(k,288))
    ds,ss=dawn_dusk(m,[-1,0]);dv,sv=dawn_dusk(bsite,[-1,0]);dawn=min(ds[1],dv[1]);night_mu=min(ds[1]-ss[0],dv[1]-sv[0])/15
    # K and D must occur after local dusk and before dawn (two sites).
    assert k>max(ss[0],sv[0]);exact=[];elapsed=0
    for typ,p,mode,ki,q in base:
        z=sister(m,q,k,ki,ss9,ss10,dawn,night_mu)
        if z is None:continue
        elapsed+=1
        for a in exactA(m,z,st):exact.append((typ,p,mode,a))
    counts=Counter();branches={};w=[]
    def bump(tag,q,typ,mode):
        counts[tag]+=1;branches.setdefault(tag,set()).add(label(q,psite))
        if tag in ('old_native_death_varana','fixed48_local_day_native','seasonal_local_day_native','first48_local_day_native','fixed48_local_day_native_daylight','fixed48_local_day_native_varana'):
            if full:w.append(record(q,psite,bsite,m,ht,tag,typ,mode))
    for typ,p,mode,q in exact:
        bump('exact_natal',q,typ,mode)
        for star in ('native','VJ','both'):
            for z in later_death(m,q,st,True,True,star):
                bump('old_'+star+'_death',z,typ,mode)
                if star=='native':
                    for tag,v in later_varanavata(m,z,typ,(13*366,14*SY),'native',st):
                        if tag=='bright':bump('old_native_death_varana',v,typ,mode)
        # Constrain reception after the astronomical windows are built, not
        # day-by-day repeated per reception instant. Intersections commute.
        for rmode in ('fixed48','seasonal','first48'):
            for ar in reception(ht,q,rmode):bump(rmode+'_arrival',ar,typ,mode)
        for star in ('native','both','VJ'):
            old_deaths= later_death(m,q,st,True,True,star)
            local=local_day_death(m,psite,ht,q,star)
            for rmode in ('fixed48','seasonal','first48'):
                for a in old_deaths:
                    for ar in reception(ht,a,rmode):bump(rmode+'_elapsed_'+star,ar,typ,mode)
                for a in local:
                    for ar in reception(ht,a,rmode):
                        bump(rmode+'_local_day_'+star,ar,typ,mode)
                        if rmode=='fixed48' and star=='native':
                            for tag,v in later_varanavata(m,ar,typ,(13*366,14*SY),'native',st):
                                if tag=='bright':bump('fixed48_local_day_native_varana',v,typ,mode)
            if star=='native':
                for a in local_day_death(m,psite,ht,q,star,True):
                    for ar in reception(ht,a,'fixed48'):bump('fixed48_local_day_native_daylight',ar,typ,mode)
    return dict(lat=psite.lat,lon=psite.lon,B_lat=bsite.lat,B_lon=bsite.lon,base=len(base),elapsed=elapsed,exact=len(exact),counts=dict(counts),branches={k:sorted(v) for k,v in branches.items()},stats=dict(st)),w

def main():
    log.addHandler(logging.FileHandler(OUT/'audit.log',mode='w'))
    h=hashes();m=site(MATHURA);old=FreePhase('table',-1,42692305,391,float(np.degrees(EPS)));b=site(VRAJA);ht=site(HASTINA)
    # Verify site adapter reduces exactly to old geometry at identical location.
    t=np.array([-477.49836078,-372.,-.02,0.,33.5,526.6]);assert np.allclose(m.loc(t),old.loc(t),atol=1e-10,rtol=0)
    assert np.allclose(m.hclock(t,'limb'),old.hclock(t,'limb'),atol=1e-10,rtol=0)
    assert np.allclose(m.solar_event(np.floor(t),True),old.solar_event(np.floor(t),True),atol=1e-10,rtol=0)
    mid=float(m.solar_event(0));k=brentq(lambda x:float(m.hclock(x,'limb')),mid-48/1440,mid+48/1440,xtol=2e-11,rtol=9e-16)
    ctrl,_=run(m,m,m,ht,k,full=False);assert ctrl['base']==26 and ctrl['elapsed']==18 and ctrl['exact']==6,ctrl
    rows=[];w=[]
    # Range chosen before evaluation, not optimized to get a branch.
    for lat in (27,29,31,33,35,37):
        for lon in (75,80,85,90):
            r,z=run(m,b,site((lat,lon)),ht,k);rows.append(r);w.extend(z)
            log.info('lat=%s lon=%s base=%s exact=%s old=%s reception=%s varana=%s',lat,lon,r['base'],r['exact'],r['branches'].get('old_native_death_varana'),r['branches'].get('fixed48_local_day_native'),r['branches'].get('fixed48_local_day_native_varana'))
    assert h==hashes()
    cols=sorted(set().union(*(r['counts'].keys() for r in rows)))
    csvwrite(OUT/'grid.csv',[{**{k:r[k] for k in ('lat','lon','B_lat','B_lon','base','elapsed','exact')},**{c:r['counts'].get(c,0) for c in cols},**{c+'_branches':','.join(map(str,r['branches'].get(c,[]))) for c in cols}} for r in rows])
    (OUT/'results.json').write_text(json.dumps(plain(dict(scope='frozen family 5, 24 illustrative sites, no global phase or continuous geography proof; K Mathura, B/D Vraja, P Himalaya grid, reception Hastinapura; constants unchanged; exact Phalguni cusp conditional',control=ctrl,site_coordinates=dict(K=MATHURA,B=VRAJA,Hastinapura=HASTINA),K_relative_day=k,hashes_before_after=h,rows=rows)),indent=2))
    (OUT/'witnesses.json').write_text(json.dumps(plain(w),indent=2));print('rows',len(rows),'witnesses',len(w));print('unions',{c:sorted(set().union(*(set(r['branches'].get(c,[])) for r in rows))) for c in cols})
if __name__=='__main__':main()
