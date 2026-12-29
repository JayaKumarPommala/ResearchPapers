"""Date linkage of variable-obliquity inversion, using the frozen dated V4 reference.
Calendar linkage conditional on native conventional origin; no birth year assumed.
"""
import csv,json,logging
from pathlib import Path
import numpy as np
from native_model import *
P=Path(__file__).resolve().parent
logging.basicConfig(level=logging.INFO,format='%(asctime)s %(message)s',handlers=[logging.StreamHandler(),logging.FileHandler(P/'pin.log',mode='w')]);log=logging.getLogger('pin')
DEG=np.pi/180;SR=np.sin(PHI);CR=np.cos(PHI)
KINDS=('geo','center','limb')
BODIES=('Sun','Moon','Mercury','Venus','Mars','Jupiter','Saturn','Rahu','Ketu')
TARGET=23.91590393529259   # earlier undated K6, reference only (not a constraint)
FIXED=EPS/DEG
class Dated(Native):
    def __init__(self,num,sg,days):
        super().__init__(num,sg);object.__setattr__(self,'days',np.asarray(days,dtype=np.float64))
    def mid(self,e):
        e=np.asarray(e)*DEG;t=self.days.copy()
        for _ in range(8):
            a=self.ayana(t);l=(self.lum(t,'Sun')+a)*DEG
            ra=np.arctan2(np.sin(l)*np.cos(e),np.cos(l))/DEG
            t=self.days+wrap(ra-self.mean(t,'Sun')-a-DLON)/360
        return t
    def geometry(self,e,t=None):
        e0=np.asarray(e)*DEG
        if t is None:t=self.mid(e)
        a=self.ayana(t);S=self.lum(t,'Sun');M=self.lum(t,'Moon');R=self.mean(t,'Rahu')
        ls=(S+a)*DEG;lm=(M+a)*DEG;b=4.5*self.sine(M-R)*DEG
        ra=np.arctan2(np.sin(ls)*np.cos(e0),np.cos(ls));th=self.theta(t)*DEG
        x=np.cos(b)*np.cos(lm);y=np.cos(b)*np.sin(lm)*np.cos(e0)-np.sin(b)*np.sin(e0);z=np.cos(b)*np.sin(lm)*np.sin(e0)+np.sin(b)*np.cos(e0)
        sh=np.clip(SR*z+CR*(x*np.cos(th)+y*np.sin(th)),-1,1);h=np.arcsin(sh)
        v=wrap(self.lum(t+.001,'Moon')-self.lum(t-.001,'Moon'))/.002/RATE['Moon']
        pa=np.sqrt(10)*1600/324000*v;top=np.arctan2(sh-pa,np.cos(h));limb=top+np.arcsin(np.clip(np.pi*480/324000*v,-1,1))
        X=CR*np.cos(th);Y=CR*np.sin(th)*np.cos(e0)+SR*np.sin(e0)
        asc=mod(np.arctan2(X,-Y)/DEG-a)
        return dict(t=t,Sun=S,Moon=M,Rahu=R,beta=b/DEG,ayana=a,elong=mod(M-S),yoga=mod(M+S),asc=asc,midres=wrap(th/DEG-ra/DEG-180),geo=h/DEG,center=top/DEG,limb=limb/DEG)
def heights(m,e):
    g=m.geometry(e);return np.stack([g[k] for k in KINDS],axis=1)
def write_rows(path,rows):
    if not rows:return
    with path.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(dict.fromkeys(k for r in rows for k in r)));w.writeheader();w.writerows(rows)
def scan(num,sg,dd):
    m=Dated(num,sg,dd)
    S=m.lum(dd,'Sun');M=m.lum(dd,'Moon')
    # Very broad prefilter, accommodates variable tilt; no old fixed tilt selection.
    en=inside(M,35,58+1/3)&inside(mod(M-S),259,281)
    d=dd[en];m=Dated(num,sg,d);log.info('%s sign %+d %d days %d nominal candidates',num,sg,len(dd),len(d))
    # Full positive nondegenerate geometric tilt domain. Sign-changing roots only.
    grid=np.r_[np.arange(0,90,.5),89.99999]
    br=[];last=heights(m,grid[0])
    for lo,hi in zip(grid[:-1],grid[1:]):
        now=heights(m,hi);ii,kk=np.where((last*now<=0)&(last!=now))
        if len(ii):br.append((ii,kk,np.full(len(ii),lo),np.full(len(ii),hi),last[ii,kk]))
        last=now
    if not br:return []
    ii,kk,lo,hi,fl=[np.concatenate([r[x] for r in br]) for x in range(5)];mm=Dated(num,sg,d[ii]);jj=np.arange(len(ii))
    for _ in range(32):
        e=(lo+hi)/2;f=heights(mm,e)[jj,kk];p=f*fl>0;lo=np.where(p,e,lo);fl=np.where(p,f,fl);hi=np.where(p,hi,e)
    e=(lo+hi)/2;g=mm.geometry(e);f=np.stack([g[k] for k in KINDS],axis=1)[jj,kk]
    plus=mm.geometry(e,g['t']+1/1440);minus=mm.geometry(e,g['t']-1/1440)
    slope=(np.stack([plus[k] for k in KINDS],axis=1)-np.stack([minus[k] for k in KINDS],axis=1))[jj,kk]/2
    core=inside(g['Moon'],40,53+1/3)&inside(g['elong'],264,276);asc=inside(g['asc'],30,60)
    yoga=inside(g['yoga'],173+1/3,186+2/3);wed=(d[ii]+4)%7==3
    good=core&asc&(slope>0)&(abs(f)<1e-7)&(abs(g['midres'])<1e-7)
    rows=[]
    for j in range(len(ii)):
        day=int(d[ii[j]]);t=float(g['t'][j]);y=1-julian(day)[0]
        row=dict(numerics=num,sign=sg,a=day,date=date(day),year=y,kind=KINDS[kk[j]],epsilon=float(e[j]),residual=float(f[j]),rise_slope=float(slope[j]),passes=bool(good[j]),core=bool(core[j]),passes_asc=bool(asc[j]),harshana=bool(yoga[j]),wed=bool(wed[j]),weekday=int((day+4)%7),years_before_kali=-t*REV['Sun']/D,**{k:float(v[j]) for k,v in g.items()})
        if good[j]:
            row['month_options']=str(m.months(t))
            for k in BODIES:row[k]=float(m.graha(t,k))
        rows.append(row)
    log.info('%s %+d roots %d asc+core %d near 22–25 %d full %d',num,sg,len(rows),int(sum(good)),int(sum(good&(e>=22)&(e<=25))),int(sum(good&(e>=22)&(e<=25)&yoga&wed)))
    return rows
