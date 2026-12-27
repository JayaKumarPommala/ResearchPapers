"""Run python docs/ice/test.py before analysis/atlas.py. Uses only the frozen file."""
from decimal import Decimal as D
from pathlib import Path
import csv, hashlib
p=Path(__file__).resolve().parent
f=p.parent/'six/comparison.csv'
assert hashlib.sha256(f.read_bytes()).hexdigest()=='0205e816dd3c3483e6680ffe10117802c9b2fcfb89d5859173fa61b31a70e6aa'
with f.open() as s: windows=list(csv.DictReader(s))
assert len(windows)==6
# Published limits as printed. Uncertainty conventions vary. No additional tolerance.
markers=[
 ('Victor Bay lower shale','deposition','1046','16','16','Gibson et al. 2018'),
 ('Congo preglacial horizon','underlies glacial unit','727.3','4.9','4.9','Rooney et al. 2015'),
 ('Sturtian older bound','onset bracket','717.4','0.2','0.2','Science Advances adc9430'),
 ('Sturtian younger bound','onset bracket','716.9','0.4','0.4','Science Advances adc9430'),
 ('Sturtian extent','episode, rounded endpoints','717','57','0','Rooney et al. 2015'),
 ('Marinoan termination','rounded end','635','0','0','Rooney et al. 2015'),
 ('Ireviken','volcanic ash, total uncertainty','431.83','0.67','0.67','Wenlock U-Pb'),
 ('Grötlingbo','volcanic ash, total uncertainty','428.45','0.73','0.73','Wenlock U-Pb'),
 ('Djupvik','volcanic ash, total uncertainty','428.06','0.66','0.66','Wenlock U-Pb'),
 ('Wren’s Nest Hill-15','volcanic ash, total uncertainty','427.86','0.71','0.71','Wenlock U-Pb'),
 ('OAE1a','anoxia onset','119.55','0.079','0.072','Science Advances adn8365')]
with (p/'comparison.csv').open('w',newline='') as out:
 w=csv.writer(out)
 w.writerow('junction older_Ma younger_Ma marker kind published_old_Ma published_young_Ma point_inside overlap_Myr gap_Myr source'.split())
 hits=[]
 for j,r in enumerate(windows,1):
  a,b=D(r['older_Ma']),D(r['younger_Ma'])
  assert a==D('1972.949127')-j*D('308.448') and b==a-D('1.728')
  for name,kind,x,m,u,src in markers:
   t=D(x); hi=t+D(u); lo=t-D(m)
   diff=min(a,hi)-max(b,lo)
   w.writerow([j,a,b,name,kind,hi,lo,b<=t<=a if kind[:7]!='episode' else '',max(0,diff),max(0,-diff),src])
   if diff>=0:hits.append((j,name))
assert hits==[(3,'Victor Bay lower shale'),(5,'Grötlingbo')],hits
print(len(windows)*len(markers),'comparisons',hits)
