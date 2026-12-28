"""SS II 15–45, degrees. Run from the published tree with turns/ and graha/ siblings."""
from pathlib import Path
from math import hypot
from bisect import bisect_right
import runpy,csv,io
root=Path(__file__).resolve().parent
a=runpy.run_path(str(root.parent/'turns/build.py'))
K,T,Y,start,ss,phase,grid,table=[a[k] for k in ('K','T','Y','start','ss','phase','grid','table')]
J=[0,225,449,671,890,1105,1315,1520,1719,1910,2093,2267,2431,2585,2728,2859,2978,3084,3179,3256,3321,3372,3409,3431,3438]
R=J[-1]
# mean, apsis, fast apex, even and odd circumferences
bodies={'Sun':(0,9,None,(14,14-1/3),None),'Moon':(1,7,None,(32,32-1/3),None),
'Mercury':(0,11,3,(30,28),(133,132)),'Venus':(0,13,5,(12,11),(262,260)),
'Mars':(2,10,0,(75,72),(235,232)),'Jupiter':(4,12,0,(33,32),(70,72)),'Saturn':(6,14,0,(49,48),(39,40))}
def j(x):
 x%=360
 u=min(x%180,180-x%180)/3.75
 i=min(23,int(u))
 return (J[i]+(u-i)*(J[i+1]-J[i]))*(1 if x<180 else -1)
def arc(y):
 v=abs(y)
 assert v<=R
 i=min(23,bisect_right(J,v)-1)
 return (i+(v-J[i])/(J[i+1]-J[i]))*3.75*(-1 if y<0 else 1)
def corr(x,p,fast=False):
 s=j(x)
 r=(p[0]+(p[1]-p[0])*abs(s)/R)/360
 b=s*r
 if fast:b=R*b/hypot(R+r*j(90+x),b)
 return arc(b)
def solve(q,body):
 i,k,h,m,s=bodies[body]
 L,A=q[i],q[k]
 if h is None:
  d=corr(A-L,m)
  return [L,A,None,None,None,None,None,d,(L+d)%360,None,(L+d)%360]
 H=q[h]
 b=corr(H-L,s,True)/2
 x=(L+b)%360
 c=corr(A-x,m)/2
 y=(x+c)%360
 d=corr(A-y,m)
 z=(L+d)%360
 e=corr(H-z,s,True)
 return [L,A,H,b,x,c,y,d,z,e,(z+e)%360]
def inputs(t):return [float(phase(n,t)) for n in ss]
def sky(t):
 q=inputs(t)
 return [solve(q,b)[-1] for b in bodies]
def delta(x,y):return (x-y+180)%360-180
def fmt(x):return '' if x is None else f'{x:.6f}'
def save(file,rows):
 f=io.StringIO()
 csv.writer(f,lineterminator='\n').writerows(rows)
 if __name__=='__main__':(root/file).write_text(f.getvalue())
 else:assert (root/file).read_text()==f.getvalue(),file
trace=[['Series','Boundary','Motion years','Graha','Mean','Apse','Fast apex','Half fast','X','Half slow','Y','Full slow','Z','Full fast','True longitude']]
def series(title,points):
 rows=[['Boundary',*bodies]]
 for label,t in points:
  q=inputs(t)
  row=[label]
  for b in bodies:
   v=solve(q,b)
   trace.append([title,label,t,b,*map(fmt,v)])
   row.append(fmt(v[-1]))
  rows.append(row)
 return rows
D=K-T
ages=series('Age',[(l,start+t) for l,t in grid])
night=series('Continuous night',[('Dusk',D)]+[(f'{i}/16' if i<16 else 'Dawn',D+K*i//16) for i in range(1,17)]+[('Dawn + T',2*K)])
probe=series('Off grid',[('Dusk + 1 y',D+1),('Half + 1 y',D+K//2+1),('Dawn + 1 y',D+K+1)])
save('ages.csv',ages)
save('night.csv',night+probe[1:])
save('trace.csv',trace)
assert len(trace)==1+38*7
assert night[1][1:]==night[-2][1:] and probe[1][1:]==probe[3][1:]
assert sky(2*K)==sky(K)==sky(0)==[0]*7
assert all(sky(D))
assert all(abs(arc(j(i/4))-i/4)<1e-10 for i in range(-360,361))
for body,(_,_,_,m,s) in bodies.items():
 for p,fast in [(m,False)]+([(s,True)] if s else []):
  for i in range(181):
   assert abs(corr(i,p,fast)+corr(-i,p,fast))<1e-10
changes=[['Comparison · signed °',*bodies]]
for label,t,u in [('End − start of Y',start+Y,start),('Half − dusk',D+K//2,D),('Dawn − dusk',D+K,D),('Held − fresh',D,0)]:
 changes.append([label,*[fmt(delta(x,y)) for x,y in zip(sky(t),sky(u))]])
save('changes.csv',changes)
# Replay every active-age boundary from the previous cycle, shifted through one and two K.
for label,t in grid:
 assert sky(start+t)==sky(start+t+K)==sky(start+t+2*K)
assert all(0<=float(x[-1])<360 for x in trace[1:])
def show(rows):
 return table([rows[0]]+[[r[0]]+[f'{float(t):.3f}' for t in r[1:]] for r in rows[1:]])
html=(root/'study.html').read_text()
for k,rows in [('AGES',ages),('NIGHT',night),('PROBE',probe),('CHANGES',changes)]:
 html=html.replace('@'+k+'@',show(rows))
html=html.replace('@WORK@',table([['Mars · Kali opening','Degrees']]+[[k,v] for k,v in zip(trace[0][4:],next(r for r in trace if r[1:2]==['Dvāpara 4'] and r[3]=='Mars')[4:])]))
def chart():
 rows=[]
 for i,b in enumerate(bodies,1):
  values=[delta(float(ages[k][i]),0) for k in (5,13)]
  rows.append('<div class="srow"><b>'+b+'</b><span class="axis">'+''.join(f'<i style="left:{50+x*6.25:.4f}%"></i>' for x in values)+'</span><span>'+(' / '.join(f'{x:+.2f}' for x in values))+'</span></div>')
 return ''.join(rows)
html=html.replace('@PLOT@',chart())
