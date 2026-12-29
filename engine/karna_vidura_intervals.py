"""Extend the existing frozen phase cells; use its DBM, unchanged native constants.
Each witness tradition is separate. Numerical bounds called sensitivities are NOT
claimed observed durations. No absolute epoch, no planetary fit/calibration.
"""
import base64,csv,gzip,hashlib,json,logging
from collections import defaultdict
from pathlib import Path
import numpy as np
from dbm import DBM
import vj as V
from native_model import D,REV
P=Path(__file__).resolve().parent
src=P/'derived/location_linked_trajectory'
out=P/'derived/karna_vidura_intervals';out.mkdir(exist_ok=True)
logging.basicConfig(filename=out/'audit.log',filemode='w',level=logging.INFO,format='%(message)s')
raw=gzip.decompress(base64.b64decode(''.join(p.read_text() for p in sorted(src.glob('witnesses.json.gz.b64.part*')))))
assert hashlib.sha256(raw).hexdigest()==json.loads((src/'archive_manifest.json').read_text())['uncompressed_sha256']
records=[r for r in json.loads(raw) if r['tag']=='fixed48_local_day_native_varana']
assert len(records)==192
Y=1; FVAR=10
YEAR={'VJ':V.Y,'SS':D/REV['Sun']}
SYN={'VJ':360/V.E,'SS':D/(REV['Moon']-REV['Sun'])}
def ext(q,n):
    old=len(q.q);z=DBM(old+n);z.q[:old,:old]=q.q;z.o[:old,:old]=q.o
    return z
def before(q,*seq):
    for a,b in zip(seq,seq[1:]):q.add(b,a,0.,True)
def report_bounds(q,i,j):
    lo,hi,lop,hop=q.bounds(i,j)
    return [float(lo) if np.isfinite(lo) else None,float(hi) if np.isfinite(hi) else None,lop,hop]
def fixed(q,i,j,d):q.interval(i,j,d,d,False,False)
def unchanged(q,z):
    n=len(q.q)
    return bool(np.allclose(q.q,z.q[:n,:n],rtol=0,atol=1e-8) and np.array_equal(q.o,z.o[:n,:n]))
def scenario(q,kind,clock,gap=None,month='synodic'):
    yr=YEAR[clock]; old=len(q.q)
    # X birth, M formal marriage, N Madri marriage, P departure, R return,
    # F forest entry, C Y conception; optional G Gandhari conception.
    if kind in ('CE','App61'):
        z=ext(q,8);X,M,N,P,R,F,C,G=range(old,old+8)
        before(z,X,M,N,P,R,F,C,Y)
        # CE 1.114.1 Gandhari one year pregnant at Dharma invocation.
        fixed(z,G,C,yr)
        if kind=='App61':z.interval(N,P,29,31,False,False)
    elif kind=='Devaprabha':
        z=ext(q,8);K,X,M,VM,N,G,C,S=range(old,old+8)
        before(z,K,X,M,VM,N,G,C,Y) # 1.549–591; 2.1–19
        # Entire six-season circuit is not an exact anniversary.
        z.interval(N,S,5*yr/6,7*yr/6,False,False)
        before(z,S,G)
        mm={'synodic':SYN[clock],'civil':30.,'solar':yr/12}[month]
        fixed(z,K,X,9*mm)
    elif kind=='Vidura_core':
        z=ext(q,4);X,M,N,P=range(old,old+4)
        # Vidura birth, Varana, war, forestry merger; event ages not given.
        before(z,X,Y,FVAR,M,N,P)
        return z,X,None
    elif kind=='Vidura_100_conditional':
        z=ext(q,2);X,P=range(old,old+2)
        before(z,X,Y,FVAR,P)
        fixed(z,X,P,100*yr)
        z.interval(Y,P,87*yr,88*yr,False,False)
        return z,X,None
    elif kind=='forced_cross_corpus':
        z=ext(q,5);X,W,F,YAD,RET=range(old,old+5)
        before(z,X,Y,FVAR,W)
        z.interval(W,F,15*yr,16*yr,False,False)
        z.interval(W,YAD,35*yr,36*yr,False,False)
        before(z,YAD,RET,F)
        return z,X,None
    else:raise ValueError(kind)
    if gap is not None:fixed(z,X,M,gap)
    return z,X,M
