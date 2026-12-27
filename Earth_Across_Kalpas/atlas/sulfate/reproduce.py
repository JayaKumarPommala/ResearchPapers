"""Run python reproduce.py WANG.xlsx CROCKFORD2025.xlsx CROCKFORD2019.xlsx OPH_S2.xlsx OPH_S1.xlsx
with openpyxl, from the atlas tree. Sources and worksheet joins in sections.html.
No edits to ../data/. Use cached spreadsheet values and the original correction column.
"""
from pathlib import Path
import csv,hashlib,json,sys,statistics as st,collections as co
import openpyxl
out=Path(__file__).resolve().parent
def file(name):
 with (out.parent/'data'/name).open() as f:return list(csv.DictReader(f))
def save(name,rows):
 with (out/name).open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
  w.writeheader();w.writerows(rows)
def book(path,sha):
 assert hashlib.sha256(Path(path).read_bytes()).hexdigest()==sha
 return [list(s.values) for s in openpyxl.load_workbook(path,data_only=True)]
a,_,r=book(sys.argv[1],'ada25d8b7caf71a523a8449d9f9cd4ab383d89de7951721f113f121c4a0d7a53')
s3,s4,_,s6=book(sys.argv[2],'aa0eef933c3e1573ffdb74b3053302b72ec72c407652fbf81ce691c8ed4b121e')
_,cl=book(sys.argv[3],'8d259cdbd59d1499ba300ff6683596e969cfee66c87e9d5dc3ea3e29818e3479')
oph,=book(sys.argv[4],'e4e2c631bc9df7f47ab8cb7ee27f9b82cb693416a2ff25a8458fc87a585a1fdb')
rock,=book(sys.argv[5],'272e1e7ba5518f1b3140df37bfc2e55adbdb272eb38265a2af549603f8a1bcdd')
def match(x,y):return isinstance(x,(float,int)) and isinstance(y,(float,int)) and abs(x-y)<1e-12
pool=[];samples=[]
for sheet,age,val,rows in [(1,0,5,a),(3,0,2,r),(3,7,9,r)]:
 for i,row in enumerate(rows,1):
  if sheet==3 and row[age+1] not in ('CaSO4','BaSO4','CAS'):continue
  try:t=float(row[age]);v=float(row[val])
  except (TypeError,ValueError):continue
  if not 0<=t<2500:continue
  pool.append((t,v))
  if not (1950<=t<1975 or 2000<=t<2025):continue
  assert sheet==3
  original=row[10] if age else v
  depth=sulfur=anhydrite=magnesite='';ref=row[13 if age else 5];field='';older='';join='';notes=''
  assert match(v,original-(.08 if age else 0))
  if age:
   pairs=[(n,x) for n,x in enumerate(s4,1) if x[0]==t and match(x[2],original)]
   assert len(pairs)==1
   n,x=pairs[0];field=x[7];assert s6[n-1][11]==field and match(s6[n-1][6],original)
   assert x[1]==row[11]
   join=f'S4 + S6 row {n}';unit='Vempalle';basin='Cuddapah';notes='Restricted. Wang J includes the published minus 0.08 per mil offset.'
  elif t==1950:
   n,= [n for n,x in enumerate(cl,1) if match(x[2],v)]
   m,= [n for n,x in enumerate(s4,1) if match(x[16],v)]
   assert cl[n-1][1]==row[3] and cl[n-1][0]==1890
   sulfur=cl[n-1][3];join=f'2019 sheet 2 row {n}, 2025 S4 Q{m}';unit='Vempalle (2025) / Tadpatri (2019)';older=1890;basin='Cuddapah';notes='Reused analysis. Counted once.'
  elif t==2000:
   n,=[n for n,x in enumerate(s3,1) if x[0]==t and match(x[2],v)]
   m,=[m for m,x in enumerate(oph,1) if match(x[8],v)]
   host=next((x for x in rock if x[0]==oph[m-1][0]),[None]*15)
   field='OPH '+str(oph[m-1][0]);depth=oph[m-1][1];sulfur=oph[m-1][4]
   anhydrite=host[14];magnesite=host[13]
   join=f'S3 C{n}, OPH S2 I{m}';unit='Tulomozero';basin='Onega';notes='Unit 2' if depth<2833 else 'Unit 1'
  else:
   assert t==2017
   ns=[n for n,x in enumerate(s3,1) if x[0]==t and match(x[2],v)]
   join=f'S3 C{ns[0]}' if ns else 'Wang only'
   basin='Belcher';unit='Costello range' if ns else 'Unresolved barite'
   notes='Source sulfate age uncertain.' if ns else 'Outside reported Costello range. Retained.'
  samples.append(dict(cell=('J' if age else 'C')+str(i),age_Ma=int(t),mineral=row[age+1],basin=basin,unit=unit,sample_id=field,depth_m=depth,d34S_permil=sulfur,anhydrite_wt_pct=anhydrite,magnesite_wt_pct=magnesite,delta17_original=original,delta17_used=v,delta18=row[11 if age else 3],source=ref,cross_reference=join,earlier_age_Ma=older,note=notes))
