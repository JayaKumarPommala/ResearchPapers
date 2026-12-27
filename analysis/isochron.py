"""Recompute correlated errors-in-variables slopes from Gibson et al., Table DR1."""
import csv,math
from pathlib import Path
import numpy as np
from scipy.optimize import minimize_scalar
d=Path('docs/bangiomorpha')
def fit(rows):
    x,sx,y,sy,rho=np.array([r[2:7] for r in rows],float).T
    def calc(m):
        w=4/(sy**2+m**2*sx**2-2*m*rho*sx*sy)
        a=np.average(y-m*x,weights=w)
        return np.sum(w*(y-m*x-a)**2),a
    m=minimize_scalar(lambda t:calc(t)[0],bracket=(0.0,0.04),method='brent',tol=1e-13).x
    chi,a=calc(m)
    return m,a,math.log1p(m)/1.666e-5,chi/(len(rows)-2)
def run():
    r=list(csv.reader(open(d/'ratios.csv')))[1:]
    assert len(r)==14
    with open(d/'fits.csv','w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['formation','selection','omitted','n','slope','intercept','age_Ma','MSWD'])
        for fac in ('Arctic','Victor'):
            allrows=[x for x in r if x[1]==fac]
            group=[x for x in allrows if x[-1]=='1']
            assert len(group)==(5 if fac=='Arctic' else 6)
            for tag,subset in [('all',allrows),('published subset',group)]+[(z[0],[x for x in group if x!=z]) for z in group]:
                w.writerow([fac,tag if '-' not in tag else 'leave one out',tag if '-' in tag else '',len(subset),*fit(subset)])
if __name__=='__main__':run()
