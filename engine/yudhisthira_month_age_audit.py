"""Revalidate retained branches with root-text month and age constraints.
Uses existing native SS phase, VJ and strict DBM. No epoch fitting, new
planetary constants, commentary-derived gate, or planetary kernel changes.
"""
import base64, csv, gzip, hashlib, json, logging, math, itertools
from collections import Counter
from pathlib import Path
import numpy as np
from location_linked_trajectory import DBM, V, SY, site, hashes, csvwrite, plain, mod
from yudhisthira_linked_event_audit import audit_projection, star
from grammar_linked_trajectory import ext
from functools import lru_cache
P=Path(__file__).resolve().parent
SRC=P/'derived'/'location_linked_trajectory'
OUT=P/'derived'/'yudhisthira_month_age_audit'
OUT.mkdir(exist_ok=True)
LOG=logging.getLogger('month_age')
LOG.setLevel(logging.INFO)
LUN=360/V.E
EVENTS={'Balarama':2,'Krishna':3,'Bhima':4,'Arjuna':5,'Hastinapura_reception':7,'Pandu_death':9,'Varanavata_departure':10}
def bounds(q,i,j): return list(q.bounds(i,j)[:2])
def clip(q, i,j,l,h,hop=False):
    z=q.copy();z.interval(i,j,l,h,False,hop);return z.close()==1
def fullmoon_month(l):
    # For the two tested full-moon mansions only; no universal month taxonomy.
    s=star(l)
    return {'Pūrva Āṣāḍhā':'Ashadha','Uttara Āṣāḍhā':'Ashadha','Śravaṇa':'Shravana'}.get(s,s)
@lru_cache(maxsize=32)
def karttika_windows(lo,hi):
    # Narrow month-naming sensitivity: full Moon in Krittika. The tithi
    # is the entire [168,180) window; no sunrise or exact full moon lock.
    m=site((29.16,78.02));f=m.phase_event(lo,180);out=[]
    while f<=hi+3:
        if 80/3<=float(m.lum(f,'Moon'))<40:
            a=m.phase_event(f,168,forward=False)
            if a<hi and f>lo:out.append((max(a,lo),min(f,hi)))
        f=m.phase_event(f+1e-7,180,strict=True)
    return tuple(out)
def later_karttika(q, yr, years, extra):
    # ONLY sensitivity: V->first accession sequential text durations
    # (with or without lac-house year), followed by CE's 15 years.
    # 12 lunations for two six-month periods. No other travel time
    # assumed; extra allows an additional completed-year band.
    d=years*yr+12*LUN
    lo,hi=bounds(q,0,10);v0,v1=bounds(q,6,10)
    solutions=[];joint=[]
    for a,b in karttika_windows(lo+d,hi+d+extra):
        z=ext(q);z.interval(10,11,d,d+extra,False,False);z.interval(0,11,a,b)
        if z.close()!=1:continue
        solutions.append(bounds(z,1,11))
        for l,u,k in V.phases(v0+d,v1+d+extra,168,180):
            if not 80/3<=float(V.lon((k+.5)*LUN,V.M))<40:continue
            zz=z.copy();zz.interval(6,11,l,u)
            if zz.close()==1:joint.append(bounds(zz,1,11))
    def envelope(x):return [min(a[0] for a in x),max(a[1] for a in x)] if x else None
    return envelope(solutions),envelope(joint)