def main():
    dd=np.arange(jdn(-4999,1,1)-EPOCH,jdn(-3098,1,1)-EPOCH,dtype=np.int64)
    rows=[]
    for num in ('table','smooth'):
        for sg in (-1,1):rows+=scan(num,sg,dd)
    write_rows(P/'all_roots.csv',rows)
    passed=[r for r in rows if r['passes']]
    full=[r for r in passed if r['wed'] and r['harshana'] and 22<=r['epsilon']<=25]
    write_rows(P/'feasible_22_25_full.csv',full)
    near=[r for r in passed if 22<=r['epsilon']<=25]
    write_rows(P/'feasible_22_25_core.csv',near)
    summary=[]
    for num in ('table','smooth'):
      for kind in KINDS:
        for window in [(5000,3100),(3500,3100),(3228,3227)]:
          a=[r for r in near if r['numerics']==num and r['kind']==kind and window[1]<=r['year']<=window[0]]
          f=[r for r in a if r['wed'] and r['harshana']]
          summary.append(dict(numerics=num,kind=kind,window=window,core_distinct_dates=len(set(r['date'] for r in a)),full_distinct_dates=len(set(r['date'] for r in f)),full=sorted(f,key=lambda r:abs(r['epsilon']-TARGET))))
    trad=[r for r in rows if r['year'] in (3227,3228) and r['core']]
    # Fixed referenced K6 epsilon used as sensitivity check only.
    # Compute real moonrise offset by bracketing ±6h around new midnight;
    # use previously broad possible dates (at nominal midnight).
    ctrl=[]
    for num in ('table','smooth'):
        for sg in (-1,1):
            m=Dated(num,sg,dd);S=m.lum(dd,'Sun');M=m.lum(dd,'Moon');keep=inside(M,34,59)&inside(mod(M-S),258,282);d=dd[keep];m=Dated(num,sg,d)
            for e in (TARGET,FIXED):
                g=m.geometry(e);t=g['t'];lo=t-.25;hi=t+.25
                ha=m.geometry(e,lo)['limb'];hb=m.geometry(e,hi)['limb'];br=(ha<=0)&(hb>=0)
                m1=Dated(num,sg,d[br]);lo=lo[br];hi=hi[br];t=t[br]
                for _ in range(32):
                    x=(lo+hi)/2;h=m1.geometry(e,x)['limb'];ok=h>=0;hi=np.where(ok,x,hi);lo=np.where(ok,lo,x)
                r=(lo+hi)/2;gr=m1.geometry(e,r);offset=(r-t)*1440
                gate=inside(gr['Moon'],40,53+1/3)&inside(gr['elong'],264,276)&inside(gr['asc'],30,60)&inside(gr['yoga'],173+1/3,186+2/3)&((d[br]+4)%7==3)
                for i in np.flatnonzero(gate&(abs(offset)<=48)):
                    day=int(d[br][i]);ctrl.append(dict(numerics=num,sign=sg,epsilon=e,date=date(day),year=1-julian(day)[0],rise_minus_mid_min=float(offset[i]),**{k:float(v[i]) for k,v in gr.items()}))
    write_rows(P/'fixed_tilt_sensitivity.csv',ctrl)
    (P/'results.json').write_text(json.dumps({'summary':summary,'traditional_core_roots':trad,'K6_fixed_closest':sorted([r for r in ctrl if r['numerics']=='table' and r['epsilon']==TARGET],key=lambda r:abs(r['rise_minus_mid_min']))[:10]},indent=2))
    for r in summary:
        if r['numerics']=='table' and r['kind']=='limb':log.info('summary %s count %d full %d dates %s',r['window'],r['core_distinct_dates'],r['full_distinct_dates'],[(x['date'],x['sign'],x['epsilon']) for x in r['full']])
    log.info('traditional core exact roots %s',[(r['date'],r['numerics'],r['sign'],r['kind'],r['epsilon'],r['passes_asc'],r['wed'],r['harshana']) for r in trad])
if __name__=='__main__':main()
