"""Run with Python 3.9+ from any directory. Works offline, no packages needed."""
from pathlib import Path
from decimal import Decimal as D
import csv, hashlib, itertools, math, statistics
from bisect import bisect_left
ROOT = Path(__file__).resolve().parent
def read_rows(file):
    with (ROOT/file).open(encoding='utf-8', newline='') as stream:
        return list(csv.DictReader(stream))

def main():
    m = D("4.320")
    sandhi = m * D("0.4")
    day = 14*71*m + 15*sandhi
    now = 6*71*m + 7*sandhi + 27*m + D("3.888") + D("0.005127")
    origin = now - D(47400)*360/1000000
    assert day == 4320 and now == D('1972.949127') and origin == D('1955.885127')
    print("Calendar in Myr. Negative times precede today.")
    for label, value in [('Night begins',-day-now),('Earth forms (approx.)',-4540),
                         ('Kalpa opens',-now), ('Computational origin',-origin),
                         ('Present kalpa ends',day-now), ('Next kalpa opens',2*day-now)]:
        print(label, value)
    print('Earth formed about',day+now-4540,'Myr into night and',4540-now,'Myr before dawn')
    print('Vredefort predates boundary by about',2023-now,'Myr')
    print('Rotation proxies on either side (Myr)',2460-now,now-1400)
    assert hashlib.sha256((ROOT/'zircons.csv').read_bytes()).hexdigest() == 'c020fe5a47c2e59217f3794d0562771700a939be2ea3306cb519f257a81f4218'
    data = [(r["sample_key"], D(r["age_ma"]), r["rock_class"]) for r in read_rows("zircons.csv")]
    assert len(data)==6242 and all(1900<=x[1]<=2020 for x in data)
    print('\nMa | width | type | older | younger | older IDs | younger IDs | common IDs | union IDs')
    checks=[]
    for t,w,kind in itertools.product([now,origin],[5,10,25],['all','igneous','detrital']):
        sides = [[k for k,age,c in data if (kind=='all' or kind==c) and 0<(age-t)*sign<=w] for sign in (1,-1)]
        a,b = map(set,sides)
        numbers = [len(sides[0]),len(sides[1]),len(a),len(b),len(a&b),len(a|b)]
        if kind=='all':checks.append((numbers[0],numbers[1],numbers[4]))
        print(t,w,kind,*numbers,sep=' | ')
    assert checks==[(257,270,56),(525,519,113),(1271,1167,279),(224,192,38),(449,420,108),(1268,1206,253)]
    print('\nAngular momentum scale. Constant inertia, same spin direction at endpoints.')
    inertia = .3308 * 5.9722e24 * (6371e3)**2
    a,b = [inertia*2*math.pi/(p*3600) for p in (16.9,18.68)]
    ratios = [(p+q)/(q-p) for p,q in itertools.product((16.7,17.1),(18.43,18.93))]
    print('I (kg m^2)',inertia)
    print('Older, younger, difference, sum (kg m^2/s)',a,b,a-b,a+b)
    print('Ratio and endpoint sensitivity range', (a+b)/(a-b), min(ratios),max(ratios))
    print('\nSeven-start translation control on the archived score grids')
    for dt in (25,50):
        rows=read_rows(f'scores_{dt}.csv')
        x=[float(row['age_Ma']) for row in rows]
        v=[float(row['score'] or 'nan') for row in rows]
        def nearest(t):
            j=bisect_left(x,t)
            if j==0: return v[0]
            if j==len(x) or t-x[j-1]<=x[j]-t: return v[j-1]
            return v[j]
        step=71.4*4.32
        def score(t):
            return statistics.mean(nearest(t+k*step) for k in range(7))
        # Retain the earlier audit's convention, excluding the small Kali term.
        actual=score(27.9*4.32)
        starts=(i*.01 for i in range(math.ceil(step/.01)))
        trials=[score(t) for t in starts if t>=x[0]-dt/2 and t+6*step<x[-1]+dt/2]
        trials=[s for s in trials if math.isfinite(s)]
        fraction=sum(s>=actual-1e-10 for s in trials)/len(trials)
        print(dt,'Myr bins, placements, observed, mean, fraction >= observed',len(trials),actual,statistics.mean(trials),fraction)
        assert len(trials)=={25:12432,50:9932}[dt] and round(fraction,3)=={25:.467,50:1.0}[dt]
if __name__ == '__main__':
    main()
