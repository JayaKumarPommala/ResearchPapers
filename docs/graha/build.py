"""python docs/graha/build.py exports the supplement. Atlas builds check it in memory."""
from pathlib import Path
from html import escape as e
from fractions import Fraction as F
import csv,io,json,re
base=Path(__file__).resolve().parent
def read(path):
    with (base.parent/path).open(encoding='utf-8-sig') as f:return list(csv.DictReader(f))
def publish(name,rows):
    f=io.StringIO()
    w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
    if __name__=='__main__':(base/name).write_text(f.getvalue())
    else:assert (base/name).read_text()==f.getvalue(),name
def tr(*cells):
    return '<tr>'+''.join('<td>'+e(str(x))+'</td>' for x in cells)+'</tr>'
a,b=json.loads((base.parent/'data/freeze.json').read_text())['targets_Ma']
yuga=4320000
night=1000*yuga
lag=47400*360
k=6*71*yuga+7*1728000+27*yuga+1728000
t=k-lag
assert k==1970784000 and t==1953720000 and lag==round(a*1e6)-round(b*1e6)
assert k+1296000+864000+5127==round(a*1e6)
motions=[
 ('Sun · shared mean rate',4320000,0),
 ('Moon',57753336,0),('Mars',2296832,0),('Mercury śīghra',17937060,0),
 ('Jupiter',364220,0),('Venus śīghra',7022376,0),('Saturn',146568,0),
 ('Lunar apogee',488203,270),('Lunar node',-232238,180)]
results=[]
table=''
for label,n,expected in motions:
    def deg(y):return (F(y*n,yuga)%1)*360
    assert deg(t)==expected==deg(t+night)
    assert F(n*night,yuga).denominator==1
    results.append(dict(component=label,signed_turns_per_yuga=n,elapsed_solar_years=t,SS_target_deg=expected,
        with_subtraction_deg=deg(t),without_subtraction_deg=deg(k),extra_night_turns=F(n*night,yuga),
        extra_night_deg=deg(t+night)))
    table+=tr(label,f'{n:,}',str(expected)+'°',str(deg(t))+'°',str(deg(k))+'°',str(deg(t+night))+'°')
assert sum(degval['without_subtraction_deg']==degval['SS_target_deg'] for degval in results)==3
publish('angles.csv',results)
corpus=read('texts/combined.csv')
audit=read('review/assessment.csv')
flood=read('flood/readings.csv')
records=[]
def show(r):
    records.append(r)
    return f"""<div class="gw"><a href="{e(r['edition'])}">{e(r['source'])} {e(r['number'])} ↗</a><p lang="sa">{e(r['text'])}</p><p>{e(r['translation'])}</p></div>"""
def render(m):
    key=m[1]
    title=m[2]
    if key=='fish':
        data=[dict(id='flood',source=x['Source'],number=x['Verse'],text=x['Sanskrit'],translation=x['English'],edition=x['Edition']) for x in flood if x['Source']=='Matsya' and x['Verse'].startswith('2.')]
        assert len(data)==15
    else:
        data=[{k:corpus[i-1][k] for k in ['id','source','number','text','translation','edition']} for spec in key.split(',') for i in range(int(spec.split('-')[0]),int(spec.split('-')[-1])+1)]
    return f'<details><summary>{e(title)} · {len(data)} readings</summary>'+''.join(show(r) for r in data)+'</details>'
html=re.sub(r'@([0-9,\-]+|fish)\|([^@]+)@',render,(base/'study.html').read_text()).replace('ANGLE_ROWS',table)
publish('readings.csv',records)
publish('contexts.csv',[r for r in audit if r['id'] in {x['id'] for x in records}])
if __name__=='__main__':print(len(records),'readings',len(results),'angles')
reviews=read('graha/supplement.csv')
assert all(len(r)==9 and all(r.values()) for r in reviews)
questions=''
for review in reviews:
    questions+='<details><summary>'+e(review['Passage'])+'</summary><dl>'+''.join('<dt><b>'+e(k)+'</b></dt><dd>'+e(v)+'</dd>' for k,v in list(review.items())[1:])+'</dl></details>'
html=html.replace('QUESTION_ROWS',questions)
