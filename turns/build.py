"""Mean phase audit. All comparisons in rational turns, positive eastward."""
from pathlib import Path
from fractions import Fraction as F
from math import gcd
import io,csv
root=Path(__file__).resolve().parent
Y=4320000
K=1000*Y
T=17064000
start=6*71*Y+7*1728000+27*Y-T
assert start==1951992000 and start+3888000+5127==1955885127
names=['Sun','Moon','Mars','Mercury śīghra','Jupiter','Venus śīghra','Saturn','Moon apse','Moon node','Sun apse','Mars apse','Mercury apse','Jupiter apse','Venus apse','Saturn apse','Mars node','Mercury node','Jupiter node','Venus node','Saturn node']
ss=[int(r['signed_turns_per_yuga'])*1000 for r in csv.DictReader((root.parent/'graha/angles.csv').open())]+[387,204,368,900,535,39,-214,-488,-174,-903,-662]
sr=[4320000000,57753300000,2296828522,17936698984,364226455,7022386462,146567268,488105858,-232311168,480,262,332,855,653,54,-267,-521,-63,-863,-584]
ab=[4320000,57753336,2296824,17937020,364224,7022388,146564,488219,-232226]
def phase(n,t,d=K):return 360*(F(n*t,d)%1)
def deg(v):return ('%.8f'%v).rstrip('0').rstrip('.')
def save(file,rows):
 f=io.StringIO()
 csv.writer(f,lineterminator='\n').writerows(rows)
 if __name__=='__main__':(root/file).write_text(f.getvalue())
 else:assert (root/file).read_text()==f.getvalue(),file
def table(rows):
 def row(r,c):return '<tr>'+''.join(f'<{c}>{a}</{c}>' for a in r)+'</tr>'
 return '<div class="tscroll" tabindex="0"><table><thead>'+row(rows[0],'th')+'</thead><tbody>'+''.join(row(r,'td') for r in rows[1:])+'</tbody></table></div>'
assert len(names)==len(ss)==len(sr)==20 and gcd(*ss)==gcd(*sr)==1
assert [phase(n,start+1728000) for n in ss[:9]]==[0]*7+[270,180]
grid=[('Start',0)]
for age,w in zip(['Kṛta','Tretā','Dvāpara','Kali'],[4,3,2,1]):
 for i in range(1,5):grid.append((age+' '+str(i),grid[-1][1]+w*108000))
assert grid[-1][1]==Y
cols=[0,1,3,5,2,4,6,7,8,9,11,13,10,12,14,16,18,15,17,19]
aliases=['Mercury','Venus','Mars śīghra','Jupiter śīghra','Saturn śīghra']
def wide(grid,offset):
 return [['Boundary','Years from start']+[names[i]+' °' for i in cols]+[a+' °' for a in aliases]]+[[label,t]+[deg(phase(ss[i],t+offset)) for i in cols+[0]*5] for label,t in grid]
def panels(rows):
 out=''
 for title,a,b in [('Mean longitudes and inner śīghras',2,9),('Lunar pair and solar apse',9,12),('Five planetary apsides',12,17),('Five westward nodes',17,22)]:
  out+='<details><summary>'+title+' · degrees</summary>'+table([r[:2]+r[a:b] for r in rows])+'</details>'
 return out
