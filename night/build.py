"""Render the night study from the unchanged corpus and calculated boundaries."""
from pathlib import Path
from html import escape as e
import csv,re,io,json
p=Path(__file__).resolve().parent
def rows(name):
    with (p.parent/name).open(encoding='utf-8-sig') as f:return list(csv.DictReader(f))
corpus=rows('texts/combined.csv')
assessment=rows('review/assessment.csv')
assert len(corpus)==len(assessment)==782
edges=[int(r['Years before reference']) for r in rows('origins/boundaries.csv')]
a,b=json.loads((p.parent/'data/freeze.json').read_text())['targets_Ma']
assert edges[0]==round(a*10**6) and edges[0]-round(b*10**6)==17064000
day=edges[1]-edges[0]
assert day==4320000000 and edges==[edges[0]+i*day for i in range(5)]
selected=[]
def group(match):
    ids=[int(i) for item in match[1].split(',') for i in range(int(item.split('-')[0]),int(item.split('-')[-1])+1)]
    content=[]
    for i in ids:
        r,d=corpus[i-1],assessment[i-1]
        assert int(r['id'])==int(d['id'])==i
        selected.append(dict(r,unit=d['unit'],context=d['context_check']))
        label=e(r['source']+' '+r['number'])
        content.append(f"""<div class="witness"><a href="{e(r['edition'])}">{label} ↗</a> · #{i}<div lang="sa">{e(r['text'])}</div><div>{e(r['translation'])}</div></div>""")
    return f'<details><summary>Read Sanskrit and English · {len(ids)} records</summary>'+''.join(content)+'</details>'
def export(name,items):
    buf=io.StringIO()
    w=csv.DictWriter(buf,fieldnames=list(items[0]),lineterminator='\n')
    w.writeheader()
    w.writerows(items)
    if __name__=='__main__':(p/name).write_text(buf.getvalue())
    else:assert (p/name).read_text()==buf.getvalue()
html=re.sub(r'@([0-9,\-]+)@',group,(p/'sections.html').read_text())
assert len(selected)==len(set(x['id'] for x in selected))
export('readings.csv',selected)
export('contexts.csv',[r for r in assessment if r['id'] in {x['id'] for x in selected}])
bars=[]
events=[]
for n,event,t in [(2,'Hot Big Bang',13800000000),(1,'Earth forms',4540000000),(0,'Present',0)]:
    start=edges[2*n]
    phase,offset=divmod(start-t,day)
    assert phase==int(n!=0)
    phase_start=start-phase*day
    events.append(dict(event=event,approx_years_ago=t,cycles_back=n,day_start=start,phase=['day','night'][phase],phase_start=phase_start,elapsed_in_phase_years=offset))
    marker=f'<span class="mark" style="left:{offset/day*100:.5f}%"></span>'
    first=f'<span>Day</span>' if n else f'<span style="width:{offset/day*100:.5f}%">Day</span>'
    second=f'<span class="dark">{marker}Night</span>' if n else ''
    title=['Current cycle','Previous cycle','Two cycles back'][n]
    bars.append(f'<div class="phase"><b>{title}</b><div class="strip">{first}{second}</div><div>{event} · {t/1e9:g} Ga ago' + (f' · {offset/day*100:.1f}% into night' if n else ' · daytime in progress')+'</div></div>')
assert events[0]['elapsed_in_phase_years']==1132949127 and events[1]['elapsed_in_phase_years']==1752949127
export('phases.csv',events)
html=html.replace('PHASE_BARS',''.join(bars)).replace('COUNT_ROWS',str(len(selected)))
