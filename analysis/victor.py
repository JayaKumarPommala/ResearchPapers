"""Generate the off-island comparison from immutable age bounds and pinned extracts."""
from pathlib import Path
from decimal import Decimal
import csv,html,json
d=Path('docs/victor')
def read(p):
 with open(p) as f:return list(csv.DictReader(f))
def save(name,header,rows):
 with open(d/name,'w') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(header.split());w.writerows(rows)
def years(s):return int(Decimal(str(s))*1000000)
def ma(y):return f'{y/1e6:.6f}'
A,B=map(years,json.loads(Path('docs/data/freeze.json').read_text())['targets_Ma'])
assert (A,B)==(1972949127,1955885127)
J=1728000
H=A-3*(J+71*4320000);L=H-J
assert (H,L)==(1047605127,1045877127)
s=Path('analysis/victor.html').read_text()
def put(k,v):
 global s
 assert '@'+k+'@' in s
 s=s.replace('@'+k+'@',v)
def table(head,body,attr=''):
 return '<div class="table"><table '+attr+'><thead><tr>'+''.join('<th>'+c+'</th>' for c in head.split('|'))+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+html.escape(str(c))+'</td>' for c in row)+'</tr>' for row in body)+'</tbody></table></div>'
dates=read('analysis/victor_dates.csv')
summary=[];data=[]
for r in dates:
 t,e=map(years,[r['age_Ma'],r['plusminus_Myr']])
 lo,hi=t-e,t+e
 overlap=max(0,min(hi,H)-max(lo,L))
 gap=max(0,lo-H,L-hi)
 shared=max(0,min(hi,1062000000)-max(lo,1030000000))
 summary.append([*r.values(),ma(lo),ma(hi),L<=t<=H,ma(overlap),ma(gap),ma(shared)])
 data.append([r['record'],r['material'],r['age_Ma']+' ± '+r['plusminus_Myr'],r['role'],('Older' if t>H else 'Younger' if t<L else 'Inside'),('Overlap '+ma(overlap) if overlap else 'Gap '+ma(gap))])
assert sum(x[-4] for x in summary)==1 and summary[0][-2:]==['6.194873','8.200000']
save('ages.csv','record area material age_Ma plusminus_Myr role url young_Ma old_Ma central_in_window overlap_Myr gap_Myr shared_with_Victor_range_Myr',summary)
put('dates',table('Record|Material|Ma|Meaning|Centre|Range vs junction · Myr',data))
# All bars share one linear scale. The fossil, regional comparison and independent archive rows remain separate.
def pos(t):return (1085-t)*100/60
fig='<div style="min-width:585px"><div style="margin-left:32%;display:flex;justify-content:space-between">'+''.join(f'<b>{x}</b>' for x in range(1085,1024,-10))+'</div>'
for title,t,lo,hi,color in [('Escape Rapids',1067.3,1053.8,1080.8,'#286588'),('Victor Bay · reference',1046,1030,1062,'#82572f'),('Shared ages',None,1053.8,1062,'#655283'),('Fixed junction',None,L/1e6,H/1e6,'#11634e')]:
 fig+=f'<div style="display:flex;align-items:center"><span style="width:32%">{title}</span><div style="width:68%;height:44px;position:relative;background:repeating-linear-gradient(90deg,#ccc 0 1px,transparent 1px 16.666667%)"><span style="position:absolute;height:100%;left:{pos(H/1e6)}%;width:2.88%;background:#7ac1a76b"></span><span style="position:absolute;top:17px;left:{pos(hi)}%;height:10px;background:{color};width:{(hi-lo)*100/60}%"></span>'
 if t:fig+=f'<b style="position:absolute;left:{pos(t)}%;top:11px;height:22px;width:3px;background:#172b35"></b>'
 fig+='</div></div>'
put('bars',fig+'</div>')
units=read(d/'unit_links.csv')
res=[]
for offset,name in [(J,'Older'),(0,'Inside'),(-J,'Younger')]:
 l,h=L+offset,H+offset
 group=[r for r in units if years(r['t_age'])<=h and years(r['b_age'])>=l]
 bases=[r for r in group if l<=years(r['b_age'])<=h]
 pairs=[(b,a) for a in bases for b in group if a['col_id']==b['col_id'] and a['unit_id'] in b['units_above'].split(',') and b['unit_id'] in a['units_below'].split(',') and years(a['b_age'])==years(b['t_age'])]
 rise=[(b,a) for b,a in pairs if b['setting']=='non-marine' and a['setting']=='marine']
 res.append([name,ma(h),ma(l),len(group),sum(x['setting']=='marine' for x in group),len(bases),len(pairs),len(rise)])
assert res[1][3:]==[23,11,1,1,0]
save('contacts.csv','window old_Ma young_Ma units marine base_in_window linked_contacts nonmarine_to_marine',res)
put('controls',table('Window|Older Ma|Younger Ma|Units|Marine|Bases|Linked|Land to sea',res))
inventory=read(d/'inventory.csv')
assert len(inventory)==117 and all(int(x['chemistry_inside_off_island'])==0 for x in inventory)
put('matrix',table('ID|Province|Group|Region|Excluded|Related|Other fossil|Marine units|Non-marine units|Chemical ages', [list(x.values()) for x in inventory],'id="victorGrid"'))
loc=read(d/'locations.csv')
put('localities',table('Collection|Locality|Land mask|Treatment|Occurrences',[[r[k] for k in ['collection_no','collection_name','land_mask','treatment','records']] for r in loc]))
assert [sum(int(x['records']) for x in loc if x['treatment']==k) for k in ['Baffin excluded','Related succession','Other basins']]==[52,18,50]
(d/'sections.html').write_text(s)
print(res)
