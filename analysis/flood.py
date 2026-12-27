"""Build an additive comparison from the fixed chronology and published map ages."""
import csv,html,json
from pathlib import Path
a=Path('analysis')
d=Path('docs')
out=d/'flood'
out.mkdir(exist_ok=True)
def read(p):
    with open(p) as f:return list(csv.DictReader(f))
def save(name,header,rows):
    with open(out/name,'w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(header)
        w.writerows(rows)
A,B=[round(x*10**6) for x in json.loads((d/'data/freeze.json').read_text())['targets_Ma']]
Y,J=4320000,1728000
M=71*Y
assert (A,B)==(1972949127,1955885127)
assert A-(7*J+6*M+27*Y)==3893127
fmt=lambda x:f'{x/1e6:.6f}'
maps={int(r['Ma'])*10**6:(float(r['exposed_million_km2']),float(r['continental_flooding_million_km2'])) for r in read(a/'land.csv')}
assert sorted(maps)==list(range(0,521000000,10000000)) and min(x[0] for x in maps.values())>0
windows=[]
def add(label,old,young):
    inside=[x for x in maps if young<=x<=old]
    near=min(maps,key=lambda x:abs(x-(young+old)/2)) if old<=max(maps) else None
    windows.append([label,fmt(old),fmt(young),fmt(inside[0]) if inside else '',fmt(near) if near is not None else '',*(maps[near] if near is not None else ('',''))])
add('Opening dawn',A,A-J)
for m in range(1,8):
    start=A-J-(m-1)*(M+J)
    for k in range(1,71 if m<7 else 28):
        add(f'Manu {m} · cycle {k}',start-k*Y,start-k*Y)
    if m<7:add(f'Manu {m} → {m+1}',start-M,start-M-J)
assert len(windows)==454 and windows[-1][1]=='3.893127'
assert [x[3] for x in windows if x[3]]==['430.000000']
save('windows.csv',['Boundary','Older_Ma','Younger_Ma','Map_inside_Ma','Nearest_map_to_midpoint_Ma_context_only','Exposed_at_nearest_million_km2','Flooded_at_nearest_million_km2'],windows)
(out/'land.csv').write_bytes((a/'land.csv').read_bytes())
s=(a/'flood.html').read_text()
reg={int(r['id']):r for r in read(d/'texts/combined.csv')}
new=read(a/'junctions.csv')
groups=dict(kali=[],manu=[],water=[440,441,442],boat=[],fish=[152,229,*range(253,260),685],shadow=[*range(342,349),134,135,136,363,379,387,388,389],fire=[*range(725,733)],night=[*range(161,166),681,682,683],turn=[519,532,533,507,508],stations=[],orbit=[759,458,459,690,462,667,668,669],reset=[446,447,448,449,688,689])
readings=[]
for key,ids in groups.items():
    rows=[[reg[i][k] for k in ('source','number','text','translation','edition')] for i in ids]
    rows.extend([r[k] for k in ('source','verse','text','translation','edition')] for r in new if r['group']==key)
    assert rows and '@'+key+'@' in s
    body=''
    for row in rows:
        readings.append([key,*row])
        name,n,sa,en,link=map(html.escape,row)
        body+=f'<article class="originverse"><a href="{link}">{name} · {n}</a><p lang="sa">{sa}</p><p>{en}</p></article>'
    s=s.replace('@'+key+'@',body)
save('readings.csv',['Group','Source','Verse','Sanskrit','English','Edition'],readings)
s=s.replace('@dates@',''.join(f'<option value="{i}">{x[0]}</option>' for i,x in reversed(list(enumerate(windows))))).replace('@data@',json.dumps(windows,ensure_ascii=False))
s=s.replace('@intervals@',''.join('<tr>'+''.join('<td>'+z+'</td>' for z in [r[0],r[1],r[2],r[3] or ('No slice' if r[4] else 'Outside maps')])+'</tr>' for r in reversed(windows) if r[1]!=r[2]))
bars=''
for age in sorted(maps,reverse=True):
    land,sea=maps[age]
    bars+=f'<div style="flex:1;position:relative;height:100%;display:flex;flex-direction:column;justify-content:end" title="{age//1000000} Ma · {land} exposed · {sea} flooded"><i style="background:#5385a1;height:{sea/2.2}%"></i><i style="background:#a86932;height:{land/2.2}%"></i></div>'
s=s.replace('@bars@',bars)
(out/'sections.html').write_text(s)
print(len(readings),'passages,',len(new),'additions,',sum(bool(r[4]) for r in windows),'within map span')