assert len(pool)==1614 and len(samples)==44
def median(s):return st.median(x['delta17_used'] for x in s)
samples.sort(key=lambda x:(x['age_Ma']//25,x['delta17_used']))
for t in (1950,2000):
 group=[x for x in samples if x['age_Ma']//25==t//25]
 for j,x in enumerate(group,1):x.update(rank=j,median_row=j==len(group)//2+1)
 print(st.median(x['age_Ma'] for x in group),median(group),group[len(group)//2]['cell'])
save('samples.csv',samples)
bins=co.defaultdict(list)
for t,v in pool:bins[int(t//25)].append((t,v))
points=sorted((st.median(t for t,v in g),st.median(v for t,v in g)) for g in bins.values())
context=[(float(x['age']),float(x['y'])) for x in file('context.csv') if x['id']=='Sulfate']
assert len(context)==len([(t,v) for t,v in points if 1800<=t<=2500])
assert all(any(t==a and match(v,y) for a,y in points) for t,v in context)
config=json.loads((out.parent/'data/freeze.json').read_text())
A,B=config['targets_Ma'];assert (A,B)==(1972.949127,1955.885127)
checks=[];controls=[]
for w in (5,10,20):
 def inside(x,t):return t-w<=x<t+w
 def vals(t):return [v for x,v in context if inside(x,t)]
 ctl=[row for row in file('clean-field-controls.csv') if int(row['width'])==w]
 assert [int(row['age']) for row in ctl]==[t for t in range(1800+w,2501-w,2*w) if min(abs(t-A),abs(t-B))>=2*w]
 for row in ctl:
  t=int(row['age']);g=vals(t)
  assert (f'{st.mean(g):.8f}' if g else '')==row['Sulfate']
  controls.append(dict(half_width=w,center_Ma=t,bins=len(g),mean=row['Sulfate']))
 for label,t in [('A',A),('B',B)]:
  g=vals(t);mean=f'{st.mean(g):.8f}' if g else ''
  old,=[r for r in file('clean-fields.csv') if r['field']=='Oxygenation' and int(r['width'])==w and r['label']==label]
  assert mean==old['value']
  raw=[(a,v) for a,v in pool if inside(a,t)]
  coverage=[x for x in samples if inside(x['age_Ma'],t)]
  assert len(coverage)==len(raw)
  checks.append(dict(label=label,target=t,half_width=w,lower=round(t-w,6),upper_exclusive=round(t+w,6),bins=len(g),frozen_mean=mean,analyses=len(raw),basins=len(set(x['basin'] for x in coverage)),outside_Cuddapah=sum(x['basin']!='Cuddapah' for x in coverage),control_coverage=sum(bool(row['Sulfate']) for row in ctl),controls=len(ctl)))
save('windows.csv',checks);save('controls.csv',controls)
print('controls',len(controls))

# Age constraints are tested individually, never inserted into the sulfate series.
martin='https://nora.nerc.ac.uk/id/eprint/510813/1/aMartin_etal_MultipleCBEs_accepted.pdf'
india='https://digital.library.adelaide.edu.au/server/api/core/bitstreams/107d9c77-34a5-409b-9199-27575d5b8b5d/content#page=8'
regional=[]
for area,age,error,note,url in [
 ('Gabon · Francevillian FD',2083,6,'Volcanic horizon in the Francevillian succession.',martin),
 ('Australia · Pine Creek',2021,10,'Older volcanic constraint on the Whites Formation.',martin),
 ('Australia · Pine Creek',2019,4,'Younger constraint on the Whites Formation.',martin),
 ('Canada · Belcher Islands',2017,None,'Barite compilation age. Remobilization complicates the link to deposition.','https://pmc.ncbi.nlm.nih.gov/articles/PMC6717284/'),
 ('Russia · Tulomozero',2000,None,'Approximate age assigned to the OPH sulfate series.','https://doi.org/10.1126/science.aar2687'),
 ('Russia · lower Zaonega',1982,4.5,'Ru1112 single zircon. Its age may predate sedimentation.',martin),
 ('Russia · Jangozero',1975.3,2.8,'Ru1104 lava beneath the organic-rich sequence.',martin),
 ('Russia · Kondopoga',1967.6,3.5,'Ru1106 youngest detrital zircon above Zaonega. Conditional younger constraint.',martin),
 ('Russia · Zaonega intrusion',1956,5,'Dolerite cutting the formation. The sediment was already present.',martin),
 ('India · Cuddapah',1950,None,'Assigned Vempalle sulfate age. Includes seven previously assigned to Tadpatri.','#sulfate'),
 ('Russia · Pechenga',1922.6,1.1,'Ru5610 tuff above carbon-rich shale at Pilgujärvi.',martin),
 ('India · Tadpatri',1890,None,'Earlier assignment of the same seven measurements. Comparison only.','#sulfate'),
 ('India · Cuddapah sill',1885.4,3.1,'Intrusion gives a minimum age for the beds it cuts.',india),
 ('Australia · Pine Creek',1863,2,'Gerowie Tuff above the Koolpin Formation.',martin)]:
 row=dict(region=area,age_Ma=age,reported_plus_minus_Myr=error,note=note,url=url)
 for key,t in [('A',A),('B',B)]:
  row[key+'_age_minus_target_Myr']=round(age-t,6)
  row[key+'_min_window_Myr']=next((w for w in (5,10,20) if t-w<=age<t+w),None)
  row[key+'_within_error']=abs(age-t)<=error if error else None
 regional.append(row)
save('basins.csv',regional)
