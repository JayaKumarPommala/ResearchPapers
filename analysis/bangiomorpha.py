"""Generate the three atlas chapters and validate the pinned snapshot."""
from pathlib import Path
from html import escape
import csv,json
from isochron import run
run()
d=Path('docs/bangiomorpha')
def rows(n):
    with open(d/(n+'.csv')) as f:return list(csv.DictReader(f))
A,B=map(lambda x:round(1e6*x),json.loads(Path('docs/data/freeze.json').read_text())['targets_Ma'])
assert (A,B)==(1972949127,1955885127)
H=A-3*(1728000+71*4320000)
L=H-1728000
assert (H,L)==(1047605127,1045877127)
s=Path('analysis/bangiomorpha.html').read_text()
def insert(k,mark):
    global s
    assert '@'+k+'@' in s
    s=s.replace('@'+k+'@',mark)
def table(headers,data,key=''):
    return '<div class="table"><table '+key+'><thead><tr>'+''.join('<th>'+h+'</th>' for h in headers.split('|'))+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+escape(str(x))+'</td>' for x in r)+'</tr>' for r in data)+'</tbody></table></div>'
def cols(frame,names):
    return [[r[k] for k in names.split()] for r in frame]
fit=rows('fits')
short=[x for x in fit if x['selection']=='published subset']
assert [round(float(x['age_Ma'])) for x in short]==[1048,1046]
insert('fit',table('Shale|n|Slope|Age Ma|MSWD|Published Ma',[[r['formation']+' Bay',r['n'],f"{float(r['slope']):.8f}",f"{float(r['age_Ma']):.3f}",f"{float(r['MSWD']):.2f}",pub] for r,pub in zip(short,['1,048 ± 12','1,046 ± 16'])]))
insert('omitted',table('Formation|Omitted sample|Refit Ma|Central estimate inside',[[r['formation'],r['omitted'],f"{float(r['age_Ma']):.3f}",'Yes' if L<=float(r['age_Ma'])*1e6<=H else 'No'] for r in fit if r['omitted']]))
def pct(t):return 100*(1065-t)/40
plot='<div style="min-width:565px"><div style="margin-left:32%;display:flex;justify-content:space-between">'+''.join(f'<b>{i}</b>' for i in range(1065,1024,-10))+'</div>'
for name,t,old,young in [('Arctic Bay shale',1048,1060,1036),('Fossil estimate',1047,1060,1030),('Victor Bay shale',1046,1062,1030),('Clock input T09',1045,1060,1030)]:
    plot+=f'<div style="display:flex;align-items:center"><span style="width:32%">{name}</span><div style="width:68%;height:40px;position:relative;background:repeating-linear-gradient(90deg,#ccc 0 1px,transparent 1px 25%)"><span style="position:absolute;height:100%;background:#86c5a8;left:{pct(H/1e6)}%;width:4.32%"></span><span style="position:absolute;top:18px;background:#2a526a;height:5px;left:{pct(old)}%;width:{(old-young)*2.5}%"></span><b style="position:absolute;left:{pct(t)}%;top:12px;height:17px;width:3px;background:#923e1b"></b></div></div>'
insert('plot',plot+'</div>')
cov=rows('coverage')
assert len(cov)==117
assert [sum(int(r[k]) for r in cov) for k in ['PBDB_overlap','Macrostrat_overlap','DM_SED_1000_1200','DM_SED_inside']]==[20,23,516,5]
assert len([r for r in cov[:114] if int(r['DM_SED_1000_1200'])])==6
insert('matrix',table('ID|Province|Group|Region|Fossils|Units|Chemistry 1,000–1,200|Chemistry inside',cols(cov,'id province group continent PBDB_overlap Macrostrat_overlap DM_SED_1000_1200 DM_SED_inside'),'id="baffinGrid"'))
v=rows('shales')
assert sum(r['inside']=='True' for r in v)==5
insert('samples',table('Sample|Ma|In window|Mo ppm|U ppm|V ppm',[[r[k] for k in ['SampleName','age','inside','Mo (ppm)','U (ppm)','V (ppm)']] for r in v]))
u=rows('units')
assert len(u)==23 and sum(r['setting']=='marine' for r in u)==11
insert('units',table('Unit ID|Name|Older Ma|Younger Ma|Environment',cols(u,'unit_id unit_name b_age t_age setting')))
insert('fossils',table('PBDB|Country|Formation|Older Ma|Younger Ma|Occurrences',cols(rows('fossils'),'collection_no cc formation max_ma min_ma records')))
(d/'sections.html').write_text(s)
