"""Read-only verification of the published sulfate table."""
from pathlib import Path
from decimal import Decimal as D
import csv
root=Path(__file__).resolve().parents[1]/'data'
def rows(name):
 with (root/name).open() as f:return list(csv.DictReader(f))
points=[(D(r['age']),D(r['y'])) for r in rows('context.csv') if r['id']=='Sulfate']
tests=[r for r in rows('clean-fields.csv') if r['field']=='Oxygenation']
assert len(tests)==6
for r in tests:
 t=D({'A':'1972.949127','B':'1955.885127'}[r['label']])
 w=D(r['width'])
 y=[v for a,v in points if t-w<=a<t+w]
 result=str(round(sum(y)/len(y),8)) if y else ''
 assert result==r['value'] and len(y)==int(t==D('1955.885127') and w>=10)
 print(t,w,len(y),result)
