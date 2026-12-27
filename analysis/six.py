"""Read the preserved inputs only. All ages in years for membership decisions."""
import csv,json,html
from statistics import mean
from pathlib import Path
from decimal import Decimal
d=Path('docs/six')
def read(name):
    with open(d/(name+'.csv')) as f:return list(csv.DictReader(f))
def years(x):return round(Decimal(str(x))*1000000)
def ma(x):return f'{x/1e6:.6f}'
A,B=map(years,json.loads(Path('docs/data/freeze.json').read_text())['targets_Ma'])
assert (A,B)==(1972949127,1955885127)
J=1728000
W=[(years(r['Younger_Ma']),years(r['Older_Ma'])) for r in read('../flood/windows') if '→' in r['Boundary']]
assert W==[(A-J-i*(J+71*4320000),A-i*(J+71*4320000)) for i in range(1,7)]
def table(labels,rows):
    return '<div class="table"><table><thead><tr>'+''.join('<th>'+h+'</th>' for h in labels.split('|'))+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+html.escape(str(v))+'</td>' for v in r)+'</tr>' for r in rows)+'</tbody></table></div>'
s=Path('analysis/six.html').read_text()
def sub(k,v):
    global s
    assert '@'+k+'@' in s
    s=s.replace('@'+k+'@',v)
f=read('fossils');sites=read('sites');samples=read('samples')
assert len(sites)==5 and len({(r['latitude'],r['longitude']) for r in sites})==3
assert sum(int(r['occurrences']) for r in sites)==275
def label(j):return f'{j} → {j+1}'
def values(j,period,series):
    return [r for r in samples if int(r['id'])==j and r['period']==period and r['series']==series]
v='coverage_or_MidO2_or_flux'
for r in samples:
    l,h=W[int(r['id'])-1];offset={'older':J,'inside':0,'younger':-J}[r['period']]
    assert l+offset<=years(r['Ma'])<=h+offset
maps=read('../flood/land')
def flooded(r):return float(r['continental_flooding_million_km2'])
def share(r):return flooded(r)/(flooded(r)+float(r['exposed_million_km2']))
a=next(r for r in maps if r['Ma']=='430')
assert sum(share(r)>share(a) for r in maps)==sum(flooded(r)>flooded(a) for r in maps)==1
coverage=[];summary=[];rows=[];proxy=[]
for j,(l,h) in enumerate(W,1):
    x=f[j-1]
    assert int(x['id'])==j
    g=[values(j,p,'Macrostrat') for p in ['older','inside','younger']]
    c=[100*mean(float(r[v]) for r in grp) for grp in g]
    assert c[1]<=max(c[0],c[2])
    coverage.append([label(j),*['%.3f%% (%s)'%(y,len(grp)) for y,grp in zip(c,g)]])
    hit=[m['Ma'] for m in maps if l<=years(m['Ma'])<=h]
    rows.append([label(j),ma(h),ma(l),', '.join(hit) or ('Between slices' if j==6 else 'Beyond series'),x['overlap'],x['contained'],x['median_span_Myr']])
    summary.append([j,ma(h),ma(l),*c,*[len(t) for t in g],*hit] if hit else [j,ma(h),ma(l),*c,*[len(t) for t in g],''])
    for r in values(j,'inside','atmosphere'):
        q=next(z for z in values(j,'inside','flux') if z['Ma']==r['Ma'])
        proxy.append([label(j),r['Ma'],round(float(q[v]),4),round(float(q['volume_or_MinO2_or_family_curve']),2),round(float(r[v]),2),'%.2f–%.2f'%(float(r['volume_or_MinO2_or_family_curve']),float(r['MaxO2']))])
with open(d/'comparison.csv','w') as fp:
    w=csv.writer(fp,lineterminator='\n');w.writerow('junction older_Ma younger_Ma before_pct inside_pct after_pct before_n inside_n after_n map_Ma'.split());w.writerows(summary)
sub('windows',table('Manus|Start Ma|End Ma|Map age Ma|Overlap|Contained|Median span Myr',rows))
sub('sites',table('PBDB|Latitude|Longitude|Reference|Occurrences|Genus labels',[[r[k] for k in 'collection_no latitude longitude reference_no occurrences genus_labels'.split()] for r in sites]))
sub('coverage',table('Manus|Older control|Junction|Younger control',coverage))
sub('proxy',table('Manus|Ma|Flux km³/yr|Family curve|Mid O₂ %|Low–high %',proxy))
sub('facies',table('Manus|Country codes|Occurrences|Genus labels|Leading rock|Leading setting',[[label(i),*[x[k] for k in 'country_codes occurrences genus_labels modal_lithology modal_environment'.split()]] for i,x in enumerate(f,1)]))
sub('nasa',table('NASA product|Earthdata ID|First date|End in catalogue',[[r['product'],r['concept'],r['start'],r['end'] or 'Open'] for r in read('nasa')]))
events=[('Ireviken ash',431.83,.67),('Homerian base · ICS',430.6,1.3),('Delorme interval',430.1,.5),('Grötlingbo ash',428.45,.73),('Djupvik ash',428.06,.66),('Wren’s Nest Hill 15',427.86,.71)]
l,h=W[4]
def pos(x):return (433-x)*100/6
fig='<div style="min-width:570px;margin:16px 0"><div style="margin-left:32%;display:flex;justify-content:space-between">'+''.join(f'<b>{i}</b>' for i in range(433,426,-1))+'</div>'
for name,t,b in events:
    fig+=f'<div style="display:flex;align-items:center"><span style="width:32%">{name}</span><div style="width:68%;height:36px;position:relative;background:repeating-linear-gradient(90deg,#ccc 0 1px,transparent 1px 16.66667%)"><div style="position:absolute;height:100%;background:#85c6af66;left:{pos(h/1e6)}%;width:28.8%"></div><span style="position:absolute;top:16px;height:5px;background:#376184;left:{pos(t+b)}%;width:{2*b*100/6}%"></span>'
    if 'Delorme' not in name:fig+=f'<b style="position:absolute;left:{pos(t)}%;top:12px;height:13px;width:3px;background:#7a3518"></b>'
    fig+='</div></div>'
sub('plot',fig+'</div>')
sub('dates',table('Record|Age Ma|Position of central age|Full range vs junction',[[n,f'{t} ± {b}',('Older' if years(t)>h else 'Younger' if years(t)<l else 'Inside'),('Overlaps' if years(t+b)>=l and years(t-b)<=h else 'Outside')] for n,t,b in events if 'Delorme' not in n]))
assert len(proxy)==4
(d/'sections.html').write_text(s)
