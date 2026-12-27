from pathlib import Path
import pandas as pd,json
root=Path(__file__).resolve().parents[1]
d=root/'docs/data'
f=json.loads((d/'freeze.json').read_text())
A,B=f['targets_Ma']
assert [A,B]==[1972.949127,1955.885127] and len(f['scope'])==8
read=lambda n:pd.read_csv(d/(n+'.csv'))
t=read('passages')
assert len(t)==600 and t.translation.str.strip().str.len().gt(0).all()
assert t.translation.ne(t.guide).all()
assert len(json.loads((root/'atlas/english.json').read_text()))==581
m=read('clean-minerals')
assert len(m)==38 and not m.region.str.contains('DS24').any()
for l,c in zip('AB',(A,B)):
 assert ((m.Ma-c-m['delta'+l]).abs()<1e-7).all()
 assert (m['in'+l]==((m.Ma>=c-10)&(m.Ma<c+10))).all()
 assert (m['covers'+l].isna()==m.error.isna()).all()
 assert (m.loc[m.error.notna(),'covers'+l]==((m.Ma-c).abs()<=m.error)[m.error.notna()]).all()
a=read('search-audit')
assert list(a.id)==list(range(114))
assert a.province.tolist()==read('clean-cratons').query('width==10 and label=="A" and id>=0').province.tolist()
assert len(read('clean-fields'))==72
for w in (5,10,20):
 b=read('clean-field-controls').query('width==@w')
 assert list(b.age)==[x for x in range(1800+w,2501-w,w*2) if min(abs(x-A),abs(x-B))>=2*w]
 q=read('clean-direct').query('width==@w')
 for k,z in q.groupby('family'):
  assert list(z.age)==[A,B]+list(b.age)
print('Verified translation coverage, 114 feature IDs, fixed centres, controls and direct mineral offsets.')