ages=wide(grid,start)
save('ages.csv',ages)
night=wide([('Night begins',0)]+[('Night '+str(i)+'/16',K*i//16) for i in range(1,17)]+[('Next motion origin',K+T)],K-T)
save('night.csv',night)
assert night[1][2:]==night[-2][2:] and set(night[-1][2:])=={'0'}
for r in night[1:-1]:assert any(float(x) for x in r[2:])
rates=[['Angle','SS / K','Śrīpati / K','Āryabhaṭa / Y','SS Δ° in Y','Śrīpati Δ° in Y','SS repeat in Y¹']]
for j,n in enumerate(ss):
 rates.append([names[j],n,sr[j],ab[j] if j<9 else 'angle only',deg(phase(n,Y)),deg(phase(sr[j],Y)),1000//gcd(n,1000)])
save('rates.csv',rates)
compare=[['Model','Angle','Denominator years','Signed turns','Quarter turn Δ°','Half Δ°','Three quarters Δ°','Full Δ°','Turns in native span','Native span years']]
for label,ns,d,k in [('SS',ss,K,K),('Śrīpati numeric gloss',sr,K,K),('Āryabhaṭa',ab,Y,1008*Y)]:
 for j,n in enumerate(ns):
  assert phase(n,k,d)==0
  compare.append([label,names[j],d,n]+[deg(phase(n,k*i//4,d)) for i in range(1,5)]+[n*k//d,k])
save('schools.csv',compare)
bounds=[['SS angle','At dusk °','+¼ night °','+½ night °','At dawn °','Dawn + T °','Paused night then +T °','Both paused °']]
for j,n in enumerate(ss):
 bounds.append([names[j]]+[deg(phase(n,t)) for t in [K-T,K-T+K//4,K-T+K//2,2*K-T,2*K,K,K-T]])
save('paths.csv',bounds)
def count(t,ns=ss,d=K):return sum(phase(n,t,d)==0 for n in ns)
print('closed Y',count(Y),count(Y,sr),'dusk',count(K-T),'quarter half',count(K//4),count(K//2),'gcd',gcd(*ab))
printed=[(0,7,28,12),(3,3,14,24),(5,4,4,48),(0,9,0,0),(11,13,21,0),(4,20,13,12),(9,11,20,12),(8,11,16,48),(8,8,56,24),(4,17,25,48),(4,20,3,12)]
check=[['Kṛta end','Print signs ° ′ ″','Computed magnitude','East longitude °','Match']]
for j,v in enumerate(printed,9):
 m=phase(abs(ss[j]),start+1728000)*3600
 assert m.denominator==1
 a=int(m)
 z=(a//108000,a//3600%30,a//60%60,a%60)
 check.append([names[j],' · '.join(map(str,v)),' · '.join(map(str,z)),deg(phase(ss[j],start+1728000)),'Yes' if v==z else 'Review'])
print([r for r in check if r[-1]=='Review'])
save('print.csv',check)
html=(root/'study.html').read_text()
for key,value in dict(AGES=panels(ages),NIGHT=panels(night),RATES=table(rates),CHECK=table(check),PATHS=table(bounds),SCHOOLS=table(compare)).items():html=html.replace('@'+key+'@',value)
angles=[78,118,210,180,90,236,40,20,80,60,100]
cross=[['Angle','Āryabhaṭa °','SS Kali start °','SS − Ārya °']]
for i,val in enumerate(angles,9):
 x=phase(ss[i],start+3888000)
 cross.append([names[i],val,deg(x),deg((x-val+180)%360-180)])
save('cross.csv',cross)
ary=[['Angle','Origin Δ°','¼ Y Δ°','½ Y Δ°','¾ Y Δ°','Y Δ°']]+[[names[i]]+[deg(phase(n,Y*j//4,Y)) for j in range(5)] for i,n in enumerate(ab)]
save('quarters.csv',ary)
html=html.replace('@CROSS@',table(cross)).replace('@ARY@',table(ary))
html=html.replace('@END@',table([[r[i] for i in [0,3,5,6,8,9,10]] for r in [ages[0]]+ages[1::4]]))
assert [count(t) for t in [Y,K//4,K//2,K-T,K]]==[9,13,16,3,20]
assert count(Y,sr)==2 and count(Y,ab,Y)==9
html=html.replace('@CHART@',''.join(f'<div class="tc"><span>{title}</span><span class="track"><i style="width:{5*count(t)}%"></i></span><b>{count(t)}/20</b></div>' for title,t in [('One Mahāyuga',Y),('Quarter night',K//4),('Half night',K//2),('Three quarters',3*K//4),('Full night',K)]))