def main():
    LOG.addHandler(logging.FileHandler(OUT/'audit.log',mode='w',encoding='utf8'))
    h=hashes()
    raw_path=SRC/'witnesses.json'
    raw=raw_path.read_bytes() if raw_path.exists() else gzip.decompress(base64.b64decode(''.join(p.read_text() for p in sorted(SRC.glob('witnesses.json.gz.b64.part*')))))
    assert hashlib.sha256(raw).hexdigest()==json.loads((SRC/'archive_manifest.json').read_text())['uncompressed_sha256']
    ww=[r for r in json.loads(raw) if r['tag']=='fixed48_local_day_native_varana']
    assert len(ww)==192
    projection=audit_projection(ww)
    sr=Path(P.parent/'research'/'Complete_Sanskrit_Verse_Ledger.csv')
    corpus=list(csv.DictReader(sr.open(encoding='utf8')))
    assert len(corpus)==4179
    # Record full corpus hit positions for manual root-context review, rather
    # than presenting a narrow lexical match as an independently dated event.
    terms=('yudhiṣṭhir','dharmarāj','dharmaputr','dharmasut','dharmāj','dharmaj')
    markers=('māsa','māsi','āṣāḍh','śrāvaṇ','āśvin','āśvayuj','varṣ','saṃvatsar','abd','āyu','vayas','janma','jāta','jajñ','sūṣ','suṣ')
    hits=[]
    for i,r in enumerate(corpus):
        if any(t in r['root_text'] for t in terms):
            # half-verse records: use surrounding two records within same range
            context=' / '.join(corpus[j]['root_text'] for j in range(max(i-2,0),min(i+3,len(corpus))) if corpus[j]['range']==r['range'])
            if any(t in context for t in markers):hits.append(dict(**r,local_context=context))
    csvwrite(OUT/'corpus_hits.csv',hits)
    rows=[]
    for r in ww:
        q=DBM(q=r['matrix'],o=r['open']);assert q.close()==1
        m=site((r['lat'],r['lon']))
        y0,y1=bounds(q,0,1);assert y1-y0<1e-7
        y=(y0+y1)/2
        # Native true longitude at modeled following full moon.
        f=float(m.phase_event(y,180));fm=float(m.lum(f,'Moon'))
        assert f>y and float(m.ph(y))<180
        # Enumerate all possible Lagadha lunation indices given correlated
        # origin-to-birth bounds, then use exact DBM intersections.
        v0,v1=bounds(q,6,1);vf=[]
        for k in range(math.floor(v0/LUN)-1,math.floor(v1/LUN)+2):
            if clip(q,6,1,k*LUN,(k+.5)*LUN,True):
                d=(k+.5)*LUN;l=float(V.lon(d,V.M));vf.append((k,l,fullmoon_month(l)))
        assert vf and len(vf)==1 and vf[0][0]*LUN<=v0+1e-9 and v1<=(vf[0][0]+.5)*LUN+1e-9
        row=dict(branch=r['branch'],lat=r['lat'],lon=r['lon'],mode=r['mode'],inherited_month_mode=r['month'],
                 native_sun=float(m.lum(y,'Sun')),native_moon=float(m.lum(y,'Moon')),native_elongation=float(m.ph(y)),
                 native_fullmoon_longitude=fm,native_fullmoon_month=fullmoon_month(fm),
                 vj_fullmoon_months=sorted(set(v[2] for v in vf)),vj_fullmoon_lon_range=[min(v[1] for v in vf),max(v[1] for v in vf)],
                 native_solar_sign=int(float(m.lum(y,'Sun'))//30),
                 vj_mean_solar_signs=[k%12 for k in range(math.floor((V.S0+V.S*v0)/30),math.floor((V.S0+V.S*v1)/30)+1)])
        for n,j in EVENTS.items():row[n+'_age_days']=bounds(q,1,j)
        # Lexical distinction: -abda compounds versus ordinal pañcadaśe and
        # caturdaśe. Test every completed/running interpretation on existing
        # cells, never modify the original age convention.
        for unit,yr in [('VJ',366),('SS',SY)]:
            for modes in itertools.product(('completed','running'),repeat=3):
                z=q.copy()
                for i,a,mode in zip((1,4,5),(16,15,14),modes):
                    low=a-(mode=='running')
                    z.interval(i,7,low*yr,(low+1)*yr,False,True)
                row['age_'+unit+'_'+'_'.join(modes)]=z.close()==1
            row['exact_Y16_'+unit]=clip(q,1,7,16*yr,16*yr)
            row['exact_RV13_'+unit]=clip(q,7,10,13*yr,13*yr)
        # Independent Devi Bhagavata 2.6.54,58: nominal annual cadence.
        # Recheck VJ fixed year boundaries with all three births simultaneously.
        ok=False
        for n in range(math.floor(v0/366)-1,math.floor(v1/366)+2):
            z=q.copy()
            for i,o in [(1,0),(4,1),(5,2)]:z.interval(6,i,(n+o)*366,(n+o+1)*366)
            ok|=z.close()==1
        row['Devi_nominal_VJ_year_cadence']=bool(ok)
        # Linked Kārtika event: CE 15.1.6, 15.21.1-3, Appendix I 67.52-56.
        for label,yr in [('VJ',366),('SS',SY)]:
            for years in (57,58):
                for flex in (False,True):
                    key=f'Karttika_{label}_{years}yr_'+('band' if flex else 'exact')
                    n,j=later_karttika(q,yr,years,yr if flex else 0)
                    row[key+'_native']=n is not None;row[key+'_joint']=j is not None
                    row[key+'_native_age_days']=n;row[key+'_joint_age_days']=j
        rows.append(row)
    csvwrite(OUT/'cells.csv',rows)
    summaries={}
    for b in (2,3):
        a=[r for r in rows if r['branch']==b]
        d={'cells':len(a),'native_fullmoon_months':sorted({r['native_fullmoon_month'] for r in a}),
           'vj_fullmoon_months':sorted({v for r in a for v in r['vj_fullmoon_months']}),
           'native_fullmoon_lon_range':[min(r['native_fullmoon_longitude'] for r in a),max(r['native_fullmoon_longitude'] for r in a)],
           'vj_fullmoon_lon_range':[min(r['vj_fullmoon_lon_range'][0] for r in a),max(r['vj_fullmoon_lon_range'][1] for r in a)],
           'native_solar_signs':sorted({r['native_solar_sign'] for r in a}),'vj_solar_signs':sorted({v for r in a for v in r['vj_mean_solar_signs']})}
        d['ages']={n:[min(r[n+'_age_days'][0] for r in a),max(r[n+'_age_days'][1] for r in a)] for n in EVENTS}
        d['gates']={k:sum(r[k] for r in a) for k,v in a[0].items() if isinstance(v,bool)}
        d['karttika_ages']={}
        for k in a[0]:
            if k.startswith('Karttika_') and k.endswith('_age_days'):
                vv=[r[k] for r in a if r[k] is not None]
                d['karttika_ages'][k]=[min(v[0] for v in vv),max(v[1] for v in vv)] if vv else None
        d['hypothetical_natal_months']={month:sum(r['native_fullmoon_month']==month and month in r['vj_fullmoon_months'] for r in a) for month in ['Ashadha','Shravana']}
        summaries[b]=d
        LOG.info('branch %s: %s',b,d)
    precision={}
    for n in EVENTS:
        a,b=(summaries[i]['ages'][n] for i in (2,3))
        gap=max(a[0]-b[1],b[0]-a[1],0)
        overlap=max(min(a[1],b[1])-max(a[0],b[0]),0)
        precision[n]={'disjoint_gap_days':gap,'overlap_days':overlap,'sufficient_symmetric_uncertainty_lt_days':gap/2 if gap else None}
    # 15 vs 18 post-reign durations: independent text conflict, not a birth-age
    # observation. Compare exact periods and one-year completed bands on both clocks.
    conflicts={}
    for label,yr in [('VJ',366),('SS',SY)]:
        conflicts[label]={'exact_delta_days':3*yr,'completed_band_gap_days':2*yr}
    assert hashes()==h
    result={'scope':'192 retained correlated cells; root-text discovery audit, not global rescan or complete manuscript collation','corpus_records':len(corpus),'lexical_context_hits':len(hits),'branch_projection':projection,'branches':summaries,'age_precision':precision,'postwar_duration_conflict':conflicts,'kernel_hashes':h,'no_new_hard_gate':True}
    (OUT/'results.json').write_text(json.dumps(plain(result),ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    print(json.dumps(plain(result),ensure_ascii=False,indent=2))
if __name__=='__main__':main()
