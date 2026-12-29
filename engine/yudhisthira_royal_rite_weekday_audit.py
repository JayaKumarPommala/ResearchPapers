"""Independent natal weekday witness (Devaprabha, Pāṇḍavacarita 2.26–27).
Replay frozen SS/VJ cells. Neither epoch search nor planetary recalibration.
"""
import base64,gzip,hashlib,json,math,logging
from pathlib import Path
from collections import Counter,defaultdict
import numpy as np
from scipy.optimize import brentq
from location_linked_trajectory import (site,SitePhase,MATHURA,VRAJA,HASTINA,dawn_dusk,make_base,local_day_death,reception,label,hashes,EPS,DBM,exactA,sister,later_varanavata,V,csvwrite,plain)
from native_model import inside
P=Path(__file__).resolve().parent
OUT=P/'derived'/'yudhisthira_royal_rite_weekday_audit';OUT.mkdir(exist_ok=True)
SRC=P/'derived'/'location_linked_trajectory'
DAYS=('Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday')
EX={'Sun':0,'Moon':1,'Mars':9,'Mercury':5,'Jupiter':3,'Venus':11,'Saturn':6}
LOG=logging.getLogger('royal_rite')
def weekday(m,t):
    # noon of indexed local day d; day 0 starts at morning AFTER K's
    # nominal midnight, so prior sunrise day -1 is the inherited Wed.
    d=math.floor(t)
    dawn,dusk=dawn_dusk(m,[d])
    assert float(dawn[0])<t<float(dusk[0])
    return (m.weekday()+d+1)%7
