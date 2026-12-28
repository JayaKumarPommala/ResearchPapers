"""SS 1.37,68–70 and 2.46–58. Run with sibling sphuta, turns and graha intact."""
from pathlib import Path
import runpy,io,csv,math
root=Path(__file__).resolve().parent
s=runpy.run_path(str(root.parent/'sphuta/build.py'))
K,T,Y,start,grid,inputs,solve,bodies,table,ss,j,J,R,delta=[s[k] for k in 'K T Y start grid inputs solve bodies table ss j J R delta'.split()]
D=K-T
days=1577917828
assert days==1603000080-25082252
rate=[n*360/(1000*days) for n in ss]
nodes={'Moon':(8,270),'Mars':(15,90),'Mercury':(16,120),'Jupiter':(17,60),'Venus':(18,120),'Saturn':(19,120)}
def par(theta,p):return p[0]+(p[1]-p[0])*abs(j(theta))/R
def position(q,b,solar):
 i,k,h,m,f=bodies[b]
 L,A,H,_,_,_,y,d,z,e,l=solve(q,b)
 theta=(A-(L if y is None else y))%360
 u=min(theta%180,180-theta%180)
 cell=min(23,int(u/3.75))
 diff=J[cell+1]-J[cell]
 speed0=rate[i]
 speed_rel=speed0-(rate[7] if b=='Moon' else 0)
 pm=par(theta,m)
 adjust=speed_rel*diff/225*pm/360*(1 if 90<=theta<270 else -1)
 slow=speed0+adjust
 speed=plain=slow
 C=V=R
 if h is not None:
  a=H-z
  r=par(a,f)/360
  C=math.hypot(R+r*j(90+a),r*j(a))
  V=j(90+e)
  speed=slow+(rate[h]-slow)*(C-V)/C
  plain=slow+(rate[h]-slow)*(C-R)/C
  assert abs(speed-(rate[h]-(rate[h]-slow)*V/C))<1e-12
 bh=speed*solar/360
 x=(l+bh)%360
 N=P=arg=None
 amp=lat=before=0
 if b!='Sun':
  idx,amp=nodes[b]
  N=q[idx]
  inner=b in ('Venus','Mercury')
  P=(N+(-d if inner else (e or 0)))%360
  arg=((H if inner else x)-P)%360
  lat=j(arg)*amp/C/60
  before=j((H if inner else l)-P)*amp/C/60
  if inner:assert before==lat
  elif h is not None:assert abs(delta(arg,z+bh-N))<1e-10
  assert abs(lat)<=amp*R/C/60+1e-12
 return dict(lon=x,lat=lat,shift_arcsec=bh*3600,SS45=l,solar_eq=solar,mean_speed=speed0,relative_speed=speed_rel,manda_angle=theta,delta_jya=diff,periphery=pm,manda_speed=slow,karna=C,cos_jya=V,true_speed=speed,literal_speed=plain,literal_minus_gloss_arcsec=(plain-speed)*solar*10,manda=d,fast=e,mean_node=N,node=P,argument=arg,amplitude_arcmin=amp,before_lat=before)
def sky(t):
 q=inputs(t)
 solar=solve(q,'Sun')[7]
 return {b:position(q,b,solar) for b in bodies}
def save(name,rows):
 f=io.StringIO()
 csv.writer(f,lineterminator='\n').writerows(rows)
 if __name__=='__main__':(root/name).write_text(f.getvalue())
 else:assert (root/name).read_text()==f.getvalue(),name
def fmt(n):return '' if n is None else f'{n:.10f}'
records=[['series','boundary','motion_years','graha',*sky(0)['Sun']]]
def group(key,points):
 out=[]
 for label,t in points:
  values=sky(t)
  out.append((label,values))
  for b,v in values.items():records.append([key,label,t,b,*map(fmt,v.values())])
 save(key+'.csv',[['Boundary']+[b+' '+k for b in bodies for k in ('lon_deg','lat_deg','shift_arcsec')]]+[[l]+[fmt(v[b][k]) for b in bodies for k in ('lon','lat','shift_arcsec')] for l,v in out])
 return out
ages=group('ages',[(l,start+t) for l,t in grid])
night=group('night',[('Dusk',D)]+[(f'{i}/16' if i<16 else 'Dawn',D+K*i//16) for i in range(1,17)]+[('Dawn + T',2*K),('Dusk + 1 y',D+1),('Half + 1 y',D+K//2+1),('Dawn + 1 y',D+K+1)])
save('trace.csv',records)
assert len(records)==267
for l,t in grid:
 assert sky(start+t)==sky(start+t+K)==sky(start+t+2*K)
assert sky(D)==sky(D+K) and sky(D+1)==sky(D+K+1)
assert sky(0)==sky(K)==sky(2*K)
assert all(v['lon']==v['lat']==0 for v in sky(0).values())
for old,new in zip(s['trace'][1:],records[1:]):
 assert old[1:4]==new[1:4] and abs(float(old[-1])-float(new[7]))<0.00000051
cases=[('One Y',start+Y,start),('Half night',D+K//2,D),('Whole night',D+K,D),('Continuous + T',2*K,0),('Pause night + run T',K,0),('Held through both',D,0)]
changes=[['Case','Graha','Delta longitude deg','Delta latitude deg','Both identical']]
summary=[['Interval','Longitude returns','Latitude returns¹','Both return']]
for label,t,u in cases:
 x,z=sky(t),sky(u)
 a=c=g=0
 for b in bodies:
  dl=delta(x[b]['lon'],z[b]['lon'])
  db=x[b]['lat']-z[b]['lat']
  changes.append([label,b,fmt(dl),fmt(db),dl==db==0])
  a+=dl==0
  c+=db==0 and b!='Sun'
  g+=dl==db==0
 summary.append([label,f'{a}/7',f'{c}/6',f'{g}/7'])
save('paths.csv',changes)
def matrix(data,key):
 return table([['Boundary',*bodies]]+[[l]+[f"{v[b][key]:.4f}" for b in bodies] for l,v in data])
html=(root/'study.html').read_text()
for name,data in [('AGES',ages),('NIGHT',night)]:
 for suffix,key in [('L','lon'),('B','lat'),('S','shift_arcsec')]:
  html=html.replace('@'+name+suffix+'@',matrix(data,key))
html=html.replace('@TEST@',table(summary))
def pair(label,v):
 return table([[label,'SS 2.45 °','Shift ″','Longitude °','Latitude °']]+[[b]+[f'{v[b][k]:.6f}' for k in ['SS45','shift_arcsec','lon','lat']] for b in bodies])
html=html.replace('@KALI@',pair('Kali start',ages[12][1])).replace('@HALF@',pair('Half night',night[8][1]))
if __name__=='__main__':
 print(summary)
 for key in ('shift_arcsec','literal_minus_gloss_arcsec'):
  print(key,max((abs(v[b][key]),l,b) for l,v in ages+night for b in bodies))
chart=''
for b in nodes:
 x,y=night[0][1][b]['lat'],night[8][1][b]['lat']
 chart+=f'<div class="lrow"><b>{b}</b><span class="laxis"><i style="left:{50+x*10}%"></i><i style="left:{50+y*10}%"></i></span><span>{x:+.3f} / {y:+.3f}</span></div>'
html=html.replace('@CHART@',chart)
assert '@CHART@' not in html
