"""Run from repo root with Python 3 and numpy. Optional first argument = CRUST1 archive."""
import csv,io,sys,json,tarfile,hashlib,math,urllib.request
from pathlib import Path
import numpy as np
out=Path('docs/packing')
out.mkdir(exist_ok=True)
g=Path('docs/gola8')
d=json.loads((g/'results.json').read_text())
R=6371.0084
V=d['volume']
assert d['days']==4354560000 and d['km']==2*R/1050 and math.isclose(V,4*math.pi/3*((R+d['km'])**3-R**3))
archive=Path(sys.argv[1] if len(sys.argv)>1 else '../packing/crust.tgz')
if not archive.exists():
    archive.parent.mkdir(exist_ok=True,parents=True)
    urllib.request.urlretrieve('https://igppweb.ucsd.edu/~gabi/crust1/crust1.0.tar.gz',archive)
with tarfile.open(archive) as t:
    raw=t.extractfile('crust1.bnds').read()
digest=hashlib.sha256(raw).hexdigest()
assert digest=='77ea8ef6407643944aea4a7ba2e839ae302aa319227361572ca8af11cbe8b2cf'
a=np.loadtxt(io.BytesIO(raw)).reshape(180,360,9)
water,ice,H,C=[a[:,:,i]-a[:,:,j] for i,j in [(0,1),(1,2),(2,5),(5,8)]]
assert min(H.min(),C.min())>=0
A=R**2*np.pi/180*(-np.diff(np.sin(np.linspace(np.pi/2,-np.pi/2,181))))[:,None]*np.ones((1,360))
assert math.isclose(A.sum(),4*math.pi*R**2)
wet=(water>0)&(ice<=0)
regions=[]
for label,m in [('World',H>=0),('Water, no ice',wet),('Ice',ice>0),('Other',(water<=0)&(ice<=0))]+[(f'{90-i}° to {60-i}°',np.indices(H.shape)[0]//30==i//30) for i in range(0,180,30)]:
    b=(A[m]*H[m]).sum()
    regions.append([label,int(m.sum()),A[m].sum()/1e6,b/1e6,(A[m]*C[m]).sum()/1e6,b/A[m].sum(),100*b/V])
assert sum(r[1] for r in regions[1:4])==64800
B=regions[0][3]*1e6
K=regions[0][4]*1e6
data=np.loadtxt(g/'marine.csv',delimiter=',',skiprows=1)
T=(data[-1,0]-data[0,0])/1000
h=data[-1,2]
assert math.isclose(T,5.286) and math.isclose(h,198.9111)
rows=[]
for line in list(csv.reader(open('analysis/porosity.csv')))[1:]:
    name=line[0]
    p,dp,L,dl,rho,n,r2=map(float,line[1:])
    p/=100
    def pore(z):
        return -p*L*np.expm1(-z/L)
    loss=(h-pore(h))/(1-p)-h
    lo,hi=0,h
    for _ in range(70):
        z=(lo+hi)/2
        if z-pore(z)<(1-p)*h: lo=z
        else: hi=z
    assert abs(z-pore(z)-(1-p)*h)<1e-9 and 0<z<h
    P=(A[wet]*pore(1000*H[wet])/1000).sum()
    assert 0<P<regions[1][3]*1e6
    rows.append([name,p*100,dp,L,dl,int(n),r2,loss/T,(h-z)/T,P/1e6,100*P/V])
def table(name,head,records):
    with open(out/(name+'.csv'),'w') as f:
        csv.writer(f,lineterminator="\n").writerows([head]+records)
    def fmt(x):
        return f'{x:,.3f}' if isinstance(x,float) else str(x)
    return '<div class="scroll"><table><thead><tr>'+''.join('<th>'+k+'</th>' for k in head)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+fmt(x)+'</td>' for x in r)+'</tr>' for r in records)+'</tbody></table></div>'
t1=table('regions',['Domain','Cells','Area M km²','Sediment M km³','Crystalline M km³','Mean H km','% of target (sed.)'],regions)
t2=table('lithologies',['Material','φ₀ %','± pp','λ m','± m','n','R²','A m/Myr','B m/Myr','P M km³','P % target'],rows)
def blocks(x):
    return x.reshape(36,5,72,5).sum(axis=(1,3))
grid=(blocks(H*A)/blocks(A)).round(3).tolist()
res=dict(crust_sha256=digest,sediment_km3=B,crystalline_km3=K,stock_pct=100*B/V,expansion_phi_min=V/(V+B),crystalline_dilation=V/K,marine_km3=rows[0][-2]*1e6,rate=d['rate'],target_km3=V,years=d['days'],annual=d['annual'],stack_m=h,span_Myr=T,above=[sum(r[i]>d['rate'] for r in rows) for i in [7,8]],both=sum(r[7]>d['rate'] and r[8]>d['rate'] for r in rows))
print(res,rows[0])
(out/'results.json').write_text(json.dumps(res,indent=2,default=int))
html=Path('analysis/packing.html').read_text()
for k,v in dict(REG=t1,LITH=t2,GRID=json.dumps(grid),ROWS=json.dumps(rows),**res).items():
    html=html.replace('@'+k+'@',str(v))
(out/'index.html').write_text(html)
