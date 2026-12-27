"""Independent reconstruction. Run from study root with NumPy and optional prem.nd path."""
import csv,math,hashlib,json,sys,urllib.request
from pathlib import Path
import numpy as np
out=Path('docs/tsuchiya')
out.mkdir(exist_ok=True)
prem=Path(sys.argv[1] if len(sys.argv)>1 else '../deep/prem.nd')
if not prem.exists():
    prem.parent.mkdir(exist_ok=True,parents=True)
    urllib.request.urlretrieve('https://raw.githubusercontent.com/obspy/obspy/master/obspy/taup/data/prem.nd',prem)
assert hashlib.sha256(prem.read_bytes()).hexdigest()=='efd8960973133957f14fad0f98e993e0e9236b045d20dda6be61e4bb73917f45'
pr=np.array([[float(x) for x in l.split()[:4]] for l in prem.read_text().splitlines() if l.strip() and l.split()[0][0].isdigit()])
base=json.loads(Path('docs/gola8/results.json').read_text())
Y,V,D=base['km'],base['volume'],base['days']/1e9
R=6371.0084
assert Y==2*R/1050 and D==4.35456
C=4*math.pi/3
pix=np.genfromtxt('analysis/tsu_pixels.csv',delimiter=',',skip_header=1)
age=pix[:,0]
tp=1500+(199-pix[:,1:3])*500/70.5
fig=(169-pix[:,3:6])*10/55.8
jump=6+(202.5-pix[:,6])/50
# Debye function, D3(x) = 3 integral t^3/(exp(t)-1) dt / x^3.
x=np.linspace(0,12,120001)
f=x[1:]**3/np.expm1(x[1:])
debye=np.r_[1,3*(np.cumsum(f)-.5*f)*1e-4/x[1:]**3]
def energy(theta,T,n):
    y=theta/T
    assert y.min()>.05 and y.max()<12
    return 3*n*8.314462618*T*np.interp(y,x,debye)
# SLB 2011 finite strain thermal pressures. Invert monotone stable branch.
def eos(row):
    n,v0,K,kp,th,g,q=map(float,row[1:])
    strain=np.linspace(-.065,.26,1801)
    a,b=6*g,-12*g+36*g*g-18*q*g
    h=1+a*strain+b*strain**2/2
    s=strain[h>.1];h=h[h>.1]
    v=v0*(1+2*s)**-1.5
    theta=th*np.sqrt(h)
    gamma=(1+2*s)*(a+b*s)/(6*h)
    pc=3*K*s*(1+2*s)**2.5*(1+1.5*(kp-4)*s)
    E0=energy(theta,300,n)
    pgrid=np.arange(0,161,.5)
    grid=[]
    for t in range(1200,5601,25):
        E=energy(theta,t,n)
        P=pc+gamma*(E-E0)/v
        Cv=3*n*8.314462618*(4*E/(3*n*8.314462618*t)-3*(theta/t)/np.expm1(theta/t))
        Ks=-v*np.gradient(P,v)+gamma**2*Cv*t/v
        j=P.argmin()
        assert np.all(np.diff(P[j:])>0)
        def tab(value):return np.interp(pgrid,P[j:]/1e9,value[j:],left=np.nan,right=np.nan)
        grid.append([tab(v),tab(gamma/Ks)])
    return np.array(grid).transpose(0,2,1)
tables=[eos(r) for r in list(csv.reader(open('analysis/tsu_minerals.csv')))[1:]]
def interp(A,P,T):
    i=(T-1200)/25;j=P/5e8
    a=i.astype(int);b=j.astype(int)
    assert np.all((i>=0)&(i<len(A)-1)&(j>=0)&(j<A.shape[1]-1))
    u=(i-a)[...,None];v=(j-b)[...,None]
    result=(1-u)*((1-v)*A[a,b]+v*A[a,b+1])+u*((1-v)*A[a+1,b]+v*A[a+1,b+1])
    assert np.isfinite(result).all()
    return result