def natal(m,q):
    y0,y1,*_=q.bounds(0,1);assert abs(y1-y0)<1e-8
    y=(y0+y1)/2
    t=weekday(m,y)
    g={k:float(m.graha(y,k)) for k in EX}
    g.update(Rahu=float(m.graha(y,'Rahu')),Ketu=float(m.graha(y,'Ketu')))
    s=float(m.loc(y)[1]);u=[k for k,n in EX.items() if int(g[k]//30)==n]
    return dict(Y_noon=y,local_day=math.floor(y),weekday=DAYS[t],
                Tuesday=t==2,moon_Jyeshtha=bool(inside(g['Moon'],226+2/3,240)),
                moon_Vrscika=bool(inside(g['Moon'],210,240)),
                ascendant=s,ascendant_Vrscika=bool(inside(s,210,240)),
                exalted_sign_grahas=u,exalted_count=len(u),
                planet_longitudes=g)
def main():
    LOG.setLevel(logging.INFO)
    LOG.addHandler(logging.FileHandler(OUT/'audit.log',mode='w',encoding='utf8'))
    before=hashes()
    raw=(SRC/'witnesses.json').read_bytes() if (SRC/'witnesses.json').exists() else gzip.decompress(base64.b64decode(''.join(p.read_text() for p in sorted(SRC.glob('witnesses.json.gz.b64.part*')))))
    assert hashlib.sha256(raw).hexdigest()==json.loads((SRC/'archive_manifest.json').read_text())['uncompressed_sha256']
    w=json.loads(raw)
    rows=[]
    for r in w:
        if r['tag']!='fixed48_local_day_native_varana':continue
        q=DBM(q=r['matrix'],o=r['open']);assert q.close()==1
        m=site((r['lat'],r['lon']))
        row={k:r[k] for k in ('lat','lon','branch','month','mode')}
        row.update(natal(m,q));rows.append(row)
    assert len(rows)==192
    csvwrite(OUT/'retained_cells.csv',rows)
    retained={}
    for b in (2,3):
        x=[r for r in rows if r['branch']==b]
        retained[b]=dict(cells=len(x),weekday_counts=dict(Counter(r['weekday'] for r in x)),
            Tuesday=sum(r['Tuesday'] for r in x),
            moon_Jyeshtha=sum(r['moon_Jyeshtha'] for r in x),
            moon_Vrscika=sum(r['moon_Vrscika'] for r in x),
            asc_Vrscika=sum(r['ascendant_Vrscika'] for r in x),
            exalted_sets=sorted({tuple(r['exalted_sign_grahas']) for r in x}),
            asc_range=[min(r['ascendant'] for r in x),max(r['ascendant'] for r in x)])
    print('Retained',retained,flush=True)
    fams=[r for r in json.loads((P/'derived'/'appendix_exaltation_audit'/'results.json').read_text())['families'] if r['conditional_combos']]
    assert len(fams)==11
    scan=[];detail=[]
    for f in fams:
        slow,sign,anchor=map(int,f['seed'].split(':'));combo=f['conditional_combos'][0]
        def S(c):return SitePhase('table',sign,anchor,slow,float(np.degrees(EPS)),*c)
        m=S(MATHURA);b=S(VRAJA);p=S((31,80));ht=S(HASTINA)
        assert m.weekday()==3
        mid=float(m.solar_event(0))
        k=brentq(lambda x:float(m.hclock(x,'limb')),mid-48/1440,mid+48/1440,xtol=2e-11,rtol=9e-16)
        ss9=float(m.phase_event(k,276));ss10=float(m.phase_event(k,288));ds,ss=dawn_dusk(m,[-1,0]);dv,sv=dawn_dusk(b,[-1,0]);dawn=min(ds[1],dv[1]);mu=min(ds[1]-ss[0],dv[1]-sv[0])/15
        st=Counter();base=make_base(m,b,p,k,combo,st,.25);count=Counter()
        for typ,pak,mode,ki,q in base:
            n=natal(p,q);count['base']+=1
            if not n['Tuesday']:continue
            count['Tuesday_base']+=1
            for subtype,cap in [('night',None),('elapsed',mu)]:
                z=sister(m,q,k,ki,ss9,ss10,dawn,cap)
                if z is None:continue
                count['Tuesday_'+subtype]+=1
                for a in exactA(m,z,st):
                    count['Tuesday_'+subtype+'_exactA']+=1
                    if subtype!='elapsed':continue
                    row=dict(family=f['family'],seed=f['seed'],branch=label(a,p),month=typ,mode=mode,**n)
                    row['Y_to_B_days']=list(a.bounds(1,2)[:2])
                    row['Y_to_K_days']=list(a.bounds(1,3)[:2])
                    row['Y_to_H_days']=list(a.bounds(1,4)[:2])
                    row['Y_to_A_days']=list(a.bounds(1,5)[:2])
                    row['Y_to_reception_possible_days']=list(a.bounds(1,7)[:2])
                    for star in ('native','VJ','none'):
                        late=local_day_death(m,p,ht,a,star)
                        row[star+'_late']=len(late)
                        inc=0;var=0
                        for z0 in late:
                            for ar in reception(ht,z0,'fixed48'):
                                inc+=1
                                for tag,v in later_varanavata(m,ar,typ,(13*366,14*(1577917828/4320000)),'native',st):
                                    var+=tag=='bright'
                        row[star+'_late_fixed48']=inc;row[star+'_late_fixed48_varana']=var
                        count['Tuesday_elapsed_exactA_'+star+'_late_fixed48']+=inc
                        count['Tuesday_elapsed_exactA_'+star+'_late_fixed48_varana']+=var
                    detail.append(row)
        keys=['base','Tuesday_base','Tuesday_night','Tuesday_night_exactA','Tuesday_elapsed','Tuesday_elapsed_exactA']+[f'Tuesday_elapsed_exactA_{s}_late_fixed48{v}' for s in ('native','VJ','none') for v in ('','_varana')]
        row=dict(family=f['family'],seed=f['seed'],combo=combo,**{k:count[k] for k in keys})
        scan.append(row);LOG.info('family %s: %s',f['family'],row);print(row,flush=True)
    csvwrite(OUT/'reopened_families.csv',scan)
    csvwrite(OUT/'Tuesday_exactA_cells.csv',detail)
    assert before==hashes()
    (OUT/'results.json').write_text(json.dumps(plain(dict(scope='192 retained geographic cells plus all 11 previously retained phase IDs at 31N 80E; not a global search',retained=retained,reopened=scan,Tuesday_exactA=detail,kernel_hashes=before)),ensure_ascii=False,indent=2)+'\n')
if __name__=='__main__':main()
