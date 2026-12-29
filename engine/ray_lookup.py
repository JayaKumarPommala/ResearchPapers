"""Symbolic Earth/graha/star angular lookup; not a new ephemeris.
Native star dhruvaka/vikshepa is explicitly distinguished from ecliptic coordinates.
"""
import math
NAKS=['Ashvini','Bharani','Krittika','Rohini','Mrigashiras','Ardra','Punarvasu','Pushya','Ashlesha','Magha','Purva Phalguni','Uttara Phalguni','Hasta','Chitra','Svati','Vishakha','Anuradha','Jyeshtha','Mula','Purvashadha','Uttarashadha','Shravana','Dhanishtha','Shatabhisha','Purva Bhadrapada','Uttara Bhadrapada','Revati']
SV=[48,40,65,57,58,4,78,76,14,54,64,50,60,40,74,78,64,14,6,4]
STAR={n:i*40/3+v/6 for i,(n,v) in enumerate(zip(NAKS,SV))}
STAR.update(Uttarashadha=260.,Abhijit=266+2/3,Shravana=280.,Dhanishtha=290.)
for i,v in enumerate([80,36,22,79],23):STAR[NAKS[i]]=i*40/3+v/6
VIK={'Rohini':-5.,'Magha':0.,'Shravana':30.}
BODIES=('Sun','Moon','Mercury','Venus','Mars','Jupiter','Saturn','Rahu','Ketu')
def wrap(x):return (x+180)%360-180
def xyz(l,b,r):
    l,b=math.radians(l),math.radians(b)
    return [r*math.cos(b)*math.cos(l),r*math.cos(b)*math.sin(l),r*math.sin(b)]
def lookup(body,longitude,latitude,positions):
    l=float(longitude)%360;b=None if latitude is None else float(latitude)
    if b is not None and not -90<=b<=90:raise ValueError('invalid latitude')
    east=sorted(((float(v)-l)%360,k) for k,v in positions.items() if k!=body and v is not None)
    west=sorted(((l-float(v))%360,k) for k,v in positions.items() if k!=body and v is not None)
    i=min(int(l*3/40),26);pa=min(int((l-i*40/3)*3/10)+1,4)
    near=sorted((abs(wrap(a-l)),k,a) for k,a in STAR.items())[:3]
    def neighbors(v):return [dict(body=k,delta_longitude=d) for d,k in v]
    e,w=neighbors(east),neighbors(west)
    return dict(body=body,longitude=l,latitude=b,sector=NAKS[i],pada=pa,
       ray=None if b is None else dict(earth=[0,0,0],middle=xyz(l,b,1),outer=xyz(l,b,2),radii='schematic, not physical distances'),
       nearest_east=e[0] if e else None,nearest_west=w[0] if w else None,
       adjacent_east=e,adjacent_west=w,
       nearest_star_longitude_proxies=[dict(name=k,dhruvaka=a,delta_longitude=d,native_vikshepa=VIK.get(k)) for d,k,a in near],
       other_graha_latitudes='not computed; longitude-only ordering')
def ray_lookup(m,t,body,observed_longitude=None,observed_latitude=None):
    vals={k:float(m.graha(t,k)) for k in BODIES}
    l=vals[body]
    b=0. if body=='Sun' else (float(4.5*m.sine(l-m.mean(t,'Rahu'))) if body=='Moon' else None)
    r=lookup(body,l if observed_longitude is None else observed_longitude,
       b if observed_latitude is None and observed_longitude is None else observed_latitude,vals)
    r['model_anchor_longitude']=l
    r['anchor_residual_deg']=None if observed_longitude is None else wrap(l-float(observed_longitude))
    return r
if __name__=='__main__':
    r=lookup('Mars',359,None,{'Mars':359,'Sun':1,'Venus':350})
    assert r['nearest_east']['body']=='Sun' and r['nearest_west']['body']=='Venus' and r['ray'] is None
    r=lookup('Sun',0,0,{'Moon':180})
    assert r['ray']['outer']==[2,0,0]
    assert lookup('Moon',40,1,{})['sector']=='Rohini'
    print('ray lookup tests passed')