def run(step,slope,fixed=False,uncoupled=False,tp=tp):
    # Spherical shells ordered surface to CMB. Core mass and radius held fixed.
    edges=np.unique(np.r_[np.arange(0,2891,step),pr[pr[:,0]<=2891,0],520.])
    mid=(edges[:-1]+edges[1:])/2
    rr=(6371-edges)*1000
    vol=C*(rr[:-1]**3-rr[1:]**3)
    rho=np.interp(mid,pr[:,0],pr[:,3])*1000
    mass=vol*rho
    core=pr[pr[:,0]>=2891];rad=(6371-core[:,0])*1000
    mc=np.sum(C*(rad[:-1]**3-rad[1:]**3)*(core[1:,3]+core[:-1,3])*500)
    inside=mc+np.cumsum(mass[::-1])[::-1]-mass/2
    idx=list(edges).index(670.)
    ref=np.arange(len(mid))<idx
    mix=[(24.4,400,[(0,.55),(3,.15),(4,.30)]),(400,520,[(1,.55),(3,.15),(5,.30)]),(520,670,[(2,.55),(3,.15),(5,.30)]),(670,2891,[(6,.8),(7,.2)])]
    dv=np.ones((len(age),len(mid)))
    T=np.where(ref,tp[:,0,None],tp[:,1,None])
    for iteration in range(80):
        cube=rr[-1]**3+np.cumsum((vol*dv/C)[:,::-1],axis=1)[:,::-1]
        outer=np.cbrt(cube);inner=np.c_[outer[:,1:],np.full(len(age),rr[-1])]
        g=6.67430e-11*inside/((outer+inner)/2)**2
        dp=rho/dv*g*(outer-inner)
        bottom=np.cumsum(dp,axis=1)
        P=bottom-.5*dp
        if uncoupled: P[:]=P[-1];dp[:]=dp[-1];bottom[:]=bottom[-1]
        beta=np.zeros_like(T);change=np.ones_like(T)
        for top,bot,parts in mix:
            m=(mid>=top)&(mid<bot)
            change[:,m]=0
            for mineral,w in parts:
                a=interp(tables[mineral],P[:,m],T[:,m])
                beta[:,m]+=w*a[:,:,1]
                change[:,m]+=w*a[:,:,0]/a[-1,:,0]
        # Both mantle potential temperatures extrapolated along a common pressure path.
        I=np.cumsum(beta*dp,axis=1)
        tnew=np.where(ref,tp[:,0,None],tp[:,1,None])*np.exp(I-.5*beta*dp)
        boundary_temp=tp.mean(axis=1)*np.exp(I[:,idx-1])
        pstar=bottom[-1,idx-1]+slope*1e6*(boundary_temp-boundary_temp[-1])
        frac=np.clip((bottom-pstar[:,None])/dp,0,1)
        if fixed:frac=np.broadcast_to((~ref).astype(float),P.shape)
        # Partial cells: change of specific volume across the PREM density step.
        ratio=3.99214/4.38071
        change*=((1-frac)+frac*ratio)/np.where(ref,1,ratio)
        err=np.max(abs(change-dv))
        if err<1e-10 and np.max(abs(tnew-T))<1e-6:break
        dv=change;T=tnew
    else:raise RuntimeError('shell iteration failed')
    assert np.max(abs(dv[-1]-1))<1e-12
    recovered=C*(outer**3-inner**3)*rho/dv
    assert np.max(abs(recovered.sum(axis=1)/mass.sum()-1))<1e-10
    total=(outer[:,0]-outer[-1,0])/1000
    lower=np.cbrt(rr[-1]**3+(frac*vol*dv).sum(axis=1)/C)/1000-5701
    dens=rho/dv
    # Contrast of extrapolated original reference layers without moving the sample cells.
    raw=dens*((1-frac)+frac*ratio)/np.where(ref,1,ratio)
    contrast=200*(raw[:,idx]-raw[:,idx-1])/(raw[:,idx]+raw[:,idx-1])
    print(step,slope,iteration,err, np.round(total[[0,7,15,-1]],3),contrast.min())
    return np.stack([total-lower,lower,total,contrast],axis=1)
a=run(5,0);b=run(5,-2.6);c=run(5,-2.9)
fine=run(2.5,0)
fixed=run(5,0,True)
uncoupled=run(5,0,True,True)
fine_b=run(2.5,-2.6)
fine_c=run(2.5,-2.9)
# Move temperature readings by one pixel in opposing directions at the two endpoints.
perturb=np.ones_like(tp)*500/70.5
perturb[-1]*=-1
sensitivity=[run(5,-2.6,tp=tp+sign*perturb) for sign in (-1,1)]
cases={'Yu −2.6':b,'Yu −2.9':c,'Zero slope':a,'Fixed mass split':fixed,'Fixed pressure profile':uncoupled}
def table(name,head,rows):
    with (out/(name+'.csv')).open('w') as f:csv.writer(f,lineterminator='\n').writerows([head]+rows)
    def fmt(x):return f'{x:.3f}' if isinstance(x,float) else str(x)
    return '<div class="table"><table><thead><tr>'+''.join('<th>'+k+'</th>' for k in head)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+fmt(x)+'</td>' for x in r)+'</tr>' for r in rows)+'</tbody></table></div>'