rows=[]; summary=defaultdict(lambda:dict(tested=0,pass_count=0,rejected=0,projection_unchanged=0))
ages=defaultdict(list)
for i,r in enumerate(records):
    q=DBM(q=r['matrix'],o=r['open']);assert q.close()==1
    assert q.witness() is not None
    for clock in YEAR:
        specs=[('CE',None,'synodic'),('App61',None,'synodic'),('Vidura_core',None,'synodic'),('Vidura_100_conditional',None,'synodic'),('forced_cross_corpus',None,'synodic')]
        specs += [('Devaprabha',None,month) for month in ('synodic','civil','solar')]
        specs += [(kind,gap,'synodic') for kind in ('CE','App61','Devaprabha') for gap in (.25,1,7,30,90,180,365,730)]
        for kind,gap,month in specs:
            z,X,M=scenario(q,kind,clock,gap,month)
            status=z.close();same=status==1 and unchanged(q,z)
            group='|'.join([str(r['branch']),clock,kind,month,'free' if gap is None else str(gap)])
            s=summary[group];s['tested']+=1;s['pass_count']+=int(status==1);s['rejected']+=int(status!=1);s['projection_unchanged']+=int(same)
            if kind=='forced_cross_corpus':assert status==0
            else:assert status==1 and same,(kind,clock,i,status,same)
            row=dict(cell=i,branch=r['branch'],clock=clock,scenario=kind,month=month,gap_test=gap,status=status,projection_unchanged=same)
            if status==1:
                row['birth_to_Y']=report_bounds(z,X,Y)
                if M is not None:row['birth_to_marriage']=report_bounds(z,X,M)
                else:row['birth_to_varana']=report_bounds(z,X,FVAR)
                if kind=='Vidura_100_conditional':ages[(r['branch'],clock)].append(row['birth_to_varana'][:2])
            rows.append(row)
            logging.info('%s cell=%d status=%d projection=%s %s',group,i,status,same,str(row))
result={'archive_sha256':hashlib.sha256(raw).hexdigest(),'cells':len(records),
        'native_kernels_sha256':{f:hashlib.sha256((P/f).read_bytes()).hexdigest() for f in ['native_model.py','phase_model.py','variable_phase.py','vj.py','dbm.py','chronology.py']},
        'year_days':YEAR,'nine_month_days':{c:{'synodic':9*SYN[c],'civil':270,'solar':9*YEAR[c]/12} for c in YEAR},
        'scenario_notes':{'App61':'30 counted nights modeled as broad 29–31 day sensitivity; not exact birth-to-marriage duration','Devaprabha':'5/6–7/6 of year sensitivity for complete season circuit; 9 months conception-to-birth; no definite Y gestation. Chronology only; full text natal Tuesday fails both under inherited weekday convention.','Vidura_100_conditional':'100 curse years interpreted as lifespan and 87–88 Y age at merger only as conditional sensitivity','forced_cross_corpus':'same postwar forest departure before 16 elapsed years and after Yadu death in 36th year: impossible; not a branch-specific rejection'},
        'summary':dict(summary),'rows':len(rows),'conditional_vidura_age_at_varana_days':{f'B{b}|{c}':[min(x[0] for x in rr),max(x[1] for x in rr)] for (b,c),rr in ages.items()},
        'conclusion':'All 192 original cells retain identical projected bounds for all individually feasible packages. Forced late-event synchronization contradicts both. No unique branch.'}
(out/'results.json').write_text(json.dumps(result,indent=2)+'\n')
with (out/'cells.csv').open('w',newline='') as f:
    keys=['cell','branch','clock','scenario','month','gap_test','status','projection_unchanged','birth_to_Y','birth_to_marriage','birth_to_varana']
    w=csv.DictWriter(f,fieldnames=keys);w.writeheader();w.writerows(rows)
print(json.dumps({k:v for k,v in result.items() if k!='summary'},indent=2))
