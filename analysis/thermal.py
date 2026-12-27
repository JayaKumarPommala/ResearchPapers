"""Global fixed-input comparisons. Run at study root with Python 3."""
import math,csv,json
from pathlib import Path
p=Path('docs/thermal')
p.mkdir(exist_ok=True)
b=json.loads(Path('docs/gola8/results.json').read_text())
R=6371.0084
T=b['days']/1e9
Y=b['km']
V=b['volume']
C=4*math.pi/3
def shell(x):return C*((R+x)**3-R**3)
assert T==4.35456 and R*2/1050==Y and math.isclose(shell(Y),V)
def radius(v):return (R**3+v/C)**(1/3)-R
def bracket(a,z):
    # Integrated alpha(r) dV. Linear from surface to CMB, tested only in mantle.
    x,y=R-a,R-z
    vol=C*(x**3-y**3)
    m=(x**4-y**4)*math.pi
    return vol,1e-5*(3*vol-2*(R*vol-m)/2891)
whole,k=bracket(24.4,2891)
upper,u=bracket(24.4,670)
lower,l=bracket(670,2891)
assert math.isclose(u+l,k)
thermal=[]
for label,coef in [('Upper only',u),('Lower only',l),('Whole · gradient',k),('Whole · constant 1',whole*1e-5),('Whole · constant 3',whole*3e-5)]:
    for temp in (150,250):
        v=coef*temp
        thermal.append([label,temp,coef/1e6,v/1e6,radius(v),100*v/V,V/coef])
rates=[]
for rate in (50,100):
    for span in (3,T):
        vol=k*rate*span
        rates.append([rate,span,rate*span,vol/1e6,radius(vol),100*vol/V,radius(vol)/span])
solid=C*1221.5**3
core=[]
for name,f in [('Pure Fe',.016),('PREM contrast',12.76360/12.16634-1)]:
    v=solid*f
    core.append([name,f*100,v/1e6,radius(v),100*v/V,radius(v)/1.3,radius(v)/.8])
stages=[]
for label,dr in [('Early cooling',-110),('Archean expansion',11),('Overturn',-8),('Later cooling',-12)]:
    v=math.copysign(shell(abs(dr)),dr)
    stages.append([label,dr,v/1e6,100*v/V])
def table(key,cols,rows):
    with (p/(key+'.csv')).open('w') as f:csv.writer(f,lineterminator='\n').writerows([cols]+rows)
    def fmt(x):return f'{x:,.4f}'.rstrip('0').rstrip('.') if isinstance(x,float) else str(x)
    return '<div class="table"><table><thead><tr>'+''.join('<th>'+t+'</th>' for t in cols)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+fmt(x)+'</td>' for x in r)+'</tr>' for r in rows)+'</tbody></table></div>'
res=dict(y_km=Y,target_km3=V,phase_Gyr=T,mantle_km3=whole,inner_core_km3=solid,weighted_alpha=k/whole,thermal=thermal,rates=rates,core=core,stages=stages,late_rate_ratio=12/2.6/b['rate'],geodetic_sigma_ratio=.2/(b['rate']/1000))
(p/'results.json').write_text(json.dumps(res,indent=2))
s=Path('analysis/thermal.html').read_text()
for key,cols,rows in [
('thermal',['Depth case','ΔT K','M km³/K','M km³','ΔR km','% shell','K needed'],thermal),
('rates',['K/Gyr','Gyr','ΔT K','M km³','ΔR km','% shell','m/Myr'],rates),
('core',['Case','Contrast %','M km³','ΔR km','% shell','m/Myr at 1.3 Ga','m/Myr at 0.8 Ga'],core),
('stages',['Published phase','ΔR km','M km³','Signed %'],stages)]:
    s=s.replace('@'+key+'@',table(key,cols,rows))
(p/'sections.html').write_text(s)
