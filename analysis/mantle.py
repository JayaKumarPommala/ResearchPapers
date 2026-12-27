"""Rebuild the Earth-volume atlas from frozen local files and verified CRUST1.0 layers."""
from pathlib import Path
import io,csv,html,json,hashlib,math,tarfile,sys,urllib.request
import numpy as np
out=Path('docs/mantle')
out.mkdir(exist_ok=True)
base=json.loads(Path('docs/gola8/results.json').read_text())
R=6371.0084
Y=base['km']
V=base['volume']
T=base['days']
Q=V/T
assert T==4354560000 and Y==2*R/1050 and math.isclose(V,4*math.pi/3*((R+Y)**3-R**3))
arc=Path(sys.argv[1] if len(sys.argv)>1 else '../packing/crust.tgz')
if not arc.exists():
    arc.parent.mkdir(parents=True,exist_ok=True)
    urllib.request.urlretrieve('https://igppweb.ucsd.edu/~gabi/crust1/crust1.0.tar.gz',arc)
def layer(name,digest):
    with tarfile.open(arc) as f: b=f.extractfile('crust1.'+name).read()
    assert hashlib.sha256(b).hexdigest()==digest
    return np.loadtxt(io.BytesIO(b)).reshape(180,360,9)
b=layer('bnds','77ea8ef6407643944aea4a7ba2e839ae302aa319227361572ca8af11cbe8b2cf')
rho=layer('rho','12ff9b679ee8bd6d08005d894d0e0d92fb3f14e5f564d18eb4e29a843325c70f')
A=(-np.diff(np.sin(np.radians(np.arange(90,-91,-1))))*math.pi/180*R**2)[:,None]*np.ones((1,360))
assert math.isclose(A.sum(),4*math.pi*R**2)
bulk=A[:,:,None]*(b[:,:,5:8]-b[:,:,6:9])
assert bulk.min()>=0 and (rho[:,:,5:9]>0).all()
loss=bulk*(1-rho[:,:,5:8]/rho[:,:,8,None])
def show(x):return f'{x:,.3f}' if isinstance(x,float) else str(x)
def table(name,header,rows):
    with (out/(name+'.csv')).open('w') as f:csv.writer(f,lineterminator='\n').writerows([header]+rows)
    return '<div class="scroll" tabindex="0"><table><thead><tr>'+''.join('<th>'+x+'</th>' for x in header)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+show(x)+'</td>' for x in r)+'</tr>' for r in rows)+'</tbody></table></div>'
crust=[]
for l,s in [('Upper',0),('Middle',1),('Lower',2),('All crystalline',slice(None))]:
    v=bulk[:,:,s].sum()
    dv=loss[:,:,s].sum()
    crust.append([l,v/1e6,dv/1e6,dv/V*100])
lower=bulk[:,:,2].sum()
bergen=lower*(1-3.02/3.19)
crust.append(['Lower · Bergen ratio',lower/1e6,bergen/1e6,bergen/V*100])
assert math.isclose(bulk.sum(),json.loads(Path('docs/packing/results.json').read_text())['crystalline_km3'])
regional=[]
for n in range(0,180,30):
    sl=slice(n,n+30)
    regional.append([f'{90-n}° to {60-n}°',A[sl].sum()/1e6,bulk[sl,:,2].sum()/1e6,loss[sl,:,2].sum()/1e6,loss[sl].sum()/1e6])
assert math.isclose(sum(x[-1] for x in regional)*1e6,loss.sum())
def shell(r,d):return 4*math.pi/3*(r**3-(r-d)**3)
phase=[]
for name,z,u,l in [('SS · 410',410,2-.009,2+.009),('SS · 660',660,2-.052,2+.052),('SS · 660 low',660,2-.04,2+.04),('SS · 660 high',660,2-.06,2+.06),('PREM · 400',400,3.54325,3.72378),('PREM · 670',670,3.99214,4.38071)]:
    r=R-z
    f=l/u-1
    d=r-(r**3-3*V/(4*math.pi*f))**(1/3)
    assert math.isclose(shell(r,d)*f,V)
    phase.append([name,z,200*(l-u)/(u+l),100*f,100*shell(r,40)*f/V,d])
water=[]
for name,w in [('Sediment',.07),('Igneous crust',.63),('Slab mantle',.30),('All incoming',1.),('Released to 100 km',.32),('100–150 km',.14),('150–230 km',.20),('Beyond 230 km',.34)]:
    water.append([name,w,w*T/1e6,100*w/Q])
assert math.isclose(sum(x[1] for x in water[4:]),1)
rx=[]
for name,v in [('Lizardite',106.45),('Chrysotile',107.46)]:
    dry=2*43.66
    fluid=3*18.01528
    gain=v+24.63-dry
    net=gain-fluid
    rx.append([name,gain,net,100*gain/dry,100*.30*gain/fluid/Q,100*.30*net/fluid/Q,100*net/fluid/Q,Q*fluid/abs(net)])
data=dict(crust=crust,regions=regional,phase=phase,water=water,reaction=rx,km3=V,years=T,annual=Q)
print(crust,phase,rx)
(out/'results.json').write_text(json.dumps(data,indent=2))
parts={
'CRUST':table('crust',['Density case','Stock M km³','Loss M km³','% target'],crust),
'REGIONS':table('regions',['Latitude','Area M km²','Lower stock M km³','Lower loss M km³','All loss M km³'],regional),
'PHASE':table('phase',['Model','Depth km','Contrast %','Gain %','40 km / target %','Required km'],phase),
'WATER':table('water',['Path','km³/yr','M km³ over D','% of Q'],water),
'REACTION':table('reaction',['Product','Solid Δ cm³','Total Δ cm³','Solid gain %','Solid / Q % (0.30)','Total / Q % (0.30)','Total / Q % (1.00)','Required water km³/yr'],rx)}
reg={int(r['id']):r for r in csv.DictReader(open('docs/texts/combined.csv'))}
def verse(i):
    r={k:html.escape(v) for k,v in reg[i].items()}
    return f"""<article class="verse"><a href="{r['edition']}">{r['source']} · {r['number']}</a><p lang="sa">{r['text']}</p><p class="en">{r['translation']}</p><small>{r['guide']} <a href="../texts/#v{i}">Record {i}</a></small></article>"""
for key,ids in [('VERSE',[768,769,770,469,771]),('GLOSS',[766,774,777,778,779,782,780,781]),('PARALLELS',[*range(378,387),*range(409,417)])]:
    parts[key]=''.join(map(verse,ids))
s=Path('analysis/mantle.html').read_text().replace('@DATA@',json.dumps(data))
for k,v in parts.items():s=s.replace('@'+k+'@',v)
(out/'index.html').write_text(s)
