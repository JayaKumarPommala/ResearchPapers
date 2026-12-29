"""Postprocess actual location-linked DBM cells; no astronomical kernel changes."""
import json,gzip,base64
from pathlib import Path
from collections import Counter
from hashlib import sha256
import numpy as np
from location_linked_trajectory import site,HASTINA,MATHURA,VRAJA,dawn_dusk,DBM,inside,SY,V,wrap,plain,OUT,csvwrite,make_base,run

def main():
    # Inputs produced by the location solver, or restored by decoding archive.
    raw=OUT/'witnesses.json'
    w=json.loads(raw.read_text() if raw.exists() else gzip.decompress(base64.b64decode(''.join(p.read_text() for p in sorted(OUT.glob('witnesses.json.gz.b64.part*'))))))
    ht=site(HASTINA);counts=Counter();found=[]
    for r in w:
        if r['tag'] not in ('fixed48_local_day_native','fixed48_local_day_native_varana'):continue
        q=DBM(q=np.array(r['matrix']),o=np.array(r['open']));assert q.close()==1
        key=(r['lat'],r['lon'],r['branch']);counts[(*key,'input')]+=1
        if r['tag']=='fixed48_local_day_native':
            # Purna caturdashe varshe narrowly tested in inherited anniversary bracket.
            t=q.copy();t.interval(5,9,14*SY,14*366,False,False)
            if t.close()==1:counts[(*key,'tight_14th_year')]+=1
            continue
        idx=len(q.q)-1;assert idx==10
        lo,hi,*_=q.bounds(0,idx)
        days=np.arange(np.floor(lo)-1,np.ceil(hi)+1);ds,ss=dawn_dusk(ht,days);ns,_=dawn_dusk(ht,days+1)
        for d,s,n in zip(ds,ss,ns):
            z=q.copy();z.interval(0,idx,d,s)
            if z.close()==1:counts[(*key,'daylight_departure')]+=1
            # Departure still needs native Rohini/eighth tithi (already in q),
            # now also bright eighth tithi at that day's sunrise.
            if not inside(ht.ph(d),84,96):continue
            z=q.copy();z.interval(0,idx,d,n)
            if z.close()!=1:continue
            counts[(*key,'sunrise_ashtami')]+=1
            if inside(ht.lum(d,'Moon'),40,53+1/3):counts[(*key,'sunrise_both')]+=1
            x=z.witness();assert x is not None
            # Only for diagnostic: require both calendars to label sunrise eighth.
            if inside((V.E*(d-x[6]))%360,84,96):counts[(*key,'sunrise_both_clocks_witness')]+=1
            found.append(dict(lat=r['lat'],lon=r['lon'],branch=r['branch'],mode=r['mode'],daylight_departure=bool(d<=x[idx]<s),sunrise_phase=float(ht.ph(d)),sunrise_moon=float(ht.lum(d,'Moon')),VJ_sunrise_phase=float((V.E*(d-x[6]))%360),departure_hours=float(ht.loc(x[idx])[0]),relative_departure_from_reception=x[idx]-x[7],bounds=z.bounds(0,idx)[:2]))
    # Independent check that the reception time constraint did not alter geocentric states.
    m=site(MATHURA);b=site(VRAJA);test=np.array([-500,-372,-.01,33.,526.,6000.])
    for x in (b,ht,site((31,80)),site((37,90))):
        for body in ('Sun','Moon','Mars','Mercury','Jupiter','Venus','Saturn','Rahu','Ketu'):
            assert np.array_equal(x.graha(test,body),m.graha(test,body))
    cols=['input','tight_14th_year','daylight_departure','sunrise_ashtami','sunrise_both','sunrise_both_clocks_witness']
    rows=[dict(lat=lat,lon=lon,branch=branch,**{c:counts[(lat,lon,branch,c)] for c in cols}) for lat,lon,branch in sorted({k[:3] for k in counts})]
    csvwrite(OUT/'departure_sensitivity.csv',rows)
    totals={c:dict(cells=sum(r[c] for r in rows),sites=len({(r['lat'],r['lon']) for r in rows if r[c]}),branches=sorted({r['branch'] for r in rows if r[c]})) for c in cols}
    (OUT/'departure_results.json').write_text(json.dumps(plain(dict(totals=totals,witnesses=found)),indent=2));print(totals)
    result=json.loads((OUT/'results.json').read_text());k=result['K_relative_day'];by_site={(r['lat'],r['lon']):r for r in result['rows']}
    corners=[]
    for coords in ((27,75),(37,90)):
        coarse=make_base(m,b,site(coords),k,'A',Counter(),1.)
        assert len(coarse)==by_site[coords]['base']
        corners.append(dict(coords=coords,base_1min=len(coarse),base_quartermin=by_site[coords]['base']))
    alt,_=run(m,m,site((31,80)),ht,k,full=False)
    (OUT/'regression.json').write_text(json.dumps(plain(dict(per_body_geocentric_identity=True,partition_corners=corners,Mathura_B_sensitivity=alt)),indent=2))
    # Reproducible compressed ASCII archive of every DBM cell, source as written
    # by main (lossless roundtrip), to avoid committing 5+ MB of pretty JSON.
    if raw.exists():
        packed=base64.b64encode(gzip.compress(raw.read_bytes(),mtime=0)).decode()
        assert gzip.decompress(base64.b64decode(packed))==raw.read_bytes()
        for i,start in enumerate(range(0,len(packed),48000)):
            (OUT/f'witnesses.json.gz.b64.part{i:02d}').write_text(packed[start:start+48000])
        (OUT/'archive_manifest.json').write_text(json.dumps(dict(records=len(w),uncompressed_sha256=sha256(raw.read_bytes()).hexdigest(),uncompressed_bytes=len(raw.read_bytes()),parts=len(list(OUT.glob('witnesses.json.gz.b64.part*')))),indent=2))
if __name__=='__main__':main()