def rmse(x):return np.sqrt(np.nanmean(x*x,axis=0))
comparison=[];residual=[];intervals=[];epochs=[]
targets=json.loads(Path('docs/data/freeze.json').read_text())['targets_Ma']
for key,z in {'Figure 2':fig,**cases}.items():
    y=z[:,2]
    comparison.append([key,y[0],y[7],y[15],y[7]-y[0],y[15]-y[7],-y[15],age[y.argmax()]])
    if key in cases:
        residual.append([key,*rmse(z[:,:3]-fig),rmse(z[:,3]-jump),z[:,3].min()])
    for t in targets:
        delta=-np.interp(t/1000,age[::-1],y[::-1])
        epochs.append([key,t,delta,Y*(t/1000)/D])
    for i,j in [(0,7),(7,15),(15,-1),(7,-1)]:
        dur=age[i]-age[j];dr=y[j]-y[i]
        change=C*((R+y[j])**3-(R+y[i])**3)
        intervals.append([key,age[i],age[j],dr,dr/dur,change/1e6,100*change/V])
assert max(abs(b[:,2]-fine_b[:,2]))<.01 and max(abs(c[:,2]-fine_c[:,2]))<.01
assert np.max(abs(b[:,0]+b[:,1]-b[:,2]))<1e-10
print(comparison,residual,epochs[:6],intervals[:4])
rows=[]
for i,t in enumerate(age):
    rows.append([t,*tp[i],*fig[i],'' if np.isnan(jump[i]) else jump[i],*b[i],*c[i],a[i,2],fixed[i,2],uncoupled[i,2]])
table('profiles',['Ga','Upper K','Lower K','Fig2 U km','Fig2 L km','Fig2 total km','Fig3 pct','-2.6 U km','-2.6 L km','-2.6 total km','-2.6 pct','-2.9 U km','-2.9 L km','-2.9 total km','-2.9 pct','Zero slope km','Fixed split km','Fixed pressure km'],rows)
def percent(h):return 100*C*((R+h)**3-R**3)/V
checks=dict(target_km=Y,volume_km3=V,phase_Gyr=D,phase_rate=Y/D,abstract_gain_pct=percent(11),later_loss_pct=percent(12),published_11_at_offset_pct=percent(21)-percent(10),abstract_rounding_residual_km=10+11-8-12,late_rate=12/2.8,rate_factor=12/2.8/(Y/D),max_grid_error_km=max(abs(b[:,2]-fine_b[:,2]).max(),abs(c[:,2]-fine_c[:,2]).max()),max_F2_layer_residual_km=abs(fig[:,0]+fig[:,1]-fig[:,2]).max(),max_gap_K=max(tp[:,1]-tp[:,0]))
checks['one_pixel_late_km']=[r[15,2] for r in sensitivity]
checks['one_pixel_early_km']=[r[7,2]-r[0,2] for r in sensitivity]
spans=[]
for label,z in {'Figure 2':fig,**cases}.items():
    y=z[:,2]
    for end in (4.5-D,0):
        start=end+D
        first,last=np.interp([start,end],age[::-1],y[::-1])
        delta=last-first
        spans.append([label,start,end,delta,delta-Y,delta+Y])
checks['full_span_all_contract']=all(r[3]<0 for r in spans)
print(checks)
(out/'checks.json').write_text(json.dumps(checks,indent=2))
s=Path('analysis/tsuchiya.html').read_text()
for key,tablehtml in {
'STAGES':table('stages',['Case','4.5 Ga','3.3 Ga','2.8 Ga','Growth','Overturn','Late change','Peak Ga'],comparison),
'ERROR':table('errors',['Case','Upper km','Lower km','Total km','Contrast pp','Min %'],residual),
'EPOCHS':table('epochs',['Case','Marker Ma','Change to now km','Linear growth km'],epochs),
'SPANS':table('spans',['Case','Start Ga','End Ga','ΔR km','ΔR − y','ΔR + y'],spans),
'PHASES':table('intervals',['Case','Start Ga','End Ga','ΔR km','m/Myr','M km³','% target'],intervals)}.items():s=s.replace('@'+key+'@',tablehtml)
(out/'sections.html').write_text(s)
(out/'chart.json').write_text(json.dumps(rows,allow_nan=False))
